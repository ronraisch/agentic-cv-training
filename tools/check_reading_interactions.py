"""Exercise local readings in offline Chromium. Run from any directory."""

import base64
import io
import json
import traceback
import os
import re
from collections import Counter
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
# One-based answers from the original MDX, independent of the shipped JS.
ANSWERS = {
    "fourier-series": [3, 1, 5],
    "attention": [3, 2, 3, 1],
    "fourier-transforms": [2, 4],
    "neural-networks": [2, 3],
    "gpt": [2, 3, 1],
    "mlp": [3, 1, 2],
    "gradient-descent": [4],
}
TOTAL = Counter()


def intuition(page, name):
    answers = iter(ANSWERS.get(name, []))
    for q in page.locator("fieldset").all():
        q.evaluate(
            "q=>{for(let p=q.parentElement;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true}"
        )
        d = q.locator("details").first
        assert not d.evaluate("d=>d.open")
        if q.locator("button").count():
            key = next(answers) - 1
            options = q.locator("label")
            for i in [*range(key), *range(key + 1, options.count()), key]:
                options.nth(i).click()
                q.locator("button").first.click()
                assert q.locator("[role=status]").inner_text() == (
                    "Correct!" if i == key else "Try another choice."
                )
                assert not d.evaluate("d=>d.open")
        else:
            q.locator("textarea").fill("My prediction")
        d.locator("summary").first.click()
        assert d.evaluate("d=>d.open") and len(d.inner_text()) > 20
        d.locator("summary").first.click()
        TOTAL["intuition quizzes"] += 1
    assert not list(answers)
    for switch in page.locator("figure .switch").all():
        img = switch.locator("..").locator("img").first
        for i in (0, 1, 0):
            switch.locator("button").nth(i).click()
            img.evaluate("async i=>await i.decode()")
            src = img.get_attribute("src")
            assert src and (src.endswith(".gif") == bool(i)), src[:70]
        TOTAL["animation switches"] += 1


def google(page):
    for form in page.locator("form.check").all():
        labels = form.locator(".choice input")
        good = [i for i, item in enumerate(labels.all()) if item.get_attribute("data-ok") == "1"]
        wrong = next(i for i in range(labels.count()) if i not in good)
        for indices, ok in [([wrong], False), (good, True)]:
            assert not form.locator(".feedback:visible").count()
            for index in indices:
                labels.nth(index).check()
            form.locator("[type=submit]").click()
            assert form.locator(".result").inner_text().startswith("Correct.") == ok
            assert form.locator(".feedback:visible").count()
            form.locator("[type=reset]").click()
            assert not form.locator(":checked,.feedback:visible").count()
        TOTAL["Google quizzes"] += 1
    for slides in page.locator(".slides").all():
        first = slides.inner_text()
        slides.locator("button:visible").first.click()
        assert first != slides.inner_text()
        slides.locator("button:visible").first.click()
        assert first == slides.inner_text()
        TOTAL["slides"] += 1
    final = page.locator("#final")
    if final.count():
        assert not final.locator(".grade:visible").count()
        for choice in ["2", "4"]:
            for key, value in [(1, 0), (4, 0), (5, 1)]:
                final.locator(f'[name=q{key}][value="{value}"]').check()
            final.locator("[name=q2]").fill(choice)
            final.locator("[name=q3]").fill("4/5")
            final.locator("button").first.click()
            assert (
                final.locator(".result")
                .inner_text()
                .startswith(("4" if choice == "2" else "5") + " / 5")
            )
            assert final.locator(".grade:visible").count() == 5
        TOTAL["final quiz"] += 1


# Exclude the slider's own value. Its lesson must update some visible output.
STATE = """el=>{
 const root=el.getRootNode();
 const local=root===document?document.body:el.closest('lr-interactive')||root.host;
 function state(node) {
  const content=[node.innerText, ...Array.from(node.querySelectorAll('svg'),s=>s.innerHTML),
   ...Array.from(node.querySelectorAll('canvas'),c=>c.toDataURL())];
  for(const n of node.querySelectorAll('*')) if(n.shadowRoot)content.push(state(n.shadowRoot));
  return content.join('|');
 }
 if(root===document)return state(local);
 let host=root.host;
 while(host.localName!=='lr-interactive')host=host.getRootNode().host;
 return JSON.stringify([host.oa.input,host.oa.output.mse,host.gradientDescentState.learningRate]);
}"""


def sliders(page):
    for i, control in enumerate(page.locator("input[type=range]").all()):
        if not control.is_visible():
            if control.get_attribute("id") in ["slider_k2", "slider_p2", "slider_s2"]:
                continue  # fixed identity branch
            if control.get_attribute("id") in ["cCx", "cCy", "cNPts", "cNoise", "rSlider"]:
                page.locator("button").nth(1).click()
        assert control.is_visible(), f"hidden slider {i}"
        original = control.input_value()
        before = control.evaluate(STATE)
        control.press("End" if original != control.get_attribute("max") else "Home")
        page.wait_for_timeout(130)
        assert original != control.input_value(), f"slider {i} did not move"
        if before == control.evaluate(STATE):
            page.wait_for_timeout(400)
            assert before != control.evaluate(STATE), f"unchanged slider {i}"
        control.evaluate(
            """(e,v)=>{e.value=v;for(const t of ['input','change'])e.dispatchEvent(new Event(t,{bubbles:true}))}""",
            original,
        )
        TOTAL["sliders"] += 1


def videos(page):
    for v in page.locator("video").all():
        v.scroll_into_view_if_needed()
        v.evaluate("""async v=>{
         v.muted=true;v.currentTime=0;
         await Promise.race([new Promise((resolve,reject)=>{
           v.requestVideoFrameCallback(()=>v.requestVideoFrameCallback(()=>resolve()));
           v.play().catch(reject);
         }),new Promise((_,reject)=>setTimeout(()=>reject(Error('video stalled '+v.currentSrc)),7000))]);
         v.pause();
         if(!v.videoWidth||v.currentTime<=0)throw Error('no playback')
        }""")
        TOTAL["videos"] += 1


def frame(canvas):
    return canvas.evaluate("e=>e.toDataURL()")


def fourier(view):
    canvas = view.locator("#canvas")
    view.locator("#running").uncheck()
    values = view.locator("input[name=data-cycles]")
    before = frame(canvas)
    values.fill("0 1 2 3")
    values.press("Enter")
    view.wait_for_timeout(180)
    assert frame(canvas) != before and view.locator("[name=data-time]").input_value()
    view.locator("#time").press("End")
    view.locator("#running").check()
    before = frame(canvas)
    view.wait_for_timeout(260)
    assert before != frame(canvas)
    TOTAL["Fourier views"] += 1


def demos(page, name):
    loc = page.locator
    if name == "index" and "visionbook" in page.url:
        loc("input[type=search]").first.fill("optical flow")
        loc(".aa-Panel a").first.wait_for()
        assert "optical flow" in loc(".aa-Panel").inner_text().lower()
        TOTAL["book search"] += 1
    if name == "interactive-fourier":
        assert len(page.frames) == 4
        for child in page.frames[1:]:
            fourier(child)
    if name == "fourier":
        page.locator("#running").uncheck()
    if name == "visual-git":
        for action in ["branch", "checkout", "merge", "push", "pull", "commit"]:
            loc("#open-" + action).click()
            loc("#ExplainGit" + action.title() + "-Container svg").first.wait_for()
        view = loc("svg").first
        before = view.text_content()
        cmd = loc("input:visible").first
        cmd.fill("git commit")
        cmd.press("Enter")
        page.wait_for_timeout(700)
        assert view.text_content() != before
    if name.startswith("sequence-modeling-with-ctc"):
        editor = loc("#alignment")
        editor.click()
        for _ in range(len(editor.text_content())):
            editor.press("Backspace")
        for key in ["a", "a", "Enter", "a", "b"]:
            editor.press(key)
        page.wait_for_function(
            """()=>[...document.querySelectorAll('#final_g text')].map(n=>n.textContent).join('').trim()==='aab'"""
        )
    if name == "hough-lines-demo":
        loc('[onclick="lineHT.preset()"]').click()
        for kind in ["line", "circle"]:
            if kind == "circle":
                loc(".tab-btn").nth(1).click()
                loc('[onclick="circleHT.preset()"]').click()
            status = loc("#line-status" if kind == "line" else "#circ-status")
            before = status.inner_text()
            loc(f'[onclick="{kind}HT.detect()"]').click()
            page.wait_for_timeout(350)
            assert status.inner_text() != before, kind
        loc(".tab-btn").first.click()
    if name == "cs231n-convolutional-networks-demo":
        page.wait_for_function("()=>fxg+fyg+fdg>0")
        loc('rect[x="500"][y="450"]').click()
        assert page.evaluate("iid===-1")
        loc('rect[x="500"][y="450"]').click()
        assert page.evaluate("iid!==-1")
    if name == "cs231n-linear-classify-demo":
        for r in loc("input[type=radio]").all():
            r.check()
        before = loc("#losstot").inner_text()
        loc('[onclick="dostep()"]').click()
        assert before != loc("#losstot").inner_text()
        loc('[onclick="startstep()"]').click()
        page.wait_for_timeout(300)
        loc('[onclick="stopstep()"]').click()
        loc('[onclick="randomizevars()"]').click()
    if name == "receptive-fields-demo":
        for b in loc("[data-point]").all():
            b.click()
            assert loc("#pt" + b.get_attribute("data-point") + ".selected").count()
    if name == "research-api":
        before = frame(loc("#digit"))
        loc("#col").click()
        assert frame(loc("#digit")) != before
        loc("#row").click()
        assert frame(loc("#digit")) == before
    if name == "research-git":
        outputs = set()
        for b in loc("#step button").all():
            b.click()
            outputs.add(loc("#result").inner_text())
        assert len(outputs) == 5
    if name == "vision-tasks":
        expected = {
            "input", "classes", "boxes", "mask", "eyes", "single", "instances", "ocr",
            "depth", "flow", "register", "track", "retrieve", "vqa",
        }
        for button in loc("#choices button").all():
            key = button.get_attribute("data-output")
            expected.remove(key)
            button.click()
            assert loc("#choices button[aria-pressed=true]").count() == 1
            assert loc("#mask").is_visible() == (key == "mask")
            assert loc("#task-photo").is_visible() == (key != "mask")
            if key not in {"mask", "input"}:
                assert loc(f"#task-photo #{key}").is_visible(), key
            assert button.inner_text() in loc("#answer").inner_text()
        assert not expected
        loc('#choices button[data-output="input"]').click()
        assert not loc("#extra [data-active]").count()
    if name == "packaging-path":
        original = loc("main > details").last
        assert not original.evaluate("d => d.open")
        loc('a[href="#p13-python-wheel"]').first.click()
        assert loc("#p13-python-wheel").is_visible()
        assert loc("main article").count() == 3
    if name == "normalization":
        loc("#try").click()
        assert loc("#delta").input_value() == "8"
        loc("#eval").check()
        loc("#reset").click()
        assert loc("#delta").input_value() == "0" and not loc("#eval").is_checked()
    if name == "hnsw-lab":
        before = frame(loc("#stage"))
        loc("#rebuild").click()
        loc("#stage").click(position={"x": 90, "y": 100})
        loc("#replay").click()
        page.wait_for_timeout(250)
        assert frame(loc("#stage")) != before
    if name == "simplesystem":
        assert page.frame_locator("iframe").locator("canvas").first.is_visible()
    if name == "surf_with_colors":
        page.wait_for_function("()=>renderer.info.render.triangles>0")
        canvas = loc("canvas")
        before = canvas.screenshot()
        canvas.hover()
        page.mouse.down()
        page.mouse.move(400, 280, steps=8)
        page.mouse.up()
        assert canvas.screenshot() != before
    if name == "regression-course":
        lab = loc("lr-interactive").last
        button = lab.locator("md-filled-button")
        step = lab.locator("md-outlined-button").first
        reset = lab.locator("md-outlined-button").last
        # A single step can be smaller than the slider's display precision.
        state = "e=>[e.oa.input.weight,e.oa.input.bias,e.oa.output.mse]"
        initial = lab.evaluate(state)
        step.click()
        page.wait_for_timeout(160)
        updated = lab.evaluate(state)
        assert updated[:2] != initial[:2] and updated[2] < initial[2]
        button.click()
        page.wait_for_timeout(300)
        assert lab.evaluate("e=>e.gradientDescentState.epoch>0")
        button.click()
        reset.click()
        page.wait_for_timeout(150)
        assert lab.evaluate(state) == initial
        TOTAL["optimizer"] += 1

    if name == "basics":
        for b in loc("input[type=button]").all():
            before = loc("input[type=range]").evaluate_all("es=>es.map(e=>e.value)")
            b.click()
            assert before != loc("input[type=range]").evaluate_all("es=>es.map(e=>e.value)"), (
                b.get_attribute("id")
            )
        for b in loc("button[data-type=plus]").all():
            field = loc('input[name="' + b.get_attribute("data-field") + '"]')
            old = int(field.input_value())
            b.click()
            assert int(field.input_value()) == old + 1
    if name == "feedforward":
        for item in loc("[name=person]").all():
            item.check()
    for group in loc("section.try").all():
        outputs = set()
        for button in group.locator("button").all():
            button.click()
            outputs.add(group.locator("output").inner_text())
        assert len(outputs) == group.locator("button").count()
        TOTAL["examples"] += 1
    for panel in loc("[data-trace]").all():
        initial = panel.locator("output").inner_text()
        answers = set()
        for select in panel.locator("select").all():
            select.select_option(index=1)
            answers.add(panel.locator("output").inner_text())
        assert answers - {initial}
        panel.locator("button").click()
        assert panel.locator("output").inner_text() == initial
        TOTAL["traces"] += 1
    for tab in loc("[role=tab][aria-controls],.mdl-tabs__tab").all():
        tab.click()
        panel = tab.get_attribute("aria-controls")
        if panel:
            assert loc("#" + panel).is_visible()
        else:
            assert tab.get_attribute("aria-pressed") == "true"
        TOTAL["tabs"] += 1


def check_gif(source):
    with Image.open(source) as im:
        assert im.is_animated, source
        first = im.convert("RGB").tobytes()
        changed = False
        for k in sorted(
            {im.n_frames // 4, im.n_frames // 2, 3 * im.n_frames // 4, im.n_frames - 1}
        ):
            im.seek(k)
            changed |= im.convert("RGB").tobytes() != first
        assert changed, source
        TOTAL["animated GIFs"] += 1


def animations():
    for gif in (ROOT / "readings").rglob("*.gif"):
        if gif.name != "prompt.gif":
            check_gif(gif)
    for p in (ROOT / "readings/visionbook").glob("*.html"):
        for data in re.findall("data:image/gif;base64,([a-zA-Z0-9+/=]+)", p.read_text()):
            check_gif(io.BytesIO(base64.b64decode(data)))


def more(page, name):
    loc = page.locator
    if name in ["neural-networks", "neural-network-analysis"]:
        grids = loc('svg[viewBox="0 0 640 480"] rect[width="400"][height="400"][fill=transparent]')
        assert grids.count() == (1 if name == "neural-networks" else 2), grids.count()
        for grid in grids.all():
            grid.scroll_into_view_if_needed()
            before = grid.evaluate("e=>e.parentNode.innerHTML")
            grid.hover()
            box = grid.bounding_box()
            page.mouse.down()
            page.mouse.move(
                box["x"] + box["width"] * 0.55, box["y"] + box["height"] * 0.75, steps=9
            )
            page.mouse.up()
            page.wait_for_timeout(260)
            assert before != grid.evaluate("e=>e.parentNode.innerHTML")
            TOTAL["digit grids"] += 1
    if name == "fourier-transforms":
        assert loc(".p5Canvas").count() == 4
        for c in loc(".p5Canvas").all():
            c.scroll_into_view_if_needed()
            box = c.bounding_box()
            for x in [0.55, 0.78]:
                c.hover(position={"x": box["width"] * x, "y": box["height"] * 0.7})
                page.wait_for_timeout(340)
                if x == 0.55:
                    before = frame(c)
            assert frame(c) != before, c.get_attribute("id")
            TOTAL["frequency plots"] += 1
    if name == "decision-boundaries":
        loc("#step").click()
        assert loc("#stats").inner_text().startswith("25 updates")
        loc("#run").click()
        page.wait_for_timeout(160)
        loc("#run").click()
        loc("#reset").click()
        assert loc("#stats").inner_text().startswith("0 updates")
    for q in loc("select").all():
        if q.is_visible() and q.locator("option").count() > 1:
            old = q.evaluate("q=>q.selectedIndex")
            q.select_option(index=int(old == 0))
            assert q.evaluate("q=>q.selectedIndex") != old
            q.select_option(index=old)
            TOTAL["selects"] += 1
    for b in loc("[data-pattern]").all():
        b.click()
        assert b.get_attribute("aria-pressed") == "true"
    count = page.evaluate("""()=>{
      let n=0;
      for(const d of document.querySelectorAll('details')) {
        const s=d.querySelector(':scope > summary');
        if(!s) throw Error('missing summary');
        const old=d.open;
        s.click();
        if(d.open===old) throw Error('failed to toggle: '+s.textContent);
        s.click();
        if(d.open!==old) throw Error('failed to restore');
        n++;
      }
      return n
    }""")
    TOTAL["disclosures"] += count


def exercise(page, path):
    name = path.stem
    if path.parent.name == "intuition":
        page.locator("main").first.wait_for()
        page.evaluate("()=>MathJax.startup.promise.then(()=>true)")
        intuition(page, name)
    if name in ["regression-course", "fairness-course"]:
        google(page)
    if name == "ml-introduction":
        for f in page.locator("fieldset").all():
            for b in f.locator("button").all():
                b.click()
                assert (
                    f.locator("output")
                    .inner_text()
                    .startswith(
                        "Correct." if b.get_attribute("correct") is not None else "Try again."
                    )
                )
            TOTAL["ML quizzes"] += 1
    # Parallel framework tabs were replaced with one PyTorch example per group.
    expected_examples = {"maximum-likelihood": 7, "statistics-d2l": 12, "gradient-descent": 11}
    if path.parent == ROOT / "readings" and name in expected_examples:
        examples = page.locator("section.torch-example")
        assert examples.count() == expected_examples[name], name
        for example in examples.all():
            assert example.is_visible() and example.locator("strong").first.inner_text() == "PyTorch"
            assert example.locator("pre,img,p").count() > 0
            TOTAL["PyTorch examples"] += 1
    demos(page, name)
    more(page, name)
    videos(page)
    sliders(page)


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    failures = []
    expected = json.loads(Path(__file__).with_name("reading-interactions.json").read_text())
    checked = set()
    animations()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("CHROMIUM"), args=["--enable-unsafe-swiftshader"]
        )
        for root in ["readings", "docs/reading", "docs/playgrounds"]:
            for path in sorted((ROOT / root).rglob("*.html")):
                if not re.search(
                    r"<script|<video|<input|<button|<details|<canvas|<select|<textarea",
                    path.read_text(),
                    re.I,
                ):
                    continue
                name = path.relative_to(ROOT).as_posix()
                page = browser.new_page(offline=True, service_workers="block")
                page.set_default_timeout(9000)
                page.on("pageerror", lambda err: failures.append((name, str(err)[:160])))

                def failed(req, current=name):
                    # Browsers abort redundant range requests when a video is
                    # paused. Actual frame advancement is checked separately.
                    if (
                        req.resource_type
                        in ("script", "stylesheet", "image", "font", "xhr", "fetch")
                        and req.failure != "net::ERR_ABORTED"
                    ):
                        failures.append((current, req.url[:165], req.failure))

                page.on("requestfailed", failed)
                try:
                    page.goto(path.as_uri(), timeout=30000)
                    exercise(page, path)
                    checked.add(name)
                except Exception as e:
                    traceback.print_exc(limit=3)
                    failures.append((name, str(e)[:150]))
                finally:
                    page.close()
        browser.close()
    for path in sorted(set(expected["pages"]) - checked):
        failures.append((path, "page no longer exercised"))
    for kind, minimum in expected["minimums"].items():
        if TOTAL[kind] < minimum:
            failures.append((kind, TOTAL[kind], minimum))
    print(f"Exercised {len(checked)} offline pages", dict(TOTAL), flush=True)
    for failure in failures:
        print(failure)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
