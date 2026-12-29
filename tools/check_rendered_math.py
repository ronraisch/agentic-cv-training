"""Render reading equations in offline Chromium. See docs/decisions/reading-math.md."""

import argparse
import json
import os
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

from format_reading import FENCED, MATH_BLOCK

ROOT = Path(__file__).resolve().parents[1]
BASELINE = Path(__file__).with_name("reading-math.json")
INLINE = re.compile(r"\$`([^`\n]+)`\$")

# The same MathJax engine used by the offline vision book, with no CDN requests.
TYPESET = r"""async formulas => {
  const errors = [];
  for (const [tex, display] of formulas) {
    try {
      const box = await MathJax.tex2svgPromise(tex, {display});
      document.body.append(box);
      const err = box.querySelector('[data-mjx-error],[data-mml-node=merror],[fill=red]');
      const svg = box.querySelector('svg');
      if (err || !svg || !svg.getBoundingClientRect().width || !svg.getBoundingClientRect().height)
        errors.push([tex.slice(0,100), err?.getAttribute('data-mjx-error') || 'invalid output']);
      box.remove();
    } catch(e) { errors.push([tex.slice(0,100), e.message]); }
  }
  return errors;
}"""

OFFLINE = r"""async () => {
  if (window.MathJax?.startup?.promise) await MathJax.startup.promise;
  document.querySelectorAll('details').forEach(d => d.open = true);
  await document.fonts.ready;
  const all = s => [...document.querySelectorAll(s)];
  const errors = all('merror,mjx-merror,.katex-error,[data-mjx-error],[data-mml-node=merror]')
    .map(n => n.outerHTML.slice(0,120));
  const nodes = all('math,mjx-container,.katex').filter(n =>
    !n.parentElement.closest('math,mjx-container,.katex'));
  for (const n of nodes) {
    const feedback = n.closest('.feedback[hidden]');
    if (feedback) {
      feedback.closest('.choice').querySelector('input').click();
      feedback.closest('form').requestSubmit();
    }
    const pane = n.closest('[role=tabpanel]');
    if (pane && !pane.classList.contains('active'))
      document.getElementById(pane.getAttribute('aria-labelledby'))?.click();
    const panel = n.closest('.mdl-tabs__panel');
    if (panel?.hidden) {
      const tabs = panel.closest('.mdl-tabs');
      tabs.querySelectorAll('button')[[...tabs.querySelectorAll('.mdl-tabs__panel')].indexOf(panel)]?.click();
    }
    const rect = n.getBoundingClientRect();
    // A collapsed table of contents duplicates the heading. Color declarations
    // configure subsequent equations without drawing anything themselves.
    if (n.closest('nav') || n.querySelector('svg[width="0.036ex"][height="0.036ex"]')) continue;
    if (!rect.width || !rect.height || !n.checkVisibility({visibilityProperty:true,opacityProperty:true}))
      errors.push('invisible ' + n.outerHTML.slice(0,175));
  }
  // These Sphinx tokens are literal Python, including Matplotlib plot labels
  // and the scikit-learn metadata routing sentinel. Keep checking prose.
  for (const token of all("dt.sig .default_value, .highlight pre .s1")) {
    if (token.textContent === "'$UNCHANGED$'" || token.closest("pre"))
      token.textContent = token.textContent.replaceAll("$", "DOLLAR");
  }
  // Shell variables and command substitutions in CI examples can look like
  // dollar-delimited math. Only mask code tokens, never surrounding prose.
  for (const code of document.querySelectorAll('code')) {
    const stripped = code.textContent
      .replace(/\$\{\{\s*secrets\.[A-Za-z_][A-Za-z_0-9]*\s*\}\}/g, 'SECRET')
      .replace(/\$\{[A-Z_][A-Z_0-9]*\}|\$[A-Z_][A-Z_0-9]*\b(?!\$)/g, 'VAR');
    if (stripped !== code.textContent) code.textContent = stripped;
  }
  for (const line of document.body.innerText.split('\n'))
    if (/\\(?:frac|left|right|begin|end|mathbf|mathcal|mathrm|alpha|sigma|sum|sqrt|times|cdot|theta|text|partial|hat|infty|lambda|nabla)\b|\$\$|\$(?!\d+ to \$)[^$\n]{1,200}\$|Unable to render expression/.test(line))
      errors.push('literal TeX ' + line.slice(0,135));
  return [nodes.length,errors];
}"""


def formulas(source):
    parts = FENCED.split(source)
    inline = [(m[1], False) for part in parts[::2] for m in INLINE.finditer(part)]
    return inline + [(m[2].strip(), True) for m in MATH_BLOCK.finditer(source)]


def audit(github=None):
    counts = {}
    failures = []
    folders = [ROOT / "readings", ROOT / "docs/reading"]
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        page = browser.new_page(offline=True, service_workers="block")
        page.goto((ROOT / "readings/visionbook/lenses.html").as_uri())
        page.evaluate("()=>MathJax.startup.promise.then(()=>true)")
        for folder in folders:
            for path in sorted(folder.rglob("*.md")):
                expressions = formulas(path.read_text())
                if not expressions:
                    continue
                name = path.relative_to(ROOT).as_posix()
                counts[name] = len(expressions)
                if github:
                    from github_math_preview import preview

                    expressions = preview(github, name, path.read_text(), expressions)
                for error in page.evaluate(TYPESET, expressions):
                    failures.append(f"{name}: {error}")
        for folder in folders:
            for path in sorted(folder.rglob("*.html")):
                name = path.relative_to(ROOT).as_posix()
                page.goto(path.as_uri())
                count, errors = page.evaluate(OFFLINE)
                if count:
                    counts[name] = count
                for error in errors:
                    failures.append(f"{name}: {error}")
        browser.close()
    for name, minimum in json.loads(BASELINE.read_text()).items():
        if counts.get(name, 0) < minimum:
            failures.append(f"{name}: expected >= {minimum}, rendered {counts.get(name, 0)}")
    for kind in ("md", "html"):
        print(kind, sum(n for k, n in counts.items() if k.endswith("." + kind)))
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--github", metavar="OWNER/REPO/SHA", help="Verify published GitHub previews"
    )
    audit(parser.parse_args().github)
