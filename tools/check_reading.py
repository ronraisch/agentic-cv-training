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
        "python-tools": ["decorator", r"@wraps\(", "perf_counter", "finally:"],
        "cv-geometry": ["epipolar", "parallax", "dense match", "occlusion|occluded",
                        "registration", "forward.backward", "independent", "repeated"],
        "cv-filtering": [r"optional.{0,80}(fft|fast fourier)", "circular convolution", r"log\s*\(?[mn]"],
        "ml-trees-ensembles": ["voting", "blending", "stacking"],
        "ml-metrics": ["mean reciprocal rank|mrr", "average precision", "precision.recall", "duplicate"],
        "ml-probabilistic-survey": ["gaussian process", "graphical model", "mcmc", "latent factor"],
        "dl-cnns": ["fully convolutional", "receptive field", "stride"],
        "dl-detection": ["anchor", "assignment", "non.maximum suppression", "arcface", "retinaface"],
        "dl-detection-head": ["detr", "hungarian"],
        "dl-segmentation-head": ["semantic segmentation", "instance segmentation"],
        "dl-retrieval": ["retrieval.augmented", "mean reciprocal rank|mrr",
                         "retrieved documents", "untrusted", "instruction", "authori[sz]ation"],
        "dl-sequences": ["rnn|recurrent", "lstm|long short.term memory"],
        "dl-generative": ["generator", "discriminator", "vae|variational", "autoregressive", "diffusion"],
        "dl-3d": ["depth", "disparity", r"optional.{0,80}pose|pose.{0,40}optional"],
    }
    retired = re.compile(
        r"\b(ndcg|hit.rate|risk.coverage|apriori|elbo|gmm|gmms|tensor parallelism|"
        r"pipeline parallelism|circle hough|hough circles?|selective risk|coverage risk|"
        r"association rules?|shopping basket|confidence.{0,60}obtain lift|"
        r"neural rendering|3d reconstruction|gaussian mixture|expectation.maximization|"
        r"distributed training|posterior odds|prior odds|lectures 1[–-]16)\b"
    )
    errors = []
    for folder in (READING, ROOT / "docs/lessons", ROOT / "docs/syllabi"):
        for path in folder.glob("*.md"):
            body = path.read_text(encoding="utf-8")
            body = re.sub(r"\]\([^)]+\)", "]", body)
            body = " ".join(body.lower().split())
            patterns = required.get(path.stem, []) if folder == READING else []
            lesson = body.partition("original source references")[0]
            for pattern in patterns:
                if not re.search(pattern, lesson):
                    errors.append(f"{path.name}: check missing curriculum topic {pattern}")
            for match in sorted(set(retired.findall(body))):
                errors.append(f"{path.name}: review retired topic {match}")
    for slug in required:
        if not (READING / f"{slug}.md").is_file():
            errors.append(f"Missing lesson {slug}.md. Update its check if moved.")
    return errors


def check_visual_sections(slugs):
    """Check the structural prerequisite for the human skim review."""
    errors = []
    diagrams = grids = 0
    for slug in slugs:
        page = READING / f"{slug}.html"
        if not page.exists():
            errors.append(f"Missing chapter {slug}")
            continue
        source = page.read_text(encoding="utf-8")
        if 'src="skim.js"' not in source:
            errors.append(f"{slug}: missing offline skim control")
        visible = re.sub(r"<details\b.*?</details>", "", source, flags=re.S)
        sections = re.split(r'<h2\s+id="([^"]+)">', visible)
        if len(sections) == 1 or 'src="assets/openings/' not in sections[0]:
            errors.append(f"{slug}: check opening and section anchors")
        for anchor, body in zip(sections[1::2], sections[2::2]):
            if re.search(r'<img\b[^>]*alt="[^"]+"', body):
                diagrams += 1
            elif ('<table class="comparison"' in body and '<th scope="col">' in body
                  and '<th scope="row">' in body):
                grids += 1
            else:
                errors.append(f"{slug}#{anchor}: no illustrated example in skim view")
    print(f"Skim coverage: {diagrams} sections with illustrations, {grids} with comparison grids.")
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
    # Use the actual reading path as well as the catalog. A correct catalog
    # alone does not stop a syllabus edit from changing the Next links.
    expected = [c["slug"] for c in chapters]
    errors.extend(check_visual_sections([*expected, "development-cpp"]))
    index = Page()
    # The introduction links to three example chapters out of order.
    source = (READING / "chapter-index.html").read_text(encoding="utf-8")
    index.feed(source.partition("<!-- chapters:start -->")[2].partition("<!-- chapters:end -->")[0])
    route = list(dict.fromkeys(Path(t).stem for t in index.targets if Path(t).stem in expected))
    if route != expected:
        errors.append("Chapter index and chapters.json disagree on the reading order.")
    prerequisites = [
        "dl-cnns", "dl-feature-maps", "dl-detection", "dl-attention", "dl-vit", "dl-detection-head",
    ]
    if [slug for slug in route if slug in prerequisites] != prerequisites:
        errors.append("Teach CNNs, feature maps and conventional detection before attention, ViT and DETR.")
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
