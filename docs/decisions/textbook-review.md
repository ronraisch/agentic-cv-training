# Offline textbook review

See the [later trainee review](trainee-review.md) for misunderstandings, corrections and transfer questions across all 41 readings.

Open the [chapter index](../reading/chapter-index.html) from an extracted checkout in a browser. The HTML edition has the controls. The generated Markdown edition contains the static explanations, figures and code. Remote videos and source links need network access. No server or package installation is needed to read the HTML.

## Scope and decision

The [inventory](reading-inventory.md) identifies 31 indexed chapters, three extensions and seven companion lessons. All 41 received substantive revisions. We kept useful explanations, questions, source figures and implementation details. We left twelve explicitly preserved historical handouts intact, including the old metrics notes and Python handout. Their historical instructions do not supersede current readings. The remaining seven HTML pages are stage syllabi, indexes and provenance. Exercise specifications, mentor guides, software reference manuals and archived sources were outside the article rewrite.

All 41 passed the editorial review under the scope below. These are agent assessments. There was no human reader study. The scores are provisional estimates and are not measured learning outcomes. All ratings meet the individual thresholds in the [review guide](illustrated-reading.md). Scores span 85–94, with 12 at 85–87, 20 at 88–90 and 9 at 91–94. The mean is 88.9 and the median is 89. The C++ extension still changes topics abruptly. The advanced learning and probability extensions give less visual space to later survey topics. The development companion demonstrates the failure on a miniature data set rather than the full application. These four scored 85.

## Evidence by article

* [Development and three companions](dev-review.md) records execution, control combinations, visual reconstruction and concerns. The second reader confirmed the frame identity, cache and coordinate examples. We clarified the current working directory, stable job ID and packed sign formula. The torch companion now runs the second backward pass and handles uneven batches.
* [Classical vision and three companions](cv-review.md) covers sampling, geometry, matching, clouds and time. The second reader identified the need for general position in the homography heading and a way to trace Hough votes without relying on color. We fixed both and restored the mentor links to the exercise.
* [Machine learning and evaluation](ml-review.md) covers eight articles and a companion. The second reader identified a ranking heading that contradicted a fixed-order example and a duplicated scatterplot. The revision holds coordinates fixed and visibly changes the labels. The positive direction of improvement is explicit.
* [Deep learning](deep-review.md) records the reduced-view findings and changes for each of 17 chapters. Reviewers first inspected reduced images before reading the corresponding full articles. The translation chapter was independently checked on a phone-sized viewport. The worked examples are controlled calculations with illustrative inputs.

## Acceptance tests

The findings below apply to each inventory row together with its linked evidence. A pass means the applicable check was satisfied for the teaching example. It does not certify a production system. Independent agents reviewed groups of articles. They were not five separate human specialists per article.

| Test | Result and evidence |
|---|---|
| 1. Correctness | Pass. Authors checked the demonstrated arithmetic and code. Independent reviewers checked selected results and identified scope and unit errors corrected before integration. |
| 2. Expert scroll | Editorial pass. Reduced captures, page scrolling and reconstructions are recorded by group. Weak headings were revised. |
| 3. Beginner comprehension | Editorial pass. Used prior concepts and inspected missing transitions such as the switch between loss conventions. No novice cohort was tested. |
| 4. Visual necessity | Editorial pass. The figures or worked tables expose the intermediate states identified in each review. A text-only version would require reconstructing them. |
| 5. Motivation | Editorial pass. The problem and simpler approach are connected to a decision in each inventory row. |
| 6. Mathematics | Pass at the assigned depth. Numerical checks and derivations support reconstruction. Conceptual routes use operational traces where a derivation would be inappropriate. |
| 7. Transfer | Editorial pass. The reviews identify changed inputs or counterexamples. No learner performance scores were collected. |
| 8. Implementation | Pass for worked examples. The group reports distinguish executed calculations from production integration and optional assets. |
| 9. Failure cases | Editorial pass. Examples include a retry, a wrong correspondence, leakage, an incorrect mask, and a delay budget missed by batching. |
| 10. Layout and controls | Pass in Chromium. Narrow and desktop checks covered image decoding, keyboard use, reset where supplied, and overflow. The companions used a local Markdown rendering. Cross-browser and assistive technology testing remain open. |
| 11. Offline | Pass. All 53 HTML pages opened locally with networking disabled. External provenance and videos are optional for the reading checks. |
| 12. Preservation | Pass against main as detailed below. |

## Curriculum and baseline

The source was main at a4d734cd. We examined the curriculum changes in a1b4f944 and 8451d194, the guard in a4d734cd and synchronization in c246ba14. Prior offline branch work is kept in history only. The syllabus files, reading manifest, source map, exercise order, mentor files and required curriculum checker are unchanged from main. The HTML comparison found no lost original IDs or link destinations. All 52 self-check sections remain. The deployment answer adds the conditions needed for safe feature caching.

Timing decorators, ensembles, stereo, dense correspondence, occlusion, parallax, recurrent and generative sketches, depth, retrieval-augmented generation, MRR, detection AP and precision–recall remain. FFT and pose retain optional status. The retirement checks passed. Earlier historical source text stays labeled as historical.

## Repeat the checks

From the checkout root, use the approved environment with the development, CPU torch, components and MCP extras. The optional [browser checker](../../tools/check_illustrated_reading.py) needs NumPy, Playwright and an installed Chromium. The screenshot directory is a local review aid. It need not be committed.

```sh
python tools/render_reading_markdown.py --check
python tools/check_reading.py
python tools/check_course_links.py
python tools/check_illustrated_reading.py --chromium /path/to/chromium --screens /tmp/reading-review
uv run --no-sync pytest -rs
uv run --no-sync ruff check .
uv run --no-sync researchlab-demo smoke --root artifacts/baseline-check
```

The local suite returned 57 passes and two skips. The two tests require pinned models and a real positive plate image, or the COCO8 fixture. Lint and the procedural smoke run passed. The browser checker compared 18 combinations of query, gain and mask with NumPy and checked seven additional deep learning controls at their limits and after reset. The other groups report their own control and code checks. These checks do not measure comprehension or actual model performance.
