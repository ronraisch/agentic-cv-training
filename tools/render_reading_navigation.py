"""Generate the reading links above and below each article from readings/README.md."""

import argparse
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "readings"
START = "<!-- reading-navigation -->"
END = "<!-- /reading-navigation -->"
BLOCK = re.compile(rf"(?:\n\n)?^{START}\n[^\n]*(?:\n> Recommended first[^\n]*)?\n{END}\n(?:\n)?", re.M)
ENTRY = re.compile(
    r"^- \[([^\]]+)\]\(([\w.-]+\.(?:md|html))\) · (\d+) · \[Source\]\((https://[^)\s]+)\)$", re.M
)


# These introductions are optional and never participate in the reading order.
INTUITION = {
    "mit-fourier": ["fourier-transforms", "fourier-series"],
    "interactive-fourier": ["fourier-transforms", "fourier-series"],
    "basics": ["neural-networks"],
    "feedforward": ["neural-networks"],
    "cs231n-optimization-1": ["gradient-descent"],
    "cs231n-optimization-2": ["backpropagation-calculus"],
    "cs231n-neural-networks-1": ["neural-networks", "neural-network-analysis"],
    "cs231n-neural-networks-3": ["neural-network-analysis"],
    "attention": ["gpt", "attention"],
    "illustrated-transformer": ["gpt", "attention", "mlp"],
    "dl-vit": ["attention", "mlp"],
}


def intro(stem, browser):
    links = []
    for slug in INTUITION.get(stem, []):
        title = {"gpt": "Transformers", "mlp": "MLPs in transformers"}.get(
            slug, slug.replace("-", " ").capitalize()
        )
        href = f"intuition/{slug}.html"
        links.append(f'<a href="{href}">{title}</a>' if browser else f"[{title}]({href})")
    if not links:
        return ""
    note = "Recommended first for intuition (optional) · 3Blue1Brown · " + " · ".join(links)
    if browser:
        return f'<aside style="background:#e6f6fb;color:#162c40;padding:14px;text-align:center">{note}</aside>'
    return "\n> " + note


def strip_navigation(text):
    body = BLOCK.sub("", text)
    return body.rstrip("\n") + "\n" if body != text else text


def check_or_render(check, root=ROOT):
    course = root.parent / "docs/reading/good-code.md"
    if course.is_file():
        original = course.read_text()
        body = re.sub(
            r"<!-- trainee-navigation -->.*?<!-- /trainee-navigation -->\n*",
            "",
            original,
            flags=re.S,
        )
        body = re.sub(r"\]\((?!#|https?://)", "](../docs/reading/", body)
        expected = (
            "> [Original](../docs/reading/good-code.md) · Course reference\n\n"
            + body.rstrip()
            + "\n"
        )
        page = root / "writing-good-code.md"
        if not page.exists() or strip_navigation(page.read_text()) != expected:
            if check:
                raise SystemExit("Refresh Writing good code from the course chapter")
            page.write_text(expected)
    listing = (root / "README.md").read_text()
    entries = ENTRY.findall(listing)
    for line in listing.splitlines():
        if line.startswith("- [") and not ENTRY.fullmatch(line):
            raise ValueError(f"Reading needs a score and source: {line}")
    titles = {name: title for title, name, _, _ in entries}
    if len({Path(n).stem for n in titles}) != len(entries):
        raise ValueError("A reading appears twice in readings/README.md")
    sequence = list(titles)
    for name in sequence:
        if name == "README.md" or not (root / name).is_file():
            raise ValueError(f"Invalid reading in readings/README.md: {name}")
    stale = []

    # Markdown references are the source of the local chapter URLs.
    chapters = {}
    for reference in root.glob("mit-*.md"):
        path = re.search(r"\[Read the chapter offline\]\((visionbook/[^)]+)\)", reference.read_text())
        if path:
            chapters[path[1]] = reference.stem

    def browser_path(name):
        stem = Path(name).stem
        return next((dest for dest, chapter in chapters.items() if chapter == stem), stem + ".html")

    def neighbors(name, browser):
        ordered = [Path(n).stem for n in sequence]
        stem = Path(name).stem
        links = [("Contents", "README.html" if browser else "README.md")]
        if stem in ordered:
            pos = ordered.index(stem)
            for offset, label in [(-1, "← Previous · "), (1, "Next · ")]:
                if 0 <= pos + offset < len(sequence):
                    dest = sequence[pos + offset]
                    caption = label + titles[dest] + (" →" if offset > 0 else "")
                    item = (caption, browser_path(dest) if browser else dest)
                    if offset < 0:
                        links.insert(0, item)
                    else:
                        links.append(item)
        return links

    for page in [*sorted(root.glob("*.html")), *(root / path for path in chapters)]:
        chapter = chapters.get(page.relative_to(root).as_posix())
        text = page.read_text()
        if chapter and "<!-- lesson-nav -->" not in text:
            marker = "<!-- lesson-nav --><!-- /lesson-nav -->"
            text = re.sub(r"<body[^>]*>", lambda m: m[0] + marker, text, count=1)
            text = text.replace("</body>", marker + "</body>")
        if "<!-- lesson-nav -->" not in text:
            continue
        stem = chapter or page.stem.removesuffix("-demo")
        links = neighbors(stem + ".html", True)
        if page.stem.endswith("-demo"):
            links.insert(0, ("Return to article", stem + ".html"))
        if chapter:
            links = [(label, "../" + dest) for label, dest in links]
        anchors = " · ".join(
            f'<a href="{escape(dest)}">{escape(title)}</a>' for title, dest in links
        )
        block = (
            '<!-- lesson-nav -->\n<nav aria-label="Reading order" style="font:16px/1.6 system-ui;text-align:center;padding:16px 4px">'
            + anchors
            + "</nav>\n<!-- /lesson-nav -->"
        )
        expected, count = re.subn(
            r"<!-- lesson-nav -->.*?<!-- /lesson-nav -->", lambda m: block, text, flags=re.S
        )
        note = intro(stem, True)
        if chapter:
            note = note.replace('href="intuition/', 'href="../intuition/')
        expected = expected.replace(block, block.replace("</nav>", "</nav>" + note), 1)
        if page.name == "README.html":
            # The browser contents list follows the Markdown order even without Pandoc.
            groups = []
            for line in (root / "README.md").read_text().splitlines():
                if line == "## Reading offline":
                    break
                if line.startswith("## "):
                    title = line[3:]
                    groups.append(
                        f'<h2 id="{title.lower().replace(" ", "-")}">{escape(title)}</h2>'
                    )
                elif line.startswith("### "):
                    groups.append(f"<h3>{escape(line[4:])}</h3>")
                elif item := ENTRY.fullmatch(line):
                    title, file, score, source = item.groups()
                    groups.append(
                        f'<p><a href="{browser_path(file)}">{escape(title)}</a> · {score} · <a href="{escape(source)}">Source</a></p>'
                    )
                elif line.startswith(("Try [", "Recommended first", "The MIT readings")):
                    groups.append(
                        "<p>"
                        + re.sub(r"\[([^]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', escape(line))
                        + "</p>"
                    )
                elif line.startswith("[Stage syllabus]"):
                    href = line.split("](")[1].split(")")[0]
                    groups.append(f'<p><a href="{href}">Stage syllabus</a></p>')
            expected = re.sub(
                r'<h2 id="development">.*?(?=<h2 id="reading-offline">)',
                lambda _: "\n".join(groups) + "\n",
                expected,
                flags=re.S,
            )
        if count != 2:
            raise ValueError(page)
        if expected != text:
            stale.append(page.name)
            if not check:
                page.write_text(expected)
    for page in sorted(root.glob("*.md")):
        text = page.read_bytes().decode()
        if (
            page.name not in titles
            and START not in text
            and not text.startswith("> [Reading index]")
        ):
            continue
        pairs = neighbors(page.name, False)
        companion = page.with_suffix(".html")
        if companion.exists() and "data-offline-render" not in companion.read_text()[:150]:
            pairs.insert(0, ("Open full HTML edition", companion.name))
        links = [f"[{caption}]({target})" for caption, target in pairs]
        block = START + "\n" + " · ".join(links) + "\n" + END + "\n"
        first = block.replace("\n" + END, intro(page.stem, False) + "\n" + END)
        expected = first + "\n" + strip_navigation(text) + "\n" + block
        if text != expected:
            stale.append(page.name)
            if not check:
                page.write_bytes(expected.encode())
    if check and stale:
        raise SystemExit("Regenerate reading navigation for " + ", ".join(stale))
    print(f"Reading navigation checked for {len(sequence)} sequenced pages.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check_or_render(parser.parse_args().check)
