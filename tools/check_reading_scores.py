"""Verify reviewer independence identifiers, score arithmetic, local copies and navigation."""

import hashlib
import json
import re
from pathlib import Path
from statistics import median

from render_reading_navigation import ENTRY, check_or_render, strip_navigation

ROOT = Path(__file__).resolve().parents[1] / "readings"
LIMITS = [20, 20, 15, 15, 10, 10, 5, 5]


def load(name):
    return json.loads((ROOT / name).read_text())


def check_optional():
    optional = {
        "semantic-segmentation-and-dataset.html",
        "bounding-box.html",
        "statistics-d2l.html",
        "yolov5-pytorch.html",
    }
    indexes = {"README", "COVERAGE", "REVIEWS", "MISSING", "source-catalog", "FIDELITY"}
    syllabus = ROOT.parent / "docs/syllabi"
    pages = [*ROOT.glob("*.html"), *ROOT.glob("*.md"), *syllabus.rglob("*.md")]
    for page in pages:
        body = page.read_text()
        if page.stem not in indexes and page.parent == ROOT:
            body = "".join(
                re.findall(
                    r"<!-- (?:lesson-nav|reading-navigation) -->.*?<!-- /(?:lesson-nav|reading-navigation) -->",
                    body,
                    re.S,
                )
            )
        for url in re.findall(r"""(?:href=["']|\]\()([^"')\s]+)""", body):
            if "://" not in url:
                assert Path(url.split("#")[0].split("?")[0]).name not in optional, (page, url)
    for name in optional:
        assert (ROOT / name).is_file(), name


def check():
    check_optional()
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions")
    reviews = load("assessments.json")
    checks = load("checksums.json")
    selected = {}
    supplied = {
        "part1-basics-and-two-view-geometry.md",
        "part2-reconstruction-and-estimation.md",
    }
    files = {a["file"] for group in load("sources.json").values() for a in group["articles"]}
    files.update(a["file"] for a in load("web.json"))
    assert files | supplied == {p for p in checks["copies"] if p.endswith(".md")}
    editions = load("editions.json")
    lesson = "architecture-choices.md"
    for name, record in editions.items():
        text = strip_navigation((ROOT / name).read_bytes().decode())
        assert hashlib.sha256(text.encode()).hexdigest() == record["body"], name
        assert f"[Original]({record['source']})" in text, name
        notice = ROOT / "licenses" / (Path(name).stem + ".txt")
        assert hashlib.sha256(notice.read_bytes()).hexdigest() == record["license"], name
        for path, image in record["assets"].items():
            assert path in text, (name, path)
            assert (
                hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == image["local_sha256"]
            ), path
    # A standalone <br> can leave the following Markdown image as literal text.
    browser = (ROOT / "image-basics.html").read_text()
    images = re.findall(r'<img [^>]*src="([^"]+)"', browser)
    expected = [p for p in editions["image-basics.md"]["assets"] if p.endswith((".jpg", ".png"))]
    assert len(images) == 5 and sorted(images) == sorted(expected), images
    for name in [*editions, lesson]:
        text = (ROOT / name).read_text()
        for target in re.findall(r'!\[[^\n]*?\]\(([^)]+)\)|<img[^>]*?src="([^"]+)"', text):
            path = next(filter(bool, target))
            assert (ROOT / path).is_file(), (name, path)
        assert "[TABLE]" not in text
    assert (ROOT / "architecture/experiment.py").is_file()
    html_lessons = {
        "mit-fourier.md",
        "mit-flow.md",
        "mit-cnn.md",
        "mit-depth.md",
        "hough-lines.md",
        "morphological-filtering.html",
        "visual-receptive-field.html",
        "hnsw-lab.html",

        "interactive-fourier.html",
        "attention.html",
        "basics.html",
        "feedforward.html",
        "cs231n-neural-networks-2.html",
        "fairness-course.html",
        "gradient-descent.html",
        "ml-introduction.html",
        "normalization.html",
        "regression-course.html",
        "vision-tasks.html",
        "visual-git.html",
        "explainable-ai.html",
    }
    eligible = files | set(editions) | {lesson} | html_lessons | supplied
    assert eligible <= reviews.keys()
    for name, record in reviews.items():
        panel = record["reviews"]
        assert [r["reviewer"] for r in panel] == ["A", "B", "C"], name
        for row in panel:
            parts = row["components"]
            assert len(parts) == len(LIMITS)
            assert all(
                type(v) is int and 0 <= v <= m for v, m in zip(parts, LIMITS, strict=True)
            ), name
            assert sum(parts) == row["score"] and row["evidence"].strip(), name
        score = median(row["score"] for row in panel)
        assert record["median"] == score, name
        if record["selected"]:
            assert (
                score >= (90 if name in {"receptive-fields.md", lesson} else 88)
                and name in eligible
            ), name
            selected[name] = score
    listing = (ROOT / "README.md").read_text()
    # Existing references explicitly assigned outside candidate selection.
    assigned = {
        "fastapi-ml.html",
        "gentle-visual-intro-to-data-analysis-python-pandas.md",
        "writing-good-code.md",
        "ai-coding-dictionary.md",
        "matt-pocock-skills.md",
        "feedforward.html",
        "pytorch-blitz.html",
        "why-conv.html",
        "pooling.html",
        "explainable-ai.html",
    }
    for name in assigned:
        selected[name] = reviews[name]["median"]
    links = [(k, v) for _, k, v, _ in ENTRY.findall(listing)]
    links = [
        (Path(k).stem + ".md" if k.endswith(".html") and Path(k).stem + ".md" in selected else k, v)
        for k, v in links
    ]
    assert len(links) == len(selected) and dict((k, int(v)) for k, v in links) == selected
    for name in supplied:
        # A standalone "=" or "+" inside a matrix equation used to split the
        # formula into a Markdown heading or list, leaving raw TeX in the HTML.
        browser = (ROOT / name).with_suffix(".html").read_text()
        body = strip_navigation((ROOT / name).read_text())
        formulas = body.count("```math") + body.count("$") // 2
        assert browser.count("<math ") == formulas and "$$" not in browser, name
        assert re.findall(r'<img [^>]*src="([^"]+)"', browser) == checks[name]["media"], name
    for name in files | supplied:
        assert not checks[name]["online_images"], name
        text = (ROOT / name).read_text()
        assert "[Original](https://" in text, name
        for img in checks[name]["media"]:
            assert img in text and img in checks["copies"], (name, img)
    for name, digest in checks["copies"].items():
        data = (ROOT / name).read_bytes()
        if name.endswith(".md"):
            data = strip_navigation(data.decode()).encode()
        assert hashlib.sha256(data).hexdigest() == digest, name
    for page in ("README.md", "REVIEWS.md", "COVERAGE.md", "MISSING.md"):
        for dest in re.findall(r"\]\(([^)]+)\)", (ROOT / page).read_text()):
            if not dest.startswith(("https:", "http:", "#")):
                assert (ROOT / dest.split("#")[0]).exists(), (page, dest)
    check_or_render(True)
    print(
        f"{len(reviews)} candidates, {len(reviews) * 3} scores, {len(selected)} in sequence, {len(files | supplied) + len(editions)} verified copies and one local lesson."
    )


if __name__ == "__main__":
    check()
