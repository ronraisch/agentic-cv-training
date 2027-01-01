"""Check all readings with offline Chromium, including a fresh Pandoc GFM preview.

Install Pandoc, pip install playwright, then playwright install chromium.
Set CHROMIUM to use another Chromium executable. After intentional image removals
review the affected pages and update their minimum counts in reading-images.json.
"""

import json
import os
import subprocess
from pathlib import Path
from tempfile import NamedTemporaryFile

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MINIMUMS = Path(__file__).with_name("reading-images.json")
CHECK = r"""async () => {
  document.querySelectorAll('details').forEach(d => d.open = true);
  const errors = [];
  const images = [...document.images].filter(i =>
    !i.matches('dialog:not([open]) img:not([src])[alt="Enlarged figure"]'));
  for (const i of images) i.loading = 'eager';

  function reveal(i) {
    const panel = i.closest('.mdl-tabs__panel');
    if (panel?.hidden) {
      const tabs = panel.closest('.mdl-tabs');
      const index = [...tabs.querySelectorAll('.mdl-tabs__panel')].indexOf(panel);
      tabs.querySelectorAll('button')[index]?.click();
    }
    const pane = i.closest('[role=tabpanel]');
    if (pane) document.getElementById(pane.getAttribute('aria-labelledby'))?.click();
    if (i.id === 'mask' && i.hidden)
      [...document.querySelectorAll('#choices button')].find(b => b.textContent === 'Segmentation')?.click();
  }

  // Keep the decode queue bounded even for chapters with many large animations.
  for (const i of images) {
    reveal(i);
    const src = (i.currentSrc || i.src || i.outerHTML).slice(0,150);
    try {
      await i.decode();
    } catch {
      // Chromium can evict offscreen bitmaps on image-heavy pages. Bring the
      // actual element into view and require the browser to produce a bitmap from it.
      i.scrollIntoView({block:'center', behavior:'instant'});
      await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      try {
        const bitmap = await createImageBitmap(i);
        bitmap.close();
      } catch {
        errors.push('decode failed: ' + src);
        continue;
      }
    }
    if (!i.complete || !i.naturalWidth || !i.naturalHeight) errors.push('empty: ' + src);
    if (!i.checkVisibility({opacityProperty:true,visibilityProperty:true}) ||
        !i.getBoundingClientRect().width || !i.getBoundingClientRect().height)
      errors.push('invisible: ' + src);
  }
  const extra = new Set();
  for (const e of document.querySelectorAll('svg image,video[poster]')) {
    const src = e.poster || e.href?.baseVal;
    if (src) extra.add(src);
  }
  for (const e of document.querySelectorAll('*')) {
    const bg = getComputedStyle(e).backgroundImage;
    for (const m of bg.matchAll(/url\("([^"]+)"\)/g)) extra.add(m[1]);
  }
  for (const src of extra) {
    const img = new Image();
    img.src = src;
    try { await img.decode(); } catch { errors.push('asset failed: ' + src.slice(0,150)); }
  }
  for (const m of document.body.innerText.matchAll(/!\[[^\]\n]*\]\([^\n)]+\)/g))
    errors.push('raw Markdown: ' + m[0].slice(0,120));
  return [images.length + extra.size, errors];
}"""


def inspect_page(page, path):
    if path.suffix == ".html":
        page.goto(path.as_uri())
        return page.evaluate(CHECK)
    # Render beside the Markdown file to preserve every relative URL.
    with NamedTemporaryFile(dir=path.parent, suffix=".html") as temp:
        subprocess.run(
            ["pandoc", "--quiet", "-f", "gfm", "-t", "html", str(path)],
            stdout=temp,
            check=True,
        )
        temp.flush()
        page.goto(Path(temp.name).as_uri())
        return page.evaluate(CHECK)


def main():
    minimums = json.loads(MINIMUMS.read_text())
    counts = {}
    failures = []
    pages = sorted(
        page
        for directory in (ROOT / "readings", ROOT / "docs/reading")
        for pattern in ("*.html", "*.md")
        for page in directory.rglob(pattern)
    )
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        for path in pages:
            name = path.relative_to(ROOT).as_posix()
            # Avoid sharing the decoded-image cache or browser state across readings.
            page = browser.new_page(offline=True, service_workers="block")
            try:
                count, errors = inspect_page(page, path)
            finally:
                page.close()
            counts[name] = count
            if count < minimums.get(name, 0):
                errors.append(f"expected at least {minimums[name]} images, saw {count}")
            failures.extend(f"{name}: {error}" for error in errors)
        browser.close()
    failures.extend(f"Removed reading: {name}" for name in minimums.keys() - counts.keys())
    print(f"Checked {sum(counts.values())} image occurrences across {len(counts)} offline pages.")
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    main()
