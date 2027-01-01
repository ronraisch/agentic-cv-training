"""Check coverage before handing a static article extract to a reviewer."""

import argparse
import re
from html.parser import HTMLParser
from pathlib import Path


def normalize(text: str) -> str:
    return re.sub(r"\W+", "", text.casefold())


class Inventory(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.articles = 0
        self.images = 0
        self.special: set[str] = set()
        self.headings: list[str] = []
        self.in_heading = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "article":
            self.articles += 1
        if tag == "img":
            self.images += 1
        if tag in {"svg", "canvas", "iframe", "video", "button", "input"}:
            self.special.add(tag)
        if tag in {"h1", "h2", "h3", "h4"}:
            self.in_heading = True
            self.headings.append("")

    def handle_data(self, data: str) -> None:
        if self.in_heading:
            self.headings[-1] += data

    def handle_endtag(self, tag: str) -> None:
        if tag in {"h1", "h2", "h3", "h4"}:
            self.in_heading = False


def issues(html: str, extract: str, captured_images: int) -> list[str]:
    inventory = Inventory()
    inventory.feed(html)
    inventory.close()
    body = normalize(extract)
    warnings: list[str] = []
    if not body:
        warnings.append("Empty text extract")
    missing = [h for h in inventory.headings if normalize(h) not in body]
    if missing:
        warnings.append(f"Missing {len(missing)} headings, starting with {missing[0]!r}")
    if inventory.images != captured_images:
        warnings.append(f"Captured {captured_images} of {inventory.images} image elements")
    if inventory.articles > 1:
        warnings.append(f"Verify scope across {inventory.articles} article sections")
    if inventory.special:
        warnings.append("Inspect rendered elements manually: " + ", ".join(sorted(inventory.special)))
    return warnings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("extract", type=Path)
    parser.add_argument("--captured-images", required=True, type=int)
    args = parser.parse_args()
    findings = issues(args.html.read_text(), args.extract.read_text(), args.captured_images)
    for finding in findings:
        print(finding)
    raise SystemExit(bool(findings))
