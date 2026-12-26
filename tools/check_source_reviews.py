"""Validate independent upstream reviews separately from course-edition assessments."""

import json
import re
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1] / "readings"
LIMITS = (20, 20, 15, 15, 10, 10, 5, 5)
FLOORS = {0: 16, 1: 16, 3: 12, 4: 8}


def evaluate(panel):
    if [r["reviewer"] for r in panel] != ["A", "B", "C"]:
        raise ValueError("Expected exactly three independent reviewers")
    for row in panel:
        parts = row["components"]
        if len(parts) != len(LIMITS) or any(
            type(n) is not int or not 0 <= n <= cap for n, cap in zip(parts, LIMITS, strict=True)
        ):
            raise ValueError("Invalid dimension scores")
        if row["score"] != sum(parts) or type(row["fit"]) is not bool:
            raise ValueError("Invalid total or topic fit")
        if not row["skim"].strip() or not row["evidence"].strip():
            raise ValueError("Both visual and full-reading evidence are required")
    total = median(row["score"] for row in panel)
    eligible = (
        total >= 88
        and sum(row["fit"] for row in panel) >= 2
        and all(median(row["components"][i] for row in panel) >= n for i, n in FLOORS.items())
    )
    return total, eligible


def check():
    records = json.loads((ROOT / "source-reviews.json").read_text())
    editions = json.loads((ROOT / "assessments.json").read_text())
    rows = re.findall(
        r"^- \[.*?\]\(([^)]+)\) · (\d+) · \[Source\]\(([^)]+)\)$",
        (ROOT / "README.md").read_text(),
        re.M,
    )
    by_url = {url: (file, int(score)) for file, score, url in rows}
    for record in records:
        url, file = record["source"], record["reading"]
        score, eligible = evaluate(record["reviews"])
        if record["median"] != score or record["passes_rubric"] != eligible:
            raise ValueError(f"Recompute the upstream review for {url}")
        if url == "https://blog.yanlincs.com/ai-system/ai-api-server/#plugging-ai-models-into-endpoints":
            # Explicit syllabus assignment. Keep the original, below-cutoff panel.
            if by_url.get(url) != ("fastapi-ml.html", score) or editions["fastapi-ml.html"]["reviews"] != record["reviews"]:
                raise ValueError("FastAPI must retain its reviewed section score")
        elif file:
            if not eligible or by_url.get(url) != (file, score) or not (ROOT / file).is_file():
                raise ValueError(f"Reading must match its reviewed source and score: {url}")
            if editions[file]["reviews"] != record["reviews"]:
                raise ValueError(f"Course edits cannot supply the upstream score: {url}")
        elif url in by_url and not record.get("control"):
            raise ValueError(f"Unselected source in syllabus: {url}")
    print(f"Verified {len(records)} independent source panels.")


if __name__ == "__main__":
    check()
