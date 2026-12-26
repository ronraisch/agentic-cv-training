# Testing interactive readings offline

The [interaction check](../../tools/check_reading_interactions.py) runs on pushes and pull requests. To run the same check locally, use Chrome with H.264 and WebGL support, Python and uv.

```bash
export CHROMIUM="$(command -v google-chrome)"
uv run --no-project --with playwright==1.55.0 --with pillow==11.3.0 python tools/check_reading_interactions.py
```

On another platform set CHROMIUM to the full browser executable path. Install the tools before disconnecting. The test opens local files with networking disabled, uses fresh browser contexts and blocks service workers. The optional YouTube players still need internet and are outside the playback check.

## Adding an interactive lesson

1. Keep scripts, media, fonts and data in the repo. Open the page directly from disk. Test a meaningful transition with a known outcome, including a reset where available. Use the real UI, including any reveal, tab or preset needed to reach the control.
2. Add specific behavior checks to the script for custom widgets. Plain sliders must change a result, graphic or simulation state. An input value changing alone is insufficient. For quizzes check incorrect and correct responses separately. Check that answers stay hidden until requested.
3. Run the script and inspect changes to [the coverage baseline](../../tools/reading-interactions.json). Add the new page and increase the relevant minimums. Lower a minimum only for deliberate removals. Discovery also covers new HTML under readings, docs/reading and docs/playgrounds.
4. For playback, the test waits for multiple video frames. It compares decoded frames of animated GIFs and tests the lesson switches in the browser. The static Git terminal prompt is a single-frame GIF. The [image check](../../tools/check_reading_images.py) separately checks browser loading and layout.

This is a behavioral regression suite. It cannot decide whether an answer key is pedagogically sound or whether an animation illustrates the right idea. Review those against the original when importing a lesson.
