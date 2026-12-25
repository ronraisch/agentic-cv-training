"""Rebuild selected external readings from local, pinned upstream Git checkouts.

Requires Python 3.11+ and lxml. Never executes article code or downloads anything.
Use --check for byte comparisons against the committed distribution.
"""

import argparse
import base64
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urljoin

from lxml import html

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
            data = data.encode()
        p = OUT / rel
        if self.check:
            assert p.read_bytes() == data, f"Copy differs: {rel}"
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        self.files[rel] = digest(data)

    def image(self, data, suffix):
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
            if self.project == "fastapi":
                path = self.base / "docs/en/docs" / unquote(src).lstrip("/")
        if not path.is_file() and self.project == "opencv":
            path = self.base / "doc" / src
        if not path.is_file():
            raise FileNotFoundError(path)
        return self.image(self.read(path), path.suffix)

    def markup(self, s):
        s = s.replace("<image ", "<img ")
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

    def markdown(self, s):
        if self.path.suffix == ".py":
            return self.gallery(s)
        meta = re.match(r"^---\n(.*?)\n---\n", s, re.S)
        if meta:
            title = re.search("(?m)^title: *(.+)", meta[1])
            prefix = "# " + title[1].strip('"') + "\n\n" if title else ""
            s = prefix + s[meta.end() :]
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
        if self.project == "d2l-en":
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

    def run(self, plan):
        report = {}
        for self.project, group in plan.items():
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
                    f"[Pinned source]({prefix + item['path']})<br>\n"
                    f"> {' · '.join([group['by'], group['terms'], *licenses])}<br>\n"
                    "> Markdown edition. Formatting and resource links converted for this collection.\n\n---\n\n"
                )
                self.emit(item["file"], notice + body.rstrip() + "\n")
                report[item["file"]] = {
                    "source_sha256": digest(raw),
                    "media": sorted(self.assets),
                    "online_images": sorted(self.external),
                }
            report[self.project] = {"upstream_files": self.inputs}
        report["copies"] = dict(self.files)
        self.emit(
            "checksums.json",
            json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        )
        print(
            "Verified" if self.check else "Prepared",
            sum(len(g["articles"]) for g in plan.values()),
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
