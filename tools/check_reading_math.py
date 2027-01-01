"""Reject markup that loses TeX escapes in GitHub's Markdown preview."""

from pathlib import Path
import re

from format_reading import FENCED, MATH_BLOCK, github_math

ROOT = Path(__file__).resolve().parents[1]


def check_math(text, name):
    if github_math(text) != text:
        raise ValueError(f"{name}: use math fences and protect inline TeX escapes")
    parts = FENCED.split(text)
    for part in parts[::2]:
        if "$$" in part or "```math" in part:
            raise ValueError(f"{name}: unprotected or incomplete display math")
    for block in parts[1::2]:
        if block.lstrip().startswith("```math"):
            match = MATH_BLOCK.fullmatch(block)
            if not match or not match[2].strip():
                raise ValueError(f"{name}: malformed math fence")
            if any(
                line.strip() and not line.startswith(match[1])
                for line in match[2].splitlines()
            ):
                raise ValueError(f"{name}: math escaped its parent list")
            if re.search(r"\\;\s*\^", match[2]):
                raise ValueError(f"{name}: use an empty group before a left superscript")


if __name__ == "__main__":
    pages = [p for section in ("readings", "docs") for p in (ROOT / section).rglob("*.md")]
    for page in pages:
        check_math(page.read_text(), page)
    print(f"Checked GitHub math markup in {len(pages)} Markdown files.")
