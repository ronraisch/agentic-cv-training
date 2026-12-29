"""Validate independent upstream reviews separately from course-edition assessments."""

import json
from pathlib import Path
from statistics import median

from render_reading_navigation import ENTRY

ROOT = Path(__file__).resolve().parents[1] / "readings"
LIMITS = (20, 20, 15, 15, 10, 10, 5, 5)
FLOORS = {0: 16, 1: 16, 3: 12, 4: 8}


def validate_review(row):
    parts = row["components"]
    if len(parts) != len(LIMITS) or any(
        type(n) is not int or not 0 <= n <= cap for n, cap in zip(parts, LIMITS, strict=True)
    ):
        raise ValueError("Invalid dimension scores")
    if row["score"] != sum(parts) or type(row["fit"]) is not bool:
        raise ValueError("Invalid total or topic fit")
    if not row["skim"].strip() or not row["evidence"].strip():
        raise ValueError("Both visual and full-reading evidence are required")


def evaluate(panel):
    if [r["reviewer"] for r in panel] != ["A", "B", "C"]:
        raise ValueError("Expected exactly three independent reviewers")
    for row in panel:
        validate_review(row)
    total = median(row["score"] for row in panel)
    eligible = (
        total >= 88
        and sum(row["fit"] for row in panel) >= 2
        and all(median(row["components"][i] for row in panel) >= n for i, n in FLOORS.items())
    )
    return total, eligible


ADVANCED = {"receptive-fields", "visual-receptive-field", "architecture-choices"}
# Explicit curriculum choices. Only these may be assigned despite failing a gate.
ASSIGNED = {
    "fastapi-ml.html",
    "why-conv.html",
    "ai-coding-dictionary.md",
    "matt-pocock-skills.md",
    "part1-basics-and-two-view-geometry.md",
}


def check():
    records = json.loads((ROOT / "source-reviews.json").read_text())
    editions = json.loads((ROOT / "assessments.json").read_text())
    entries = ENTRY.findall((ROOT / "README.md").read_text())
    expected = {}
    for record in records:
        url, file = record["source"], record["reading"]
        panel = record["reviews"]
        if record["status"] == "blocked":
            if (record["median"] is not None or record["passes_rubric"]
                    or [r["reviewer"] for r in panel] != list("ABC")
                    or not any(r.get("blocked") for r in panel)):
                raise ValueError(f"Invalid incomplete review for {url}")
            continue
        score, eligible = evaluate(panel)
        if file and Path(file).stem in ADVANCED:
            eligible = eligible and score >= 90
        if record["median"] != score or record["passes_rubric"] != eligible:
            raise ValueError(f"Recompute the review for {url}")
        if file and not (ROOT / file).is_file():
            raise ValueError(f"Missing local reading for {url}")
        if record["status"] in {"selected", "assigned"}:
            if not file or file in expected:
                raise ValueError(f"Invalid sequence entry for {url}")
            if record["status"] == "assigned":
                if file not in ASSIGNED or eligible:
                    raise ValueError(f"Invalid assignment exception for {url}")
            elif not eligible:
                raise ValueError(f"Reading failed the rubric for {url}")
            expected[file] = (score, url)
            key = file if file in editions else str(Path(file).with_suffix(".md"))
            if editions[key]["reviews"] != panel or editions[key]["median"] != score:
                raise ValueError(f"Course assessment differs from the panel for {url}")
    if len(entries) != len(expected) or expected != {
        file: (int(score), url) for _, file, score, url in entries
    }:
        raise ValueError("Syllabus and reviewed sources differ")
    print(f"Verified {len(records)} records and {len(entries)} assignments.")


if __name__ == "__main__":
    check()
