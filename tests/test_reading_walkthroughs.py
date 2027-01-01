"""Illustrated guides must leave the underlying lesson in the reading path."""

import re
from pathlib import Path

import pytest

READINGS = Path(__file__).resolve().parents[1] / "readings"


@pytest.mark.parametrize(
    "stem",
    ["1-image-filters", "part1-basics-and-two-view-geometry", "part2-reconstruction-and-estimation"],
)
def test_walkthrough_keeps_source_figures_in_order(stem: str) -> None:
    markdown = (READINGS / f"{stem}.md").read_text()
    browser = (READINGS / f"{stem}.html").read_text()
    lesson = browser.split("<main>", 1)[1].split("</main>", 1)[0]
    assert "<details" not in lesson
    expected = re.findall(r"!\[.*?\]\(([^)]+)\)", markdown)
    assert expected
    assert re.findall(r'<img [^>]*src="([^"]+)"', lesson) == expected
    if stem.startswith("part"):
        assert 'src="visuals/stereo-lab.html' in lesson
    else:
        assert 'id="show-python"' in lesson
        assert '<pre class="text">' in lesson
        assert "interactive(children=" not in lesson
