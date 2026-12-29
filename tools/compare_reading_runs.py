"""Compare two blind reviewer runs with a fixed reference, excluding controls."""

import argparse
import json
from itertools import combinations
from pathlib import Path
from statistics import correlation, mean, median
from typing import TypedDict

from check_source_reviews import FLOORS, validate_review


class Assignment(TypedDict):
    source: str
    control: bool


class Review(TypedDict):
    source: str
    score: int
    fit: bool
    skim: str
    evidence: str
    components: list[int]


class Run(TypedDict):
    responses: dict[str, Review]
    reviewer: str
    order: list[str]


class Record(TypedDict):
    assignments: dict[str, Assignment]
    runs: dict[str, Run]
    calibration: Run


def unique_keys(items: list[tuple[str, object]]) -> dict[str, object]:
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("Duplicate JSON key")
    return result


def validate_run(assignments: dict[str, Assignment], responses: dict[str, Review]) -> None:
    if assignments.keys() != responses.keys():
        raise ValueError("Missing or unexpected article IDs")
    seen = set()
    for key, assignment in assignments.items():
        row = responses[key]
        if row["source"] != assignment["source"]:
            raise ValueError(f"Wrong source for {key}")
        validate_review(row)
        evidence = (row["skim"].strip(), row["evidence"].strip())
        if evidence in seen:
            raise ValueError(f"Repeated review for {key}")
        seen.add(evidence)


def ranks(values: list[int]) -> list[float]:
    """Average ranks for ties, including on Python 3.11."""
    positions: dict[int, list[int]] = {}
    for position, value in enumerate(sorted(values), 1):
        positions.setdefault(value, []).append(position)
    return [mean(positions[value]) for value in values]


def clears_gates(row: Review) -> bool:
    return (
        row["fit"]
        and row["score"] >= 88
        and all(row["components"][i] >= floor for i, floor in FLOORS.items())
    )


def compare(data: Record) -> None:
    assignments = data["assignments"]
    runs = data["runs"]
    if set(runs) != {"a", "b", "s"}:
        raise ValueError("Expected candidate runs a, b and reference s")
    for run in runs.values():
        if sorted(run["order"]) != sorted(assignments):
            raise ValueError("Invalid assignment order")
        validate_run(assignments, run["responses"])
    ids = [key for key, item in assignments.items() if not item["control"]]
    if len(ids) < 8 or len(runs) != 3:
        raise ValueError("Expected at least eight cases and three runs")
    controls = {k: v for k, v in assignments.items() if v["control"]}
    third = data["calibration"]
    if set(controls) != {"0", "1", "2"}:
        raise ValueError("Expected lane, tutorial and mismatch controls")
    validate_run(controls, third["responses"])
    if not (
        runs["a"]["reviewer"] == runs["b"]["reviewer"] == third["reviewer"] != runs["s"]["reviewer"]
    ):
        raise ValueError("Reviewer identity mismatch")
    panel = [run["responses"] for run in (runs["a"], runs["b"], third)]
    lane = median(r["0"]["score"] for r in panel)
    visual = median(r["1"]["components"][1] for r in panel)
    mismatch = sum(not r["2"]["fit"] for r in panel)
    print("Lane median", lane, "tutorial visual", visual, "mismatch rejections", mismatch)
    for first, second in combinations(("a", "b", "s"), 2):
        a, b = (runs[name]["responses"] for name in (first, second))
        x, y = ([rows[k]["score"] for k in ids] for rows in (a, b))
        delta = [i - j for i, j in zip(x, y, strict=True)]
        print(
            first,
            second,
            len(ids),
            "Spearman",
            round(correlation(ranks(x), ranks(y)), 4),
            "bias",
            round(mean(delta), 2),
            "MAE",
            round(mean(map(abs, delta)), 2),
        )
        print("Fit differences", [k for k in ids if a[k]["fit"] != b[k]["fit"]])
        print("Gate differences", [k for k in ids if clears_gates(a[k]) != clears_gates(b[k])])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    compare(json.loads(args.record.read_text(), object_pairs_hook=unique_keys))
