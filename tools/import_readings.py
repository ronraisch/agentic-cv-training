"""Rebuild selected external readings from local, pinned upstream Git checkouts.

Requires Python 3.11+, lxml, Pillow, PyYAML and Pandoc. Never executes article code or downloads anything.
Use --check for byte comparisons against the committed distribution.
"""

import argparse
import base64
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote, unquote, urljoin

from lxml import html

from reading_articles import article
from format_reading import format_reading
from render_reading_navigation import check_or_render, strip_navigation

OUT = Path(__file__).resolve().parents[1] / "readings"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args]).decode().strip()


def fence(code, lang=""):
    ticks = "`" * max(3, max(map(len, re.findall("`+", code)), default=0) + 1)
    return f"\n{ticks}{lang}\n{code.rstrip(chr(10))}\n{ticks}\n"


class Edition:
    def __init__(self, cache, check):
        self.cache = cache
        self.linked = json.loads((OUT / "linked.json").read_text())
        self.check = check
        self.files = {}
        self.inputs = {}
        self.verified = set()

    def read(self, path):
        rel = str(path.resolve().relative_to(self.base.resolve()))
        data = path.read_bytes()
        if rel not in self.verified:
            oid = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            assert self.index[rel] == oid, rel
            self.verified.add(rel)
        self.inputs[rel] = digest(data)
        return data

    def emit(self, rel, data):
        if isinstance(data, str):
            data = format_reading(rel, data).encode()
        p = OUT / rel
        if self.check:
            current = p.read_bytes()
            if p.suffix == ".md":
                current = strip_navigation(current.decode()).encode()
            assert current == data, f"Copy differs: {rel}"
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        self.files[rel] = digest(data)

    def image(self, data, suffix):
        if len(data) > 12_000_000 and suffix.lower() == ".png":
            from io import BytesIO
            from PIL import Image

            original = Image.open(BytesIO(data)).convert("RGBA")
            buffer = BytesIO()
            original.save(buffer, "WEBP", lossless=True, exact=True, method=2)
            data = buffer.getvalue()
            assert Image.open(BytesIO(data)).convert("RGBA").tobytes() == original.tobytes()
            suffix = ".webp"
        fname = "media/" + digest(data)[:24] + suffix.lower()
        self.emit(fname, data)
        self.assets.add(fname)
        return fname

    def localize(self, src):
        src = src.strip()
        if src in self.linked:
            p = self.cache / "linked" / self.linked[src]
            data = p.read_bytes()
            if digest(data) != p.stem:
                raise ValueError(f"Upstream image differs: {src}")
            self.inputs[src] = p.stem
            return self.image(data, p.suffix)
        for prefix in (
            f"https://github.com/{self.repo}/blob/main/",
            f"https://raw.githubusercontent.com/{self.repo}/master/",
        ):
            if src.startswith(prefix):
                src = "/" + src[len(prefix) :].split("?")[0]
        if self.project == "keras-examples" and src.startswith("/img/"):
            parts = src[5:].split("/")
            parts.insert(-2, "img")
            src = "/" + "/".join(parts)
        if self.project == "skimage-tutorials" and src.startswith("../images/"):
            src = src[2:]
        if (
            self.project == "uvadlc_notebooks"
            and "tutorial_notebooks/" in src
            and src.startswith("https://raw.githubusercontent.com/phlippe/")
        ):
            src = "/docs/tutorial_notebooks/" + src.split("tutorial_notebooks/", 1)[1]
        if self.project == "examples" and src.startswith(
            "https://raw.githubusercontent.com/pinecone-io/examples/main/"
        ):
            src = "/" + src.split("/main/")[1]
        if src.startswith("data:image/"):
            mime, data = src.split(",", 1)
            return self.image(base64.b64decode(data), "." + mime.split(";")[0].split("/")[1])
        if src.startswith(("http:", "https:", "//", "data:")):
            self.external.add(src)
            return src
        if src.startswith("media/"):
            return src
        path = self.path.parent / unquote(src)
        if src.startswith("/"):
            path = self.base / unquote(src).lstrip("/")
            if self.project == "langchain-docs":
                path = self.base / "src" / src.lstrip("/")
            if self.project == "fastapi":
                path = self.base / "docs/en/docs" / unquote(src).lstrip("/")
        if not path.is_file() and self.project == "opencv":
            path = self.base / "doc" / src
        if not path.is_file():
            raise FileNotFoundError(path)
        return self.image(self.read(path), path.suffix)

    def markup(self, s):
        s = s.replace("<image ", "<img ")
        if self.project == "openvino_notebooks":
            s = re.sub(r"<img[^>]*static\.scarf\.sh/[^>]*>", "", s)
        s = re.sub(
            r'<video[^>]*>.*?<source src="([^"]+)".*?</video>',
            lambda m: "[Video](" + self.localize(m[1]) + ")",
            s,
            flags=re.S,
        )
        s = re.sub(
            r'(<img\b[^>]*?\bsrc=["\x27])([^"\x27]+)',
            lambda m: m[1] + self.localize(m[2]),
            s,
            flags=re.I,
        )
        s = re.sub(r"(!\[[^\n]*?\]\()([^\s)]+)", lambda m: m[1] + self.localize(m[2]), s)

        def link(m):
            v = m[2]
            if v.startswith(("#", "media/", "mailto:", "http:", "https:", "//", "data:")):
                return m[0]
            return m[1] + urljoin(self.public, v)

        s = re.sub(r'((?<!!)\]\(|href=["\x27])([^\s)"\x27]+)', link, s)
        s = re.sub(
            r'<iframe\b[^>]*?src="([^"]+)"[^>]*>.*?</iframe>',
            lambda m: "\n\n<" + urljoin(self.public, m[1]) + ">\n\n",
            s,
            flags=re.S,
        )
        if self.project == "cs231n.github.io":
            s = s.replace(
                "<https://github.com/assets/conv-demo/index.html>",
                "[Open the offline convolution demo](cs231n-convolutional-networks-demo.html)",
            ).replace(
                "https://github.com/assets/linear-classify-demo/index.html",
                "cs231n-linear-classify-demo.html",
            )
            zoom = "https://github.com/assets/pixels_embed_cifar10_big.jpg"
            if zoom in s:
                full = self.read(self.base / "assets/pixels_embed_cifar10_big.jpg")
                s = s.replace(zoom, self.image(full, ".jpg"))
        return s

    def notebook(self, raw):
        doc = json.loads(raw)
        cells = doc["cells"]
        outputs = None
        if self.project == "mooc-pages":
            p = self.base / "python_scripts" / (self.path.stem + ".html")
            article = html.fromstring(self.read(p).decode()).xpath("//article")[0]
            outputs = iter(article.xpath('.//div[contains(@class,"cell_input")]'))
        chunks = []
        for cell in cells:
            source = "".join(cell["source"])
            if cell["cell_type"] != "code":
                chunks.append(self.markup(source))
                continue
            chunks.append(fence(source, "python"))
            if outputs is not None:
                inp = next(outputs)
                code = inp.xpath(".//pre")[0].text_content()
                if code.strip() != source.strip():
                    raise ValueError(f"Published code diverges in {self.path.name}: {code[:50]}")
                for element in inp.getparent().xpath(
                    './div[contains(@class,"cell_output")]//*[self::img or self::pre or self::table]'
                ):
                    if element.tag == "img":
                        img = p.parent / element.get("src")
                        chunks.append("![](" + self.image(self.read(img), img.suffix) + ")")
                    elif element.tag == "pre":
                        chunks.append(fence(element.text_content(), "text"))
                    else:
                        chunks.append(html.tostring(element, encoding="unicode"))
            else:
                for result in cell.get("outputs", []):
                    data = result.get("data", {})
                    kind = next((k for k in ("image/png", "image/jpeg") if k in data), None)
                    if kind:
                        decoded = base64.b64decode("".join(data[kind]))
                        chunks.append("![](" + self.image(decoded, "." + kind.split("/")[1]) + ")")
                    elif "image/svg+xml" in data:
                        svg = "".join(data["image/svg+xml"]).encode()
                        chunks.append("![](" + self.image(svg, ".svg") + ")")
                    elif self.project == "langchain-academy" and "text/markdown" in data:
                        chunks.append(self.markup("".join(data["text/markdown"])))
                    elif "text" in result or "text/plain" in data:
                        raw = "".join(result.get("text", data.get("text/plain", "")))
                        chunks.append(fence(raw, "text"))
                    elif result.get("output_type") == "error":
                        chunks.append(
                            fence(
                                re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(result["traceback"])),
                                "text",
                            )
                        )
                    elif "text/html" in data:
                        chunks.append(self.markup("".join(data["text/html"])))
                    else:
                        raise ValueError(result.keys())
        if outputs is not None:
            assert next(outputs, None) is None
        return "\n\n".join(chunks)

    def opencv(self, s):
        def snippet(m):
            f = self.base / m[1]
            if not f.exists():
                (f,) = list((self.base / "samples").rglob(m[1]))
            parts = re.split(r"(?m)^.*[!#] *\[" + re.escape(m[2]) + r"\].*$", self.read(f).decode())
            assert len(parts) == 3, (f, m[2])
            return fence(parts[1], {".py": "python", ".cpp": "cpp", ".java": "java"}[f.suffix])

        s = re.sub(r"(?m)^[ \t]*@snippet +(\S+) +([\w-]+)", snippet, s)

        def include(m):
            f = self.base / m[1]
            if not f.exists():
                (f,) = list((self.base / "samples").rglob(m[1]))
            return fence(
                self.read(f).decode(), {".py": "python", ".cpp": "cpp", ".java": "java"}[f.suffix]
            )

        s = re.sub(r"(?m)^[ \t]*@include +(\S+)", include, s)
        s = re.sub(
            r"(?m)^[ \t]*@(?:tableofcontents|prev_tutorial|next_tutorial|add_toggle_|end_toggle)\S*",
            "",
            s,
        )
        s = re.sub(
            r"(?m)^[ \t]*@code(?:\{\.(\w+)\})?",
            lambda m: "\n```" + {"py": "python"}.get(m[1], m[1] or ""),
            s,
        )
        s = re.sub(r"(?m)^[ \t]*@endcode", "```\n", s)
        s = re.sub(r" \{#tutorial_\w+\}", "", s)
        return s.replace(r"\f$", "$").replace(r"\f[", "\n\n$$\n").replace(r"\f]", "\n$$\n\n")

    def gallery(self, s):
        intro, rest = s.split('"""', 2)[1:]
        blocks = [intro]
        for chunk in re.split(r"(?m)^#{12,}[ \t]*$", rest):
            lines = chunk.strip("\n ").splitlines()
            if not lines:
                continue
            prose = []
            while lines and lines[0].startswith("#"):
                prose.append(re.sub(r"^# ?", "", lines.pop(0)))
            blocks.append("\n".join(prose))
            if lines:
                blocks.append(fence("\n".join(lines), "python"))
        s = "\n\n".join(blocks)
        s = re.sub(
            r"(?m)^\.\. figure:: /\.\./([^\s]+).*",
            lambda m: "![](" + self.image(self.read(self.base / m[1]), ".png") + ")",
            s,
        )
        s = re.sub(r"(?m)^   :(align|width):.*", "", s)
        s = re.sub(r"(?m)^([^\n]+)\n~{3,}$", r"## \1", s)
        return s

    def distill(self, s):
        """Convert Distill's static text, equations, figures, notes and bibliography."""
        import re
        from lxml import html

        notes = []

        def render(node):
            t = node.tag
            if not isinstance(t, str):
                return ""
            if t in ("img", "object"):
                src = node.get("src") or node.get("data")
                return "\n\n![](" + self.localize(src) + ")\n\n"
            if t == "d-cite":
                return " [" + node.get("key") + "]"
            if t == "d-math":
                v = " ".join(node.text_content().split())
                if not v:
                    return ""
                return "\n\n$$\n" + v + "\n$$\n\n" if "block" in node.attrib else "$" + v + "$"

            def clean(x):
                return re.sub(r"\s+", " ", x or "")

            v = clean(node.text) + "".join(render(ch) + clean(ch.tail) for ch in node)
            if t == "d-footnote":
                notes.append(v.strip())
                return f"[^{len(notes)}]"
            if t == "a":
                return "[" + v + "](" + node.get("href") + ")"
            if t in ("strong", "em"):
                token = "**" if t == "strong" else "*"
                return token + v.strip() + token
            if t in ("h1", "h2", "h3", "h4"):
                return "\n\n" + "#" * int(t[1]) + " " + v.strip() + "\n\n"
            if t == "li":
                return "\n" + ("1. " if node.getparent().tag == "ol" else "- ") + v.strip() + "\n"
            if t == "br":
                return "\n\n"
            if t in ("p", "figure", "figcaption", "div", "ul", "ol", "hr"):
                return "\n\n" + v.strip() + "\n\n"
            return v

        def join_formula(m):
            # Distill displays each factor in a separate column above its caption.
            figure = html.fragment_fromstring(m[0])
            terms = figure.xpath(".//d-math[not(ancestor::figcaption) and not(ancestor::d-math)]")
            eq = " ".join(t.text_content().strip() for t in terms)
            captions = "".join(
                html.tostring(n, encoding="unicode", with_tail=False)
                for n in figure.xpath(".//figcaption")
            )
            return "<figure><d-math block>" + eq + "</d-math>" + captions + "</figure>"

        s = re.sub(r'<figure class="figure-math".*?</figure>', join_formula, s, flags=re.S)
        title = s.split("<d-title>", 1)[1].split("<figure", 1)[0]
        parts = [title] + [
            s.split("<" + tag + ">", 1)[1].split("</" + tag + ">", 1)[0]
            for tag in ("d-article", "d-appendix")
        ]
        body = "\n\n".join(
            render(html.fragment_fromstring(p, create_parent="section")) for p in parts
        )
        body = re.sub(r"\n[ \t\n]+\n", "\n\n", body.strip())
        for i, n in enumerate(notes, 1):
            body += f"\n\n[^{i}]: " + n.replace("\n", "\n    ")
        bib = self.read(self.path.parent / "bibliography.bib").decode()
        return body + "\n\n## References\n\n```bibtex\n" + bib.strip() + "\n```\n"

    def lesson(self, s):
        if self.project == "langchain-docs":
            import textwrap

            s = s.replace('style={{ height: "800px" }}', 'height="800"')
            imports = dict(re.findall(r"""(?m)^import (\w+) from ["']/(.*?)["'];""", s))
            s = re.sub(r"(?m)^import \w+ from .*$", "", s)
            s = re.sub(r"(?ms)^:::js\n.*?^:::$", "", s)
            s = re.sub(r"(?m)^:::(?:python)?$", "", s)
            s = re.sub(
                r"<(\w+Py)\s*/>", lambda m: self.read(self.base / "src" / imports[m[1]]).decode(), s
            )

            def card(m):
                title = m[2]
                link = re.search(r'href="([^"]+)"', m[3])
                text = "[" + title + "](" + link[1] + ")" if link else title
                return "\n**" + text + "**\n\n" + textwrap.dedent(m[4]).strip() + "\n"

            s = re.sub(
                r'(?ms)^ *(?:<(Card|Accordion|Step) title="([^"]+)"([^>]*)>)(.*?)</\1>', card, s
            )
            s = re.sub(
                r"(?m)^ *</?(?:CardGroup|Steps|AccordionGroup|Tip|Note|CodeGroup)(?: [^>]+)?>$",
                "",
                s,
            )
            s = re.sub(r"\]\(/oss/(langchain|langgraph|integrations)/", r"](/oss/python/\1/", s)
            s = re.sub(r"\n{4,}", r"\n\n\n", s)

        if self.project == "cs249r_book":
            s = re.sub(
                r"\{\{< include ([^ ]+) >\}\}",
                lambda m: self.read(self.path.parent / m[1]).decode(),
                s,
            )
            s = re.sub(r"(?m)^```\{\.(\w+)[^}]*\}", r"```\1", s)

            def directive(m):
                cap = re.search(r'(?:fig-cap|lst-cap|title)="([^"]+)"', m[0])
                label = re.search(r"#([a-zA-Z0-9_-]+)", m[0])
                return (('<a name="' + label[1] + '"></a>\n\n') if label else "") + (
                    (cap[1] + "\n") if cap else ""
                )

            s = re.sub(r"(?m)^:::+.*$", directive, s)

            def figure(m):
                cap = re.search(r'fig-alt="([^"]+)"', m[3])
                label = re.search(r"#([a-zA-Z0-9_-]+)", m[3])
                return (
                    (('<a name="' + label[1] + '"></a>\n\n') if label else "")
                    + "!["
                    + (cap[1] if cap else "")
                    + "]("
                    + m[2]
                    + ")\n\n"
                    + m[1]
                )

            s = re.sub(r"(?m)^!\[(.*)\]\((assets/[^)]+)\)(\{.*\})$", figure, s)
            s = re.sub(r"(?m) \{#\w[\w-]*\}$", "", s)
            s = re.sub(r"(?m)^: (.*?) \{#(tbl-[\w-]+).*?\}$", r'\n<a name="\2"></a>\n\n\1', s)
            s = re.sub(
                r"@(tbl-[\w-]+|fig-[\w-]+|lst-[\w-]+|nbk-[\w-]+)",
                lambda m: (
                    "[" + m[1] + "](#" + m[1] + ")"
                    if 'name="' + m[1] + '"' in s
                    else "`" + m[1] + "`"
                ),
                s,
            )
        if s.startswith("---\n"):
            h, s = s.split("---\n", 2)[1:]
            desc = re.search(r"(?m)^intro: (.+)", h)
            s = (
                "# "
                + self.item["title"]
                + "\n\n"
                + (desc[1].strip("'") + "\n\n" if desc else "")
                + s
            )
        if self.project == "500lines":
            s = (
                "# "
                + self.item["title"]
                + "\n"
                + s.split("\n", 2)[2].replace("<markdown>", "").replace("</markdown>", "")
            )
            refs = {}

            def fig(m):
                refs[m[3]] = len(refs) + 1
                return "![%s](%s)\n\n*Figure %s. %s*" % (m[2], m[1], refs[m[3]], m[2])

            s = re.sub(r"\\aosafigure\[[^]]+\]\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}", fig, s)
            s = re.sub(r"\\aosafigref\{([^}]+)\}", lambda m: "Figure " + str(refs[m[1]]), s)
            s = re.sub(r"(?m)^\\(?:newline|newpage|noindent)\s*$", "", s)
        return s

    def markdown(self, s):
        if self.project == "post--ctc":
            return self.distill(s)
        if self.project == "mseyfi.github.io":
            s = s.replace("](../)", "](https://mseyfi.github.io/)").replace(
                "](#decoder-detailed-explanation)", "](#decoder-layer-workflow)"
            )
            s = re.sub(r"\$\$([^$\n]+)\$\$", r"$\1$", s)
        if self.project in ("cs249r_book", "500lines", "langchain-docs"):
            s = self.lesson(s)
        if self.project == "keras-examples":
            s = re.sub(
                r'(?m)^<div class="k-default-codeblock">\s*\n(```.*?)^</div>[ \t]*$',
                r"\n\1\n",
                s,
                flags=re.S,
            )
        if self.project == "naokishibuya.github.io":
            import yaml

            front, s = s.split("---", 2)[1:]
            meta = yaml.safe_load(front)
            s = "# " + meta["title"] + "\n\n" + meta.get("subtitle", "") + "\n\n" + s
            s = re.sub(r'\{width="[^"]+"\}', "", s)
            s = re.sub(
                r"!\[([^\n]*?)\[([^\]]+)\]\((https?://[^)]+)\)\]\((images/[^)]+)\)",
                r"![\1\2](\4)\n\n[\2](\3)",
                s,
            )
            s = re.sub(
                r"!\[Source: (https?://[^\]]+)\]\(([^)]+)\)", r'<img alt="Source: \1" src="\2">', s
            )
        if self.path.suffix == ".rst":
            s = subprocess.check_output(
                ["pandoc", "-f", "rst", "-t", "gfm+tex_math_dollars", "--wrap=none"],
                input=s,
                text=True,
            )
        if self.path.suffix == ".py":
            return self.gallery(s)
        meta = re.match(r"^---\n(.*?)\n---\n", s, re.S)
        if meta:
            title = re.search("(?m)^title: *(.+)", meta[1])
            prefix = "# " + title[1].strip('"') + "\n\n" if title else ""
            s = prefix + s[meta.end() :]
        if self.project == "computer-vision-course":
            s = (
                s.replace(r"\\(", "$")
                .replace(r"\\)", "$")
                .replace(r"\\[", "$$")
                .replace(r"\\]", "$$")
            )
        if self.project == "opencv":
            s = self.opencv(s)
            if self.path.stem == "py_canny":
                s = re.sub(
                    r"(?ms)^-#  \*\*Noise Reduction.*?(?=^Canny Edge Detection in OpenCV)",
                    lambda m: re.sub(r"(?m)^    ", "", m[0]),
                    s,
                )
            s = re.sub(r"(?m)^-#  ", "1.  ", s)
            s = re.sub(r"(?m)^@note ", "**Note** ", s)
        if self.project in {"d2l-en", "d2l-classic"}:
            if self.path.stem == "bert":
                s = re.sub(
                    r"!\[([^\]]+\n[^\]]+)\]\((\.\./img/bert-input\.svg)\)",
                    lambda m: "![" + " ".join(m[1].split()) + "](" + m[2] + ")",
                    s,
                )
            s = re.sub(r"(?m)^```\{\.python[^}]*\}", "```python", s)
            s = re.sub(r"(?m)^:width:`[^\n]+`", "", s)
            s = re.sub(r":(?:cite|citet):`([^`]+)`", r"[`\1`]", s)
            s = re.sub(r"(?m)^:eqlabel:`([^`]+)`", r'<a name="\1"></a>', s)
            s = re.sub(r"(?m)^:label:`([^`]+)`", r'<a name="\1"></a>', s)
            s = re.sub(r"(?m)^:begin_tab:`([^`]+)`", r"**\1**", s).replace(":end_tab:", "")
            s = re.sub(
                r":(?:numref|eqref|ref):`([^`]+)`",
                lambda m: (
                    "[" + m[1] + "](#" + m[1] + ")"
                    if 'name="' + m[1] + '"' in s
                    else "`" + m[1] + "`"
                ),
                s,
            )
        if self.project == "image-processing":
            blocks = []
            lines = []
            for line in s.splitlines():
                marker = re.fullmatch(r":{3,}[ \t]*(\w*)", line)
                if marker:
                    kind = marker[1]
                    if kind:
                        blocks.append(kind)
                        if kind in {"solution", "spoiler"}:
                            lines.extend(
                                ["", "<details>", f"<summary>{kind.title()}</summary>", ""]
                            )
                        else:
                            lines.extend(["", f"**{kind.title()}**", ""])
                    elif blocks and blocks.pop() in {"solution", "spoiler"}:
                        lines.extend(["", "</details>", ""])
                else:
                    lines.append(line)
            s = "\n".join(lines)
            s = re.sub(r"!\[\]\(([^)]+)\)\{alt='([^']*)'\}", r"![\2](\1)", s)
            s = s.replace(
                "](04-drawing.md)",
                "](https://datacarpentry.github.io/image-processing/04-drawing.html)",
            )
            for name in ("eight.tif", "tree.jpg"):
                rel = f"episodes/data/{name}"
                self.emit(f"data/{name}", self.read(self.base / rel))
            s = s.replace(
                "# Image Basics",
                "# Image Basics\n\nExample files: [eight.tif](data/eight.tif) and [tree.jpg](data/tree.jpg).",
                1,
            )
        if "novice" in self.project:
            s = re.sub(r"(?m)^:{3,}[ \t]*(.*)$", lambda m: "**" + m[1] + "**" if m[1] else "", s)
            s = re.sub(r"(?m)^(```|~~~)\{\.(\w+)\}", r"\1\2", s)
            s = re.sub(r"!\[\]\(([^)]+)\)\{alt='(.*?)'\}", r"![\2](\1)", s)
            s = re.sub(r'!\[\]\(([^)]+)\)\{alt="(.*?)"\}', r"![\2](\1)", s)
        if self.project == "cs231n.github.io":

            def svg(m):
                data = m[0].replace("viewbox=", "viewBox=")
                if "xmlns=" not in data[:200]:
                    data = data.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
                return '<img src="' + self.image(data.encode(), ".svg") + '" alt="">'

            s = re.sub(r"<svg .*?</svg>", svg, s, flags=re.S)
            s = (
                s.replace(r"\\(", "$")
                .replace(r"\\)", "$")
                .replace(r"\\[", "$$")
                .replace(r"\\]", "$$")
            )
            s = re.sub(r"\\\((.+?)\\\)", r"$\1$", s)
        parts = re.split(r"(?ms)(^```[^\n]*\n.*?^```[ \t]*$|^~~~[^\n]*\n.*?^~~~[ \t]*$)", s)
        return "".join(x if i % 2 else self.markup(x) for i, x in enumerate(parts))

    def web_readings(self, report, records):
        for item in records:
            source = item["url"]
            self.inputs = {}
            self.assets = set()
            self.external = set()
            self.project = "web"
            self.repo = ""
            raw = (self.cache / "linked" / item["snapshot"]).read_bytes()
            assert digest(raw) == Path(item["snapshot"]).stem
            name = item["file"]
            if item.get("format"):
                self.emit(name, article(item, raw, self.localize))
            else:
                main = html.fromstring(raw.decode()).xpath("//main")[0]
                for el in main.xpath(".//img"):
                    el.set("src", self.localize(urljoin(source, el.get("src"))))
                for el in main.xpath(".//a[@href]"):
                    if not el.get("href").startswith("#"):
                        el.set("href", urljoin(source, el.get("href")))
                codes = []
                for el in main.xpath(".//pre"):
                    codes.append(el.text_content().strip("\n"))
                    classes = el.xpath('ancestor::div[starts-with(@class,"language-")]/@class')
                    el.set(
                        "class", classes[-1].split()[0].removeprefix("language-") if classes else ""
                    )
                for el in main.xpath(".//div|.//span"):
                    el.drop_tag()
                s = subprocess.check_output(
                    ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"],
                    input=html.tostring(main, encoding="unicode"),
                    text=True,
                )
                check = html.fromstring(
                    subprocess.check_output(
                        ["pandoc", "-f", "gfm", "-t", "html"], input=s, text=True
                    )
                )
                assert [el.text_content().strip("\n") for el in check.xpath("//pre")] == codes, (
                    source
                )
                assert len(main.xpath(".//img")) == len(check.xpath("//img")), source
                name = item["file"]
                self.emit(
                    name,
                    f"> [Reading index](README.md) · [Original]({source}) · [Snapshot hash](checksums.json)<br>\n"
                    f"> {item['by']} · [CC BY-NC-SA 4.0]({item['license']})<br>\n"
                    "> Markdown edition. Formatting and resource links converted for this collection.\n\n---\n\n"
                    + s.strip()
                    + "\n",
                )
            report[name] = {
                "source_sha256": digest(raw),
                "media": sorted(self.assets),
                "online_images": sorted(self.external),
                "inputs": self.inputs,
            }

    def run(self, plan):
        report = {}
        for self.project, group in plan.items():
            self.repo = group["repo"]
            self.base = self.cache / self.project
            self.index = {
                row.split("\t", 1)[1]: row.split()[2]
                for row in git(self.base, "ls-tree", "-rz", "HEAD").split("\x00")
                if row
            }
            self.verified = set()
            self.inputs = {}
            assert git(self.base, "rev-parse", "HEAD") == group["commit"], self.project
            prefix = f"https://github.com/{group['repo']}/blob/{group['commit']}/"
            licenses = []
            for f in group["licenses"]:
                name = "licenses/" + self.project + "-" + f.replace("/", "-") + ".txt"
                self.emit(name, self.read(self.base / f))
                licenses.append("[" + Path(f).name + "](" + name + ")")
            for item in group["articles"]:
                self.assets = set()
                self.external = set()
                self.path = self.base / item["path"]
                self.public = item.get("url", prefix + item["path"])
                raw = self.read(self.path)
                try:
                    self.item = item
                    body = (
                        self.notebook(raw)
                        if self.path.suffix == ".ipynb"
                        else self.markdown(raw.decode())
                    )
                except Exception:
                    print("While converting", self.path)
                    raise
                notice = (
                    f"> [Reading index](README.md) · [Original]({self.public}) · "
                    f"[Pinned source]({prefix + quote(item['path'])})<br>\n"
                    f"> {' · '.join([item.get('by', group['by']), group['terms'], *licenses])}<br>\n"
                    "> Markdown edition. Formatting and resource links converted for this collection.\n\n---\n\n"
                )
                self.emit(item["file"], notice + body.rstrip() + "\n")
                report[item["file"]] = {
                    "source_sha256": digest(raw),
                    "media": sorted(self.assets),
                    "online_images": sorted(self.external),
                }
            report[self.project] = {"upstream_files": self.inputs}
        web = OUT / "web.json"
        pages = json.loads(web.read_text()) if web.exists() else []
        self.web_readings(report, pages)
        report["copies"] = dict(self.files)
        self.emit(
            "checksums.json",
            json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        )
        print(
            "Verified" if self.check else "Prepared",
            sum(len(g["articles"]) for g in plan.values()) + len(pages),
            "readings and",
            sum(k.startswith("media/") for k in self.files),
            "distinct media files.",
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Source verification requires assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    Edition(args.cache, args.check).run(json.loads((OUT / "sources.json").read_text()))
    check_or_render(args.check)
