"""Normalize source-specific markup for GitHub Markdown previews."""

import re
from textwrap import dedent

MATH_READINGS = {
    "calibration.md",
    "canny.md",
    "conv-layer.md",
    "cs231n-generative-models.md",
    "cs231n-linear-classify.md",
    "cs231n-neural-networks-3.md",
    "cs231n-optimization-2.md",
    "homography.md",
    "monocular-depth-estimation.md",
    "naive-bayes.md",
    "offline-evaluation.md",
    "principal-component-analysis.md",
    "vae-2013.md",
}


def tex(expression):
    expression = expression.strip()
    expression = re.sub(r"\\{3,}(?=[ \t]*$)", lambda _: r"\\", expression, flags=re.M)
    expression = re.sub(r"\\hspace\{[\d.]+(?:in|em)\}", lambda _: r"\; ", expression)
    expression = re.sub(
        r"\{\\rm ([^{}]+)\}", lambda m: r"\text{" + m[1].replace("~", " ") + "}", expression
    )
    expression = expression.replace(r"\bf{", r"\mathbf{").replace(r"\space", r"\;")
    expression = expression.replace(r"\\{", r"\{").replace(r"\\}", r"\}")
    if expression.startswith(r"\small{") and expression.endswith("}"):
        expression = expression[len(r"\small{") : -1].strip()
    expression = re.sub(r"\\small\b", "", expression)
    return expression.replace("~|~", r" \mid ").replace(" &~ ", r" &\; ")


def normalize_math(text):
    def display(match):
        expression = tex(match[1])
        if expression.startswith(r"\begin{align*}"):
            expression = expression.replace(r"\begin{align*}", r"\begin{aligned}", 1)
            expression = expression.removesuffix(r"\end{align*}") + r"\end{aligned}"
        if r"\begin{" not in expression and re.search(r"\\\\[ \t]*$", expression, re.M):
            expression = expression.removesuffix(r"\\").rstrip()
            expression = r"\begin{gathered}" + "\n" + expression + "\n" + r"\end{gathered}"
        return "\n\n$$\n" + expression + "\n$$\n\n"

    text = re.sub(r"(?m)^[ \t]*\$\$[ \t]*\n([\s\S]*?)^[ \t]*\$\$[ \t]*$", display, text)
    text = re.sub(r"(?m)^\\\(\s*(\\begin\{aligned\}[\s\S]*?)\\\)", display, text)
    return re.sub(
        r"(?<![\\$])(\$\$|\$)(?!\$)([^$\n]+)\1(?!\$)",
        lambda m: m[1] + tex(m[2]) + m[1],
        text,
    )


def normalize_doxygen(text):
    text = re.sub(r'\\ref (\w+) "([^"]+)"', r"[\2](#\1)", text)
    text = re.sub(r"\\anchor (\w+) ", r'<a name="\1"></a>', text)
    text = re.sub(r"(?m)^\\note ", "> **Note.** ", text)
    text = re.sub(r"(?<=/)@ref stitching(?=\))", "STITCHING_REFERENCE", text)
    text = re.sub(
        r"https://github\.com/opencv/opencv/[^\s()]+/STITCHING_REFERENCE",
        "https://docs.opencv.org/4.x/d1/d46/group__stitching.html",
        text,
    )
    text = re.sub(
        r"https://github\.com/opencv/opencv/[^\s()]+/@ref tutorial_homography_What_is_the_homography_matrix",
        "#what-is-the-homography-matrix",
        text,
    )
    text = re.sub(r"@ref (cv::\w+)", r"`\1`", text)
    return re.sub(r"@cite ([\w:]+)", r"(\1)", text)


def format_reading(name, text):
    chunks = re.split(r"(?ms)(^```+[^\n]*\n.*?^```+[ \t]*$)", text)
    for index in range(0, len(chunks), 2):
        part = chunks[index]
        if name in {"homography.md", "houghlines.md", "meanshift.md"}:
            part = normalize_doxygen(part)
        if name in MATH_READINGS:
            part = normalize_math(part)
        if name == "illustrated-transformer.md":
            part = re.sub(
                r'<div style="text-align:center">\s*<(https://www.youtube.com/embed/[^>]+)>\s*</div>',
                r"[Watch the Transformer walkthrough](\1)\n",
                part,
            )
        if name == "knowledge-distillation.md":
            part = re.sub(
                r"(?m)^\.\. note:: (.+)\n\n   \.\. code-block:: python\n\n((?:^      .*\n)+)",
                lambda m: (
                    "> **Note.** "
                    + m[1].replace("``", "`")
                    + "\n\n```python\n"
                    + dedent(m[2])
                    + "```\n"
                ),
                part,
            )
        if name == "cs231n-generative-models.md":
            part = re.sub(r"(?m)^(> \$.*\$) {2,}$", r"\1<br>", part)
        chunks[index] = part
    return "".join(chunks)
