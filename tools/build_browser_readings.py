"""Render local browser companions. Run before render_reading_navigation.py."""

import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from format_reading import pandoc_math
from render_reading_navigation import ROOT, strip_navigation

NAV = "<!-- lesson-nav -->\n<!-- /lesson-nav -->"
STYLE = """
body{max-width:860px;margin:auto;padding:20px;font:18px/1.65 system-ui,sans-serif;color:#182c40}
a{color:#065987}img,video{max-width:100%;height:auto}pre,math[display=block],table{overflow:auto;display:block}
pre{background:#f1f6fa;padding:15px;font:15px/1.5 monospace}
th,td{padding:6px 12px;border:1px solid #bbb}table{border-collapse:collapse}
summary{cursor:pointer;color:#065987}blockquote{margin:12px 0;padding:8px 18px;background:#eff6fa}
h1,h2,h3{line-height:1.25}html{overflow-wrap:anywhere}iframe{width:100%;border:0;height:680px}
"""


def filter_article(html: str) -> str:
    """Keep the worked results and remove notebook display metadata."""
    html = re.sub(
        r'<pre class="text"><code>(?:interactive\(children=|\[?&lt;matplotlib\.|LogisticRegression\(\)).*?</code></pre>',
        "",
        html,
        flags=re.S,
    )
    return (
        html.replace("Try thinking about it before running the cells below.", "Predict the sign before looking at the plot.")
        .replace(
            "(Execute the following cell, but don't try to read it; its purpose is to generate an example.)",
            "Move the window across the square one pixel at a time. Count how many white pixels it covers at each step.",
        )
        .replace(
            "We are actually going to be using the pattern of plotting multiple images side by side quite often, so we are going to make the following helper function:",
            "In the side-by-side comparisons below, follow the same edge from the original image to the filtered one.",
        )
        .replace("Commutativity and assortativity of filters", "Commutativity and associativity of filters")
        .replace("Let's go to back to basics", "Let's go back to basics")
        .replace("Look up the documentation of <code>scipy.ndimage.convolve</code>. Apply the same convolution, but using a different <code>mode=</code> keyword argument to avoid the edge effects we see here.", "At a constant gray border, compare padding with zeros to reflecting the image. Which preserves the original intensity? In <code>scipy.ndimage.convolve</code>, the boundary rule is called <code>mode</code>.")
        .replace("<code>scikit-image</code> also provides more sophisticated denoising filters:", "Compare the original, the median filter and total variation denoising. Look at the smooth areas and the rims of the coins separately.")
    )


def generate(path):
    name = path.stem
    if name.startswith("mit-"):
        return
    src = strip_navigation(path.read_text())
    page = path.with_suffix(".html")
    if page.exists() and "data-offline-render" not in page.read_text()[:150]:
        return
    html = subprocess.check_output(
        ["pandoc", "-f", "gfm+tex_math_dollars", "--mathml", "-t", "html", "--wrap=none"],
        input=pandoc_math(src),
        text=True,
    )
    title = re.search("<h1[^>]*>(.*?)</h1>", html, re.S)
    title = re.sub("<[^>]*>", "", title[1]) if title else name
    html = re.sub(
        r'href="([\w.-]+)\.md(?=[#"])',
        lambda m: 'href="' + m[1] + ".html" if m[1] in available else m[0],
        html,
    )
    for ref in ROOT.glob("mit-*.md"):
        chapter = re.search(r"\[Read the chapter offline\]\((visionbook/[^)]+)\)", ref.read_text())
        if chapter:
            html = html.replace(f'href="{ref.stem}.html"', f'href="{chapter[1]}"')
    demo = ROOT / (name + "-demo.html")
    if demo.exists():
        link = f'<p><a href="{demo.name}">Open the interactive figures offline</a></p>'
        html = html.replace("</h1>", "</h1>" + link, 1)
    style = STYLE
    if name == "1-image-filters":
        html = filter_article(html)
        style += "main:has(#show-python:not(:checked)) div.sourceCode{display:none}"
    if name in {"part1-basics-and-two-view-geometry", "part2-reconstruction-and-estimation"}:
        style += "@font-face{font-family:GeometryMath;src:url('visuals/DejaVuMathTeXGyre.ttf')}math{font-family:GeometryMath,math}"
    font = (
        '<link rel="stylesheet" href="visuals/math.css">'
        if "<math " in html and "GeometryMath" not in style
        else ""
    )
    page.write_text(
        f'<!doctype html><html lang="en" data-offline-render><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{style}</style>{font}</head><body>\n{NAV}\n<main>{html}</main>\n{NAV}\n</body></html>\n'
    )


if __name__ == "__main__":
    paths = list(ROOT.glob("*.md"))
    available = {p.stem for p in paths}
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(generate, paths))
