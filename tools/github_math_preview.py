"""Read GitHub's rendered blob, without executing page scripts or sending tokens."""

import html
import json
import re
import subprocess
from collections import Counter
from urllib.parse import quote


def preview(target, name, source, expected):
    owner, repo, sha = target.split("/")
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Use a full published Git commit SHA")
    url = f"https://github.com/{quote(owner)}/{quote(repo)}/blob/{sha}/{quote(name)}"
    response = subprocess.check_output(
        ["curl", "-fsSL", "--retry", "3", "--max-time", "45", url], text=True
    )
    script = re.search(
        r'<script[^>]+data-target="react-app.embeddedData"[^>]*>(.*?)</script>', response, re.S
    )
    if not script:
        raise ValueError(f"GitHub preview unavailable for {name}")
    payload = json.loads(script[1])["payload"]
    lines = payload["codeViewBlobLayoutRoute.StyledBlob"]["rawLines"]
    view = payload["codeViewBlobRoute"]
    if "\n".join(lines).strip() != source.strip() or view["richTextTruncated"]:
        raise ValueError(f"Stale or truncated preview for {name}")
    return rendered(name, view["richText"], expected)


def rendered(name, rich, expected):
    nodes = re.findall(r"<math-renderer\b[^>]*>(.*?)</math-renderer>", rich, re.S)
    equations = []
    for node in nodes:
        display = node.startswith("$$")
        text = html.unescape(html.unescape(node)).strip("$").strip()
        equations.append((text, display))
    if len(equations) != len(expected):
        raise ValueError(f"{name}: GitHub rendered {len(equations)} of {len(expected)} formulas")

    # Markdown can turn punctuation into formatting even when counts match.
    def normalized(rows):
        # GitHub inserts a final escape before a newline after a TeX row break.
        return Counter(
            (re.sub(r"\s+", "", re.sub(r"(?<!\\)(\\{2}(?:\\{2})*)\\(?=\n)", r"\1", s)), block)
            for s, block in rows
        )

    missing = normalized(expected) - normalized(equations)
    if missing:
        raise ValueError(f"{name}: GitHub changed math {next(iter(missing))[:100]}")
    return equations
