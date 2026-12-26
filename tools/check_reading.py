"""Check local reading navigation and the original-source destination inventory."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
READING = ROOT / "docs" / "reading"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "a" and "name" in attrs:
            self.ids.add(attrs["name"])
        if tag in {"a", "link", "img", "script"}:
            target = attrs.get("href") or attrs.get("src")
            if target:
                self.targets.append(target)


def check_curriculum():
    """Check visible lesson text independently of illustration and layout changes."""
    required = {
        "python-tools": ["decorator"],
        "cv-geometry": ["epipolar", "parallax", "dense match", "occlusion|occluded"],
        "cv-filtering": [r"optional.{0,80}(fft|fast fourier)"],
        "ml-trees-ensembles": ["voting", "blending", "stacking"],
        "ml-metrics": ["mean reciprocal rank|mrr"],
        "dl-retrieval": ["retrieval.augmented|rag", "mean reciprocal rank|mrr"],
        "dl-sequences": ["rnn|recurrent", "lstm|long short.term memory"],
        "dl-generative": ["generator", "discriminator", "vae|variational", "diffusion"],
        "dl-3d": ["depth", r"optional.{0,80}pose|pose.{0,40}optional"],
    }
    retired = re.compile(
        r"\b(ndcg|hit.rate|risk.coverage|apriori|elbo|gmm|gmms|tensor parallelism|"
        r"association rules?|market[ -]basket|shopping[ -]basket|"
        r"pipeline parallelism|circle hough|hough circles?)\b"
    )
    errors = []
    for path in READING.glob("*.md"):
        if path.stem == "sources":
            continue
        body = path.read_text(encoding="utf-8").split("Original source references")[0]
        body = re.sub(r"\]\([^)]+\)", "]", body)
        body = " ".join(body.lower().split())
        for pattern in required.get(path.stem, []):
            if not re.search(pattern, body):
                errors.append(f"{path.name}: check missing curriculum topic {pattern}")
        for match in sorted(set(retired.findall(body))):
            errors.append(f"{path.name}: review retired topic {match}")
    for slug in required:
        if not (READING / f"{slug}.md").is_file():
            errors.append(f"Missing lesson {slug}.md. Update its check if moved.")
    return errors


def check():
    pages = {}
    errors = check_curriculum()
    for path in READING.glob("*.html"):
        page = Page()
        page.feed(path.read_text())
        pages[path.resolve()] = page
    for path, page in pages.items():
        for target in page.targets:
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            dest = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if not dest.is_relative_to(ROOT):
                errors.append(f"{path.name}: target outside repository: {target}")
            elif not dest.exists():
                errors.append(f"{path.name}: missing {target}")
            elif parsed.fragment and dest in pages:
                if unquote(parsed.fragment) not in pages[dest].ids:
                    errors.append(f"{path.name}: missing anchor {target}")
    chapters = json.loads((READING / "chapters.json").read_text())
    expected = [entry["slug"] for entry in chapters]
    # Ignore any study tips above the generated tables. A chapter reused by
    # another stage keeps its original place in the trainee's Next sequence.
    content = (READING / "chapter-index.html").read_text()
    index = Page()
    index.feed(content.partition("<!-- chapters:start -->")[2].partition("<!-- chapters:end -->")[0])
    route = list(dict.fromkeys(Path(t).stem for t in index.targets if Path(t).stem in expected))
    if route != expected:
        errors.append("Chapter catalog and syllabus order disagree.")
    prerequisites = [
        "dl-cnns", "dl-feature-maps", "dl-detection", "dl-attention", "dl-vit", "dl-detection-head",
    ]
    if [slug for slug in route if slug in prerequisites] != prerequisites:
        errors.append("Teach convolution and conventional detectors before attention, ViT and DETR.")
    for chapter in chapters:
        target = chapter["slug"] + ".html"
        path = (READING / target).resolve()
        stage = (READING / (chapter["stage"] + ".html")).resolve()
        if path not in pages or stage not in pages:
            errors.append(f"Missing chapter or syllabus for {target}")
        elif target not in pages[stage].targets:
            errors.append(f"Chapter not linked by its stage: {target}")
    records = json.loads((READING / "source-map.json").read_text())
    for record in records:
        if record["kind"] in {"needs-review", "legacy-reference", "archive-navigation"}:
            errors.append(f"Unresolved source disposition: {record['url']}")
        targets = [record.get("local")] + record.get("also", [])
        if record["kind"] in {"reading", "retained-handout"} and not targets[0]:
            errors.append(f"Reading has no local destination: {record['url']}")
        for target in targets:
            if target and not (READING / target).is_file():
                errors.append(f"Source map destination missing: {target}")
    if errors:
        raise SystemExit("\n".join(sorted(set(errors))))
    print(
        f"Reading navigation passed: {len(pages)} HTML pages, "
        f"{len(chapters)} chapters, {len(records)} source occurrences."
    )


if __name__ == "__main__":
    check()
