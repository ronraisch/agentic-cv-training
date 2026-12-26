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
