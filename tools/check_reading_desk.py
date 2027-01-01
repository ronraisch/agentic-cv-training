"""Exercise the editorial desk from disk in a fresh offline browser context."""

import json
import os
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import Page, sync_playwright

from check_course_links import ROOT, anchors

DESK = ROOT / "docs/decisions/reading-review.html"


def check_target(href: str) -> None:
    target = urlsplit(href)
    path = Path(unquote(target.path)).resolve()
    assert target.scheme == "file" and path.is_relative_to(ROOT) and path.is_file(), href
    if target.fragment:
        assert unquote(target.fragment) in anchors(path), href


def check_handoff(page: Page) -> None:
    page.goto(DESK.as_uri() + "#handoff")
    assert page.locator("#list button").count() == 13
    for reading in (38, 46, 49, 50, 65, 75, 98):
        if not page.locator("#list").is_visible():
            page.click("#mobile")
        page.click(f'[data-id="{reading}"]')
        href = page.locator(".candidate h2 a").get_attribute("href")
        assert href in page.locator(".card a").evaluate_all("links => links.map(a => a.href)")
    assert page.evaluate("state.rows") == {}
    page.goto(DESK.with_name("reading-previews.html").as_uri())
    for href in page.locator("a").evaluate_all("links => links.map(a => a.href)"):
        if "reading-review.html#reading-" not in href:
            check_target(href)
    for width in (390, 1240):
        page.set_viewport_size({"width": width, "height": 840})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        for control in page.locator("select,input").all():
            output = page.locator("article output")
            before = output.all_text_contents()
            options = control.locator("option").count()
            if options:
                control.select_option(index=options - 1 if width == 390 else 0)
            else:
                control.press("End" if width == 390 else "Home")
            assert output.all_text_contents() != before, control.get_attribute("id")
    page.set_viewport_size({"width": 390, "height": 840})


def check_route(page: Page) -> None:
    page.goto(DESK.as_uri() + "#course")
    assert page.locator(".order-list").count() == 4
    for href in page.locator("main a").evaluate_all("links => links.map(a => a.href)"):
        check_target(href)
    page.evaluate("""() => {
      const ids = [...document.querySelectorAll('.path button')].map(b => +b.dataset.open);
      const expected = data.map(r => r.i);
      if (ids.length !== 100 || new Set(ids).size !== ids.length ||
          expected.some(id => !ids.includes(id)) ||
          document.querySelectorAll('[data-open]').length === 0 ||
          [...document.querySelectorAll('[data-open]')].some(b => !ids.includes(+b.dataset.open)) ||
          astraRecommendations.length !== ids.length ||
          !ids.every((id,i) => astraRecommendations[i].id === id))
        throw Error('Missing, repeated or misplaced recommendation');
      for (const d of document.querySelectorAll('.order-list')) d.open = true;
    }""")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator(".finding [data-open='65']").click()
    assert page.locator("h1").inner_text() == "Image convolutions"
    page.click("#back-route")
    assert page.locator(".order-list[open]").count() == 4
    for batch, count in (("joint", 3), ("facts", 5), ("revisit", 7), ("handoff", 13)):
        page.click(f'[data-batch="{batch}"]')
        assert page.locator("#list button").count() == count
        page.click("#course")
    page.click("#clear")


def check_choices(page: Page) -> None:
    """Exercise the real form controls without approving a single suggestion."""
    targets: list[str] = page.evaluate("""() => {
      const links = new Set();
      for (const r of data) {
        const a = recommendations.get(r.i);
        const omit = a.topic === 'Omit';
        if (a.title !== r.t || !topics.includes(a.topic) ||
            ![a.why,a.notes,a.check,a.lab,a.block,a.when].every(s=>s.trim()) ||
            (omit ? a.pick || a.edit : !sources(r).includes(a.pick) || (a.pick !== "Find another source" && !edits.includes(a.edit))) ||
            !Number.isInteger(a.minutes) || (a.topic==='Core' ? a.minutes<=0 : a.minutes!==0))
          throw Error('Invalid proposal for '+r.t);
        document.querySelector('[data-id="'+r.i+'"]').click();
        if (document.documentElement.scrollWidth > innerWidth) throw Error('Overflow for '+r.t);
        for (const link of document.querySelectorAll('main a[href]'))
          if (link.protocol === 'file:') links.add(link.href);
        $('fill').click();
        for (const key of ['topic','pick','edit']) {
          const field = document.querySelector('input[name='+key+']:checked');
          if ((field?.value || '') !== a[key]) throw Error('Wrong '+key+' for '+r.t);
        }
        if ($('notes').value !== a.notes || $('accept').disabled !== (a.pick === 'Find another source') ||
            $('meter').value || state.rows[r.i] || document.documentElement.scrollWidth > innerWidth)
          throw Error('Invalid draft for '+r.t);
      }
      return [...links];
    }""")
    for href in targets:
        check_target(href)
    page.reload()
    page.click("#mobile")
    page.select_option("#mode", "draft")
    assert page.locator("#list button").count() == 100
    page.select_option("#mode", "Core")
    expected = page.evaluate("astraRecommendations.filter(a => a.topic === 'Core').map(a => a.id)")
    visible = page.locator("#list button").evaluate_all("rows => rows.map(r => +r.dataset.id)")
    assert sorted(visible) == sorted(expected)
    page.check("#blind")
    assert page.locator(".advice, #fill").count() == 0
    assert page.locator("#list button").count() == 100
    page.uncheck("#blind")


def import_file(page: Page, action: str, contents: bytes) -> None:
    page.click("#share")
    with page.expect_file_chooser() as chooser:
        page.click("#" + action)
    chooser.value.set_files(
        {"name": "review.json", "mimeType": "application/json", "buffer": contents}
    )
    page.wait_for_function("!document.getElementById('file').value")


def check_decisions(page: Page) -> None:
    page.set_viewport_size({"width": 1280, "height": 850})
    page.click('[data-id="40"]')
    page.fill("#notes", "")
    assert page.is_disabled("#accept")
    page.fill("#notes", "Truck queue + local AP")
    page.check('input[name="topic"][value="Optional"]')
    page.fill("#who", "Reviewer")
    page.click("#accept")
    page.reload()
    assert page.input_value("#notes") == "Truck queue + local AP"
    assert page.locator("#meter").evaluate("m => m.value") == 1
    page.click("#fill")
    page.fill("#notes", "New draft")
    page.reload()
    assert page.input_value("#notes") == "New draft"
    with page.expect_download() as download:
        page.click("#export")
    exported = download.value.path().read_bytes()
    backup = json.loads(exported)
    assert len(backup["rows"]) == 1 and len(backup["drafts"]) == 100
    assert backup["rows"]["40"]["notes"] == "Truck queue + local AP"
    assert backup["drafts"]["40"]["notes"] == "New draft"
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.click("#accept")
    assert page.is_visible("#discard")
    page.once("dialog", lambda dialog: dialog.accept())
    page.click("#discard")
    assert page.input_value("#notes") == "Truck queue + local AP"
    page.once("dialog", lambda dialog: dialog.accept())
    import_file(page, "restore", exported)
    assert page.input_value("#notes") == "New draft"
    page.once("dialog", lambda dialog: dialog.accept())
    page.click("#accept")
    import_file(page, "compare", exported)
    assert "Truck queue + local AP" in page.inner_text(".peer")
    assert "New draft" not in page.inner_text(".peer")
    page.select_option("#mode", "x")
    assert page.locator("#list button").count() == 1
    page.click("#clear")
    del backup["drafts"]
    page.once("dialog", lambda dialog: dialog.accept())
    import_file(page, "restore", json.dumps(backup).encode())
    page.reload()
    assert page.input_value("#notes") == "Truck queue + local AP"
    assert page.locator(".proposal-draft, .peer").count() == 0
    page.click('[data-id="48"]')
    page.check('input[value="Omit"]')
    assert page.locator("#meter").evaluate("m => m.value") == 2
    page.click("#next")
    assert page.locator("#notes").input_value() == ""


def main() -> None:
    errors: list[str] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
        context = browser.new_context(offline=True, viewport={"width": 390, "height": 840})
        page = context.new_page()
        page.set_default_timeout(5000)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("requestfailed", lambda req: errors.append(req.url))
        check_handoff(page)
        check_route(page)
        check_choices(page)
        check_decisions(page)
        browser.close()
    assert not errors, errors
    print(
        "Reading desk passed offline. 100 drafts, local links, confirmation and JSON round trips."
    )


if __name__ == "__main__":
    main()
