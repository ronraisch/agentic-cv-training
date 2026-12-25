"""Generate the reading links above and below each article from readings/README.md."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "readings"
START = "<!-- reading-navigation -->"
END = "<!-- /reading-navigation -->"
BLOCK = re.compile(rf"(?:\n\n)?^{START}\n[^\n]*\n{END}\n(?:\n)?", re.M)
ENTRY = re.compile(r"^- \[([^\]]+)\]\(([\w.-]+\.md)\) · (?:\d+|Required|Primer)$", re.M)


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
    entries = ENTRY.findall((root / "README.md").read_text())
    titles = {name: title for title, name in entries}
    if len(titles) != len(entries):
        raise ValueError("A reading appears twice in readings/README.md")
    sequence = list(titles)
    for name in sequence:
        if name == "README.md" or not (root / name).is_file():
            raise ValueError(f"Invalid reading in readings/README.md: {name}")
    stale = []
    for page in sorted(root.glob("*.md")):
        text = page.read_bytes().decode()
        if (
            page.name not in titles
            and START not in text
            and not text.startswith("> [Reading index]")
        ):
            continue
        links = ["[Contents](README.md)"]
        if page.name in titles:
            position = sequence.index(page.name)
            if position > 0:
                previous = sequence[position - 1]
                links.insert(0, f"[← Previous · {titles[previous]}]({previous})")
            if position + 1 < len(sequence):
                following = sequence[position + 1]
                links.append(f"[Next · {titles[following]} →]({following})")
        block = START + "\n" + " · ".join(links) + "\n" + END + "\n"
        expected = block + "\n" + strip_navigation(text) + "\n" + block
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
