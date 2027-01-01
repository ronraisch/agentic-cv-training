import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_source_reviews import evaluate  # noqa: E402


def panel(scores):
    return [
        dict(
            reviewer=name,
            components=parts,
            score=sum(parts),
            fit=True,
            skim="Before and after.",
            evidence="The labels show what changed.",
        )
        for name, parts in zip("ABC", scores, strict=True)
    ]


def test_component_and_topic_gates_are_independent_of_total():
    high = [20, 20, 15, 15, 10, 10, 5, 5]
    for index, value in [(0, 15), (1, 15), (3, 11), (4, 7)]:
        weak = high.copy()
        weak[index] = value
        assert evaluate(panel([weak, high, weak])) == (sum(weak), False)
    rows = panel([high] * 3)
    rows[0]["fit"] = rows[1]["fit"] = False
    assert evaluate(rows) == (100, False)


def test_use_median_of_totals_and_reject_missing_evidence():
    rows = panel(
        [
            [16, 20, 15, 15, 10, 10, 5, 5],
            [20, 17, 15, 15, 10, 10, 5, 5],
            [20, 20, 15, 13, 10, 10, 5, 5],
        ]
    )
    assert evaluate(rows) == (97, True)
    rows[0]["skim"] = ""
    with pytest.raises(ValueError):
        evaluate(rows)


def test_blind_assignments_and_advanced_gate(tmp_path):
    import json

    from reading_panel import prompt, score

    rows = panel([[18, 18, 13, 13, 9, 9, 4, 5]] * 3)
    for row in rows:
        key = row["reviewer"]
        instructions = prompt("candidate-url", "assigned section", "teaching goal", key)
        assert "candidate-url" in instructions and "assigned section" in instructions
        assert "Lane Lines" not in instructions and "Selection after" not in instructions
        assert f'"reviewer":"{key}"' in instructions
        (tmp_path / f"{key}.json").write_text(json.dumps(row))
    assert score(tmp_path)["passes_rubric"]
    assert not score(tmp_path, advanced=True)["passes_rubric"]


def test_qualification_rejects_duplicate_or_misaligned_articles():
    from compare_reading_runs import ranks, unique_keys, validate_run

    row = panel([[20, 20, 15, 15, 10, 10, 5, 5]] * 3)[0]
    assignments = {"a": {"source": "first"}, "b": {"source": "second"}}
    first = dict(row, source="first")
    second = dict(row, source="second", evidence="A different example.")
    validate_run(assignments, {"b": second, "a": first})
    assert ranks([7, 4, 7, 8]) == [2.5, 1, 2.5, 4]
    with pytest.raises(ValueError, match="Duplicate"):
        unique_keys([("a", first), ("a", second)])
    with pytest.raises(ValueError, match="Missing"):
        validate_run(assignments, {"a": first})
    with pytest.raises(ValueError, match="Wrong source"):
        validate_run(assignments, {"a": second, "b": first})
    with pytest.raises(ValueError, match="Repeated"):
        validate_run(assignments, {"a": first, "b": dict(first, source="second")})


def test_partial_extract_and_rendered_controls_require_review():
    from check_review_extract import issues

    first = "<article><h1>Start</h1></article>"
    second = "<article><h2>Train <em>and</em> evaluate</h2><img><canvas></canvas></article>"
    assert not issues(first, "Start", 0)
    findings = issues(first + second, "Start", 0)
    assert len(findings) == 4
    assert "Train and evaluate" in findings[0]
    assert len(issues(first + second, "Start. Train and evaluate", 1)) == 2
