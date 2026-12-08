"""Report HTTP(S) link failures separately from pull-request checks."""

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag
from urllib.request import Request, urlopen

from check_course_links import ROOT, course_markdown, links
from check_reading import Page


def external_urls(root):
    sources = defaultdict(set)

    def collect(path, targets):
        for target in targets:
            if target.startswith(("https://", "http://")):
                sources[urldefrag(target).url].add(str(path.relative_to(root)))

    for path in course_markdown(root):
        collect(path, (target for _, target in links(path)))
    for path in sorted((root / "docs/reading").glob("*.html")):
        page = Page()
        page.feed(path.read_text())
        collect(path, page.targets)
    return sources


def probe(url):
    headers = {"User-Agent": "agentic-cv-training-link-check/1.0"}
    try:
        try:
            with urlopen(Request(url, headers=headers, method="HEAD"), timeout=8):
                pass
        except HTTPError as error:
            error.close()
            if error.code not in {403, 405, 501}:
                raise
            with urlopen(Request(url, headers=headers), timeout=8):
                pass
    except HTTPError as error:
        error.close()
        return url, f"HTTP {error.code}"
    except (URLError, OSError, ValueError):
        return url, "request failed"
    return url, None


def main():
    sources = external_urls(ROOT)
    with ThreadPoolExecutor(max_workers=12) as executor:
        problems = [(url, reason) for url, reason in executor.map(probe, sorted(sources)) if reason]
    lines = [
        "## Course external links",
        "",
        f"Checked {len(sources)} distinct URLs. {len(problems)} could not be verified.",
        "",
    ]
    for url, reason in problems:
        lines.append(f"- {reason} for `{url}` in {', '.join(sorted(sources[url]))}")
    report = "\n".join(lines) + "\n"
    print(report)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as stream:
            stream.write(report)


if __name__ == "__main__":
    main()
