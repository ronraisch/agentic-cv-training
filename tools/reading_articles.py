"""Static editions of Google MLCC, Distill and Pro Git."""

import re
import subprocess
from urllib.parse import urljoin
from lxml import html


def quiz(node):
    question, *choices = node.xpath("./div")
    question.tag = "p"
    out = html.Element("div")
    out.append(question)
    answers = html.Element("div")
    for choice in choices:
        title, explanation = choice.xpath("./div")
        name = title.text_content().strip()
        p = html.Element("p")
        p.text = "○ " + name
        out.append(p)
        label = html.Element("strong")
        label.text = ("Correct · " if "correct" in choice.attrib else "Incorrect · ") + name
        explanation.tag = "p"
        answers.extend([label, explanation])
    marker = html.Element("p")
    marker.text = "OPENANSWERS"
    out.extend([marker, answers])
    end = html.Element("p")
    end.text = "CLOSEANSWERS"
    out.append(end)
    node.getparent().replace(node, out)


def article(item, raw, localize):
    source = item["url"]
    kind = item["format"]
    root = html.fromstring(raw.decode())
    if kind == "rf":
        main = root.xpath("//d-article")[0]
        for i, f in enumerate(main.xpath('.//figure|.//*[@id="series_chart_div"]')):
            f.clear()
            f.tag = "p"
            f.append(
                html.Element(
                    "img",
                    src=source + "#figure" + str(i),
                    alt=f"Receptive field illustration {i + 1}",
                )
            )
        for cite in main.xpath(".//d-cite"):
            cite.tag = "a"
            cite.text = "[" + cite.get("key").replace(",", ", ") + "]"
            cite.set("href", source + "#references")
        for foot in main.xpath(".//d-footnote"):
            foot.tag = "span"
            foot.text = " (" + (foot.text or "")
            foot.tail = ") " + (foot.tail or "")
    elif kind == "gitbranch":
        main = root.get_element_by_id("main")
    else:
        main = root.xpath('//div[contains(@class,"devsite-article-body")]')[0]
        for el in main.xpath(
            './/devsite-key-takeaways-panel|.//p[contains(@class,"instrux")]|./div[normalize-space(.)="Help Center"]'
        ):
            el.drop_tree()
        for el in main.xpath(".//devsite-multiple-choice"):
            quiz(el)
        for el in main.xpath(".//devsite-carousel/ul|.//devsite-carousel/ul/li"):
            el.tag = "div"
        for el in main.xpath(".//devsite-carousel|.//aside|.//section"):
            el.tag = "div"
    for el in main.xpath(".//script|.//style"):
        el.drop_tree()
    for el in main.xpath(".//img"):
        el.set("src", localize(urljoin(source, el.get("src"))))
    for el in main.xpath(".//a[@href]"):
        el.set("href", urljoin(source, el.get("href")))
    for el in main.xpath(".//span|.//div"):
        el.drop_tag()
    for el in main.xpath(".//th/br|.//td/p"):
        el.tail = " " + (el.tail or "")
        el.drop_tag()
    s = html.tostring(main, encoding="unicode")
    math = []
    labels = re.findall(r"\\label\{(.*?)\}", s)

    def formula(m):
        value = " ".join(m.group().split()).removeprefix(r"\(").removesuffix(r"\)").strip("$ ")
        value = value.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        if kind == "loss":
            value = (
                value.replace("|", r"\vert ").replace("∑", r"\sum ").replace(r"\small", "").strip()
            )
        display = value.startswith(r"\begin")
        value = re.sub(r"\\(?:begin|end)\{(?:align|equation)\}", "", value).strip().rstrip("\\")
        value = re.sub(
            r"\\label\{(.*?)\}", lambda x: r"\quad (" + str(labels.index(x[1]) + 1) + ")", value
        )
        if display:
            if "&" in value or r"\\" in value:
                value = r"\begin{aligned} " + value + r" \end{aligned}"
            math.append("\n\n$$\n" + value + "\n$$\n\n")
        else:
            math.append("$" + value + "$")
        return f"MATHITEM{len(math)}END"

    if kind in ("rf", "loss"):
        s = re.sub(r"\\eqref\{(.*?)\}", lambda x: "(" + str(labels.index(x[1]) + 1) + ")", s)
        s = re.sub(
            r"\\\(.*?\\\)|\\begin\{equation\}.*?\\end\{equation\}|\$[^$]+\$", formula, s, flags=re.S
        )
    result = subprocess.check_output(
        ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"], input=s, text=True
    )
    result = re.sub(r"MATHITEM(\d+)END", lambda m: math[int(m[1]) - 1], result)
    result = result.replace(
        "OPENANSWERS", "<details><summary>Check your answers</summary>"
    ).replace("CLOSEANSWERS", "</details>")
    result = re.sub(r"\n{3,}", "\n\n", result).strip()
    if kind == "gitbranch":
        # Indented code shows the literal conflict example without flagging a merge error.
        result = re.sub(
            r"``` highlight\n(<<<<<<< .*?)\n```",
            lambda m: "\n".join("    " + line for line in m[1].splitlines()),
            result,
            flags=re.S,
        )
    assert "[TABLE]" not in result and "MATHITEM" not in result
    if kind != "gitbranch":
        result = "# " + item["title"] + "\n\n" + result
    if kind == "rf":
        result = result.replace(
            "\n\n",
            "\n\n> Course exercise · [Compare the influence of the centre and corner pixels](../docs/reading/dl-cnns.md#pixel-paths) before reading the derivation. The final paragraph returns to effective receptive fields.\n\n",
            1,
        )
    if kind == "bias":
        result = result.replace(
            "Which of the following types of bias",
            "> Offline exercise context · Current university students built a computer science admissions model using 20 years of records. Its predictions are skewed against minority students.\n\nWhich of the following types of bias",
        )
    lic = "CC BY-NC-SA 3.0" if kind == "gitbranch" else "CC BY 4.0"
    return (
        f"> [Reading index](README.md) · [Original]({source}) · [Snapshot hash](checksums.json)<br>\n"
        f"> {item['by']} · [{lic}]({item['license']})<br>\n"
        "> Offline Markdown edition with local images, static interactions and adjusted formatting.\n\n---\n\n"
        + result
        + "\n"
    )
