"""Verify the reading library on disk, with networking disabled."""

import json
import os
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
READINGS = ROOT / "readings"


def check_references(page: Page) -> tuple[int, int]:
    """Follow the normal offline action for every external link, never the remote URL."""
    results: list[list[str]] = page.evaluate(
        """() => Array.from(document.querySelectorAll('a[href^="http"]:not([role=tab], [data-bs-toggle])'), a => {
          const dialog = document.querySelector('dialog.wiki-reference');
          a.click();
          if (!dialog.open || dialog.querySelector('a[href^="http"]')?.href !== a.href ||
              !dialog.querySelector('code')?.innerText.trim()) throw Error(a.href);
          const links = [...dialog.querySelectorAll('a:not([href^="http"])')];
          const urls = links.map(link => link.href);
          dialog.close();
          return [a.href, ...urls];
        })"""
    )
    targets = {url for _, *urls in results for url in urls}
    for target in targets:
        url = urlsplit(target)
        path = Path(unquote(url.path)).resolve()
        assert url.scheme == "file" and path.is_relative_to(ROOT) and path.is_file(), target
        if url.fragment:
            assert f'id="{unquote(url.fragment)}"' in path.read_text(), target
    return len(results), sum(len(row) == 1 for row in results)


def check_sklearn(page: Page) -> None:
    """A method should be reachable without scanning the entire class."""
    for name in ("Parameters", "Attributes", "Examples", "fit", "transform"):
        entry = page.locator("#wiki-sections").get_by_text(name, exact=True)
        entry.click()
        assert page.evaluate("location.hash && document.querySelector(':target') !== null"), name
    assert page.locator("dt.sig:target").is_visible()
    assert page.locator("dl.field-list dt strong").first.is_visible()


def check_page(page: Page, stem: str) -> tuple[int, int]:
    page.goto((READINGS / f"{stem}.html").as_uri())
    page.evaluate("document.fonts.ready.then(() => true)")
    theme = page.locator(".theme-switch")
    assert page.locator("body").get_attribute("data-theme") == "dark", stem
    theme.click()
    page.reload()
    assert page.locator("body").get_attribute("data-theme") == "light", stem
    theme.click()
    assert page.locator("body").get_attribute("data-theme") == "dark", stem
    assert page.locator(".rail a").count(), stem
    if stem == "README":
        assert not page.locator("main").evaluate("e => /· [0-9]+ ·/.test(e.innerText)")
        search = page.locator(".wiki-search input")
        search.fill("thresholding")
        assert page.locator('.wiki-results a[href="thresholding.html"]').first.is_visible()
        assert not page.locator('.wiki-results a[href="visual-git.html"]').count()
        search.fill("")
    check_barber_pole = stem == "visionbook/optical_flow"
    widths = (390, 820, 1440) if check_barber_pole else (390, 1440)
    for width in widths:
        page.set_viewport_size({"width": width, "height": 850})
        if check_barber_pole:
            illustration = page.locator("#the-aperture-problem .column-margin img")
            illustration.evaluate("img => img.decode()")
            assert illustration.evaluate(
                """img => {
                    const box = img.getBoundingClientRect();
                    const next = document.querySelector('#representation-of-optical-flow h3');
                    return box.height > 0 && box.bottom <= next.getBoundingClientRect().top;
                }"""
            ), (stem, width, "Barber pole overlaps the next section")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (
            stem,
            width,
        )
        assert page.evaluate(
            """() => [...document.querySelectorAll('math')].every(m =>
              m.closest('details:not([open]), [hidden], [role=tabpanel]:not(.active), .katex-mathml') ||
              m.getBoundingClientRect().height > 0)"""
        ), stem
    page.evaluate("for (const img of document.images) img.loading = 'eager'")
    page.wait_for_function("Array.from(document.images).every(i=>i.complete)")
    assert page.evaluate("Array.from(document.images).every(i=>i.naturalWidth > 0)"), stem
    image = page.locator("img[data-wiki-zoom]:visible").first
    if image.count():
        image.press("Enter")
        page.locator("dialog.zoom img").wait_for()
        page.keyboard.press("Escape")
    if stem in {"wiki/references/scaler", "wiki/references/pca"}:
        check_sklearn(page)
    if stem == "dimred-intuitions":
        estimator = page.locator(".sk-top-container").first
        estimator.locator("summary").first.click()
        estimator.locator(".param-doc-link").first.click()
        dialog = page.locator("dialog.wiki-reference")
        assert dialog.locator("strong").inner_text() == "n_components"
        assert dialog.locator(".parameter-help").is_visible()
        dialog.locator('a[href$="pca.html#param-n_components"]').click()
        page.wait_for_url("**/pca.html*#param-n_components")
        assert page.locator("dt:target strong").first.inner_text() == "n_components"
        page.go_back()
    if stem == "detection-metrics":
        assert page.locator('main a[href^="#"]').evaluate_all(
            "links => links.every(a => document.getElementById(a.hash.slice(1)))"
        )
    if stem == "ml-scaling":
        page.locator("#wiki-sections").get_by_text(
            "Importance of Feature Scaling", exact=True
        ).click()
        assert page.locator("main > details").evaluate("e => e.open")
    if stem.startswith("wiki/references/"):
        return 0, 0  # Third-party footnotes are outside the course's first-hop link inventory.
    return check_references(page)


def main() -> None:
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    goals: dict[str, str] = json.loads((READINGS / "wiki/pages.json").read_text())
    failures: list[str] = []
    links = search_only = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        context = browser.new_context(offline=True, service_workers="block")
        # Chromium cancels redundant video range requests after buffering.
        context.on(
            "requestfailed",
            lambda r: (
                failures.append(r.url)
                if r.resource_type != "media" or r.failure != "net::ERR_ABORTED"
                else None
            ),
        )
        context.on(
            "request", lambda r: failures.append(r.url) if r.url.startswith("http") else None
        )
        references = sorted((READINGS / "wiki/references").glob("*.html"))
        for name in ["README", *goals, *("wiki/references/" + r.stem for r in references)]:
            page = context.new_page()
            page.on("pageerror", lambda error: failures.append(str(error)))
            page.set_default_timeout(6000)
            try:
                checked, missing = check_page(page, name)
                links += checked
                search_only += missing
            except Exception as exc:
                failures.append(f"{name}: {exc}")
            finally:
                page.close()
        browser.close()
    if failures:
        raise SystemExit("\n".join(failures))
    print(
        f"Checked the index, {len(goals)} readings and {len(references)} reference pages and {links} external links offline. {search_only} offer search only."
    )


if __name__ == "__main__":
    main()
