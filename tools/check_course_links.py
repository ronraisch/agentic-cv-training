"""Check repository-local links and heading fragments in the course's Markdown."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urldefrag, urlsplit
from urllib.request import Request, urlopen

from check_reading import Page

ROOT = Path(__file__).resolve().parents[1]
COURSE_DIRS = ("docs", "labs", "templates", ".github", ".gitlab", ".agents")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*#*\s*$")
SETEXT = re.compile(r"^ {0,3}(?:=+|-+)\s*$")
DESTINATION = r"<([^>]+)>|((?:[^\s()<>]|\([^()\n]*\))+)"
INLINE_LINK = re.compile(r"\]\(\s*(?:" + DESTINATION + r")")
REFERENCE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(?:" + DESTINATION + r")")
CODE_SPAN = re.compile(r"(`+)(?!`)(.*?)\1(?!`)")
HTML_TAG = re.compile(r"</?[A-Za-z][^>]*>")


@cache
def markdown_lines(path):
    """Yield numbered prose lines outside code fences and HTML comments."""
    source = re.sub(
        r"<!--.*?-->", lambda match: "\n" * match[0].count("\n"), path.read_text(), flags=re.S
    )
    lines = []
    fence = None
    for number, line in enumerate(source.splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            token, rest = marker.groups()
            if fence is None:
                fence = token
                continue
            if token[0] == fence[0] and len(token) >= len(fence) and not rest.strip():
                fence = None
                continue
        if fence is None:
            lines.append((number, line))
    return lines


def heading_slug(heading):
    heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = HTML_TAG.sub("", heading).lower()
    # GitHub drops punctuation, keeps hyphens and converts each space to a hyphen.
    return re.sub(r"[^\w -]", "", heading).strip().replace(" ", "-")


@cache
def anchors(path):
    page = Page()
    if path.suffix.lower() in {".html", ".htm", ".svg"}:
        page.feed(path.read_text())
        return page.ids
    if path.suffix.lower() != ".md":
        return set()

    used = set()
    suffixes = defaultdict(int)
    last_number, previous = 0, ""
    for number, line in markdown_lines(path):
        page.feed(CODE_SPAN.sub("", line) + "\n")
        atx = HEADING.match(line)
        heading = atx[1] if atx else None
        if SETEXT.fullmatch(line) and number == last_number + 1 and previous.strip():
            if not HEADING.match(previous):
                heading = previous.strip()
        if heading:
            base = slug = heading_slug(heading)
            while slug in used:
                suffixes[base] += 1
                slug = f"{base}-{suffixes[base]}"
            used.add(slug)
        last_number, previous = number, line
    return used | page.ids


def links(path):
    for number, line in markdown_lines(path):
        # Keep Markdown link brackets outside inline code, as in [`name`](path).
        prose = CODE_SPAN.sub("", line)
        for pattern in (INLINE_LINK, REFERENCE):
            for match in pattern.finditer(prose):
                yield number, match[1] or match[2]
        page = Page()
        page.feed(prose)
        for target in page.targets:
            yield number, target


def markdown_paths(root):
    paths = [root / "README.md", root / "AGENTS.md"]
    paths.extend(path for folder in COURSE_DIRS for path in (root / folder).rglob("*.md"))
    return paths


def check(root=ROOT):
    paths = markdown_paths(root)
    errors = []
    checked = 0
    for source in sorted(paths):
        for number, target in links(source):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            checked += 1
            relative = unquote(parsed.path)
            if not relative:
                dest = source
            elif relative.startswith("/"):
                dest = (root / relative.lstrip("/")).resolve()
            else:
                dest = (source.parent / relative).resolve()
            if not dest.is_relative_to(root):
                problem = "target outside repository"
            elif not dest.exists():
                problem = "missing target"
            elif parsed.fragment and dest.suffix.lower() in {".md", ".html", ".htm", ".svg"}:
                if unquote(parsed.fragment) in anchors(dest):
                    continue
                problem = "missing fragment"
            else:
                continue
            errors.append(f"{source.relative_to(root)}:{number}: {problem}: {target}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Course Markdown links passed: {checked} local links across {len(paths)} files.")


def fetch_external(url):
    request = Request(url, headers={"User-Agent": "agentic-cv-training-link-check/1.0"})
    try:
        with urlopen(request, timeout=20) as response:
            if response.status >= 400:
                return f"HTTP {response.status}"
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        return str(error)
    return None


def check_external(root=ROOT):
    """Check external links separately so PR results do not depend on other sites."""
    targets = defaultdict(list)
    for source in markdown_paths(root):
        for number, target in links(source):
            parsed = urlsplit(target)
            if parsed.scheme not in {"http", "https"}:
                continue
            url = urldefrag(target).url
            targets[url].append(f"{source.relative_to(root)}:{number}")

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = dict(zip(targets, pool.map(fetch_external, targets)))
    errors = [
        f"{', '.join(sources)}: external link failed: {url}: {problem}"
        for url, problem in results.items()
        if problem
        for sources in [targets[url]]
    ]
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"External course links passed: {len(targets)} unique URLs.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--external",
        action="store_true",
        help="check only external HTTP(S) links instead of repository-local links",
    )
    args = parser.parse_args()
    if args.external:
        check_external()
    else:
        check()


if __name__ == "__main__":
    main()
