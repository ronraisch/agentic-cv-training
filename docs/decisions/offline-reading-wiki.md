# Prepare and check an offline reading

Can a trainee open the [library](../../readings/README.html) from disk, understand the lesson and try its examples without a network connection? Open [the filtering lesson](../../readings/1-image-filters.html) as a reference. Its plots, results and exercises stay in the article even when Python is hidden.

## Add an existing assignment

1. Check the [review desk](reading-review.html) for a decision about the topic, source or scope. You can apply the common layout while human review is pending. Keep the source intact unless the reviewer explicitly requested an edit. Track source versions, panel scores and exceptions in the [review log](../../readings/REVIEWS.md) and [source records](../../readings/source-reviews.json). Keep scores out of student pages and navigation. New candidates still go through [source review](../../.agents/skills/review-readings/SKILL.md).
2. Add one line under the appropriate stage and topic in the [reading list](../../readings/README.md). Follow the format `- [Title](file.md) · [Source](https://example.org/article)`. Use the actual HTML path relative to the readings folder without its extension as the key in [pages.json](../../readings/wiki/pages.json). A nested chapter uses a key such as `visionbook/optical_flow`. Write a one-sentence goal that the trainee can try, for example “Choose a threshold for a scene with uneven lighting.” Keep the two lesson navigation markers in the browser file.
3. Run the commands below from the repository root. The [navigation renderer](../../tools/render_reading_navigation.py) attaches the shared [styles](../../readings/wiki/reader.css) and [reader controls](../../readings/wiki/reader.js). Edit the shared files once. The browser needs no server, build step or network to open the resulting files.

```sh
python3 tools/render_reading_navigation.py
python3 tools/render_reading_navigation.py --check
python3 tools/check_course_links.py
python3 tools/check_reading.py
python3 tools/render_reading_markdown.py --check
python3 tools/check_reading_scores.py
python3 tools/check_source_reviews.py
```

## Adapt content without losing it

- Read the original illustrations first, then the full article. Compare the order and count of figures, headings, worked results, equations and exercises with the offline edition. Keep stable IDs and attribution. Record the comparison in [the editorial log](reading-candidates.md).
- For a notebook, keep the plots, numerical outputs and reasoning visible. Replace instructions that require running cells with an observation or a prediction. Make code optional. For a slide deck, insert guidance immediately after the relevant heading. Never collapse the full lesson unless the reviewer explicitly chose a shorter reading.
- To add an explanation, create a fragment under `readings/guides/` with the reading filename followed by `.inc`. The fragment uses URLs relative to the final reading. Start each insertion with a marker such as `<!-- after epipolar-line -->` using an existing heading ID. Follow the [geometry example](../../readings/guides/part1-basics-and-two-view-geometry.html.inc). For a reading route beneath the first title, start the fragment with `<!-- after-title -->`. For a nested book chapter use its Markdown stem and URLs relative to the book chapter. Git, scaling and packaging have special layouts.
- Rebuild a changed Markdown-backed article with [the browser renderer](../../tools/build_browser_readings.py) and Pandoc before running navigation. Preserve hand-built and audited editions. Use MathML and the bundled math font. Inspect fractions, matrices and long equations on a narrow screen. Keep applications with their own controls in an iframe or linked local page. Verify an actual state change and reload saved progress.
- In API documentation, keep the signature, parameters, types, defaults, returns and examples together. Preserve Sphinx classes such as `sig`, `field-list` and `classifier` for the [API styles](../../readings/wiki/sphinx.css). Add a short `data-toc` label to method signatures and major fields. Give parameter definitions stable IDs such as `param-max_depth` so links from estimator diagrams land on the right setting. Check [StandardScaler](../../readings/wiki/references/scaler.html#parameters) and the [decision tree](../../readings/wiki/references/sklearn-tree.html#param-max_depth).
- Keep images, fonts, video, scripts, models and required data local. For a missing runtime asset follow [offline setup](../setup/OFFLINE_SETUP.md). Do not add silent downloads.

## Decide which references to package

Follow each link a trainee would need to finish the lesson. Save the actual dependency locally or link an equivalent local lesson covering the decision. Preserve the original URL. In the reader's reference list, add a distinctive URL match, an explanation, a local file or anchor and useful search terms. Check the destination by opening it. Identify supporting notes as related material. Only optional references may fall back to search alone. Avoid recursively copying an entire documentation website.

## Test the release

Use the same local Chromium and Python dependencies as [the interaction checks](reading-interactions.md). Set CHROMIUM to your installed executable. Prepare the environment before disconnecting.

```sh
uv run --offline --no-project --with playwright==1.55.0 --with pillow==11.3.0 python tools/check_reading_wiki.py
uv run --offline --no-project --with playwright==1.55.0 --with pillow==11.3.0 python tools/check_reading_interactions.py
```

Also run [the image audit](../../tools/check_reading_images.py) with Pandoc installed, and [the math audit](../../tools/check_rendered_math.py). Run the image audit separately from Markdown regeneration because it creates temporary HTML previews next to the Markdown files.

The [wiki check](../../tools/check_reading_wiki.py) opens the index, every assignment and every local reference from disk with networking disabled. It checks search, dark and light mode, mobile and desktop widths, figure enlargement, visible math, image loading, API navigation, the expanded scaling notebook and outbound links in the index and lessons. The report counts link occurrences, including repeated citations. A search suggestion means the web page is unavailable offline. Check required references manually and verify both HTML and Markdown before approval.

## Coverage and review status

All 96 original assignments use the shared reader. The [second export](reading-candidates.md#second-export) leaves 94 in sequence. The review desk keeps stable IDs for all 100 decisions. The first seven human decisions cover eight pages because the geometry chapters share one decision. See the [decision notes](reading-candidates.md#nirs-first-exported-decisions) for scope. Use each reviewer’s own export to count confirmed decisions. Check topic relevance, source quality, then any edits to the offline edition.

The [Git game](../../readings/learn-git/index.html) and standalone demos retain their controls. Check [saved progress](../../readings/learn-git/README.md) by completing a level and reloading. Six video embeds in five readings now have an optional original link and a local activity or figure. The [ML introduction](../../readings/ml-introduction.html), [attention](../../readings/attention.html), [Transformer](../../readings/illustrated-transformer.html), [diffusion](../../readings/illustrated-stable-diffusion.html) and [explainability](../../readings/explainable-ai.html) lessons open without contacting a video provider.

## Appearance and supporting pages

The reader opens in dark mode. Use the Light or Dark button to change it. Local storage remembers the choice when available. Normal same-tab file links also carry the preference across pages. Check keyboard focus and both palettes before shipping. Keep the colors of photographs, plots and simulation surfaces intact.

For high-use references, put a static copy of the article under [the reference directory](../../readings/wiki/references/). Include the source URL, preserve section IDs, package its instructional images and remove remote execution, tracking and site navigation. Use the same reader stylesheet and script with the stage set to Reference. Load [the reference mappings](../../readings/wiki/related.js) before the reader script. Register the distinctive URL in `readingCopies`. Use `readingRelated` for a related local lesson, explanation and search terms. Verify one link to a specific section, not just the landing page. Keep explanatory cards available for narrower questions. Footnotes inside supporting documents may still require the web.

Examples include the [Git chapter](../../readings/wiki/references/git.html), [AI coding dictionary](../../readings/wiki/references/dictionary.html), [skills catalog](../../readings/wiki/references/skills.html), [StandardScaler](../../readings/wiki/references/scaler.html), [PCA](../../readings/wiki/references/pca.html), [denoising example](../../readings/wiki/references/denoise.html) and [rank filters](../../readings/wiki/references/rank.html). The catalog is a snapshot. Consult your lead and the installed instructions before using a skill.


The [machine learning glossary](../../readings/wiki/references/ml-glossary.html) contains 59 linked terms from Google, eight local illustrations and MathML formulas. Older fragment names still work. The loss sums use one-based indexing for the examples. The [logistic regression](../../readings/wiki/references/sklearn-logistic.html#param-C) and [AdaBoost](../../readings/wiki/references/sklearn-ada.html) docs match the 1.8 estimator diagrams. The [archived instructions](../../readings/wiki/references/skills-snapshot.html) preserve the longer skills reference separately from the short exercise.
