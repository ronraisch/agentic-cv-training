"""Offline layout and numerical smoke checks. Requires Playwright, Chromium and NumPy."""

import argparse
from pathlib import Path

import numpy as np
from playwright.sync_api import sync_playwright

READING = Path(__file__).resolve().parents[1] / "docs" / "reading"


def attention(page):
    lab = page.locator("#context")
    keys = np.array([[1, 0], [0, 1], [-1, 0]])
    values = keys @ np.diag([2, 1])
    for index, query in enumerate(keys[:, ::-1]):
        lab.locator("select").select_option(index=index)
        for gain in [0, 1, 8]:
            lab.locator("input[type=range]").fill(str(gain))
            for masked in [False, True]:
                lab.locator("input[type=checkbox]").set_checked(masked)
                logits = (keys @ query) * gain / np.sqrt(2)
                if masked:
                    logits[index + 1:] = -np.inf
                weights = np.exp(logits)
                weights /= weights.sum()
                printed = lab.locator("tbody td:nth-child(3)").all_inner_texts()
                np.testing.assert_allclose(list(map(float, printed)), weights, atol=0.00051)
                pair = lab.locator("output").inner_text().split("(")[1].rstrip(")")
                np.testing.assert_allclose(np.fromstring(pair, sep=","), weights @ values,
                                           atol=0.00051)
    page.reload()


def explore(page, slug):
    lab = page.locator("[data-probe]")
    slider = lab.locator("input")
    original = lab.locator("output").inner_text()
    expected = {
        "dl-3d": ["40 to 120", "9.231 to 10.909"],
        "dl-cnns": ["span 5", "span 9"],
        "dl-deployment": ["10 ms", "115 ms"],
        "dl-detection": ["suppress second", "keep both"],
        "dl-segmentation-head": ["IoU 0", "IoU 0.9"],
        "dl-training": ["error -3", "error 31.624"],
        "dl-vit": ["2401 scores", "614656 scores"],
    }
    for key, text in zip(["Home", "End"], expected[slug]):
        slider.press(key)
        assert text in lab.locator("output").inner_text(), (slug, text)
    lab.locator("button").click()
    assert original == lab.locator("output").inner_text()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", help="Path to an installed Chromium executable")
    parser.add_argument("--screens", type=Path, help="Save reduced views for editorial review")
    args = parser.parse_args()
    errors = []
    paths = sorted(READING.glob("*.html"))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium)
        page = browser.new_page(offline=True, reduced_motion="reduce")
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda request: errors.append(request.url))
        for path in paths:
            page.goto(path.as_uri())
            page.evaluate("""async () => {
                for (const image of document.images) {
                    image.loading = 'eager';
                    await image.decode();
                }
            }""")
            for width in (390, 1200):
                page.set_viewport_size({"width": width, "height": 800})
                page.evaluate("""() => {
                    for(let y=0; y<document.body.scrollHeight; y+=640) scrollTo(0,y);
                    scrollTo(0,0);
                }""")
                if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                    errors.append(f"{path.name} overflows at {width}px")
                if path.stem == "dl-attention":
                    assert page.locator(".equation").evaluate("e=>e.scrollWidth <= e.clientWidth")
            if path.stem == "dl-attention":
                attention(page)
            if page.locator("[data-probe] canvas").count():
                explore(page, path.stem)
            if args.screens:
                args.screens.mkdir(parents=True, exist_ok=True)
                page.evaluate("""() => {
                    document.querySelectorAll('p,li,pre,details,nav,footer').forEach(e=>{
                        if(!e.closest('figure,.equation')) e.style.display='none';
                    });
                    scrollTo(0,0);
                }""")
                page.screenshot(full_page=True, path=args.screens / (path.stem + ".png"))
        browser.close()
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(paths)} local pages, both viewports and deep learning experiments.")


if __name__ == "__main__":
    main()
