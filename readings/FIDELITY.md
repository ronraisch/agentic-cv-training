# Offline edition checks

[Browser index](README.html) · [All sources and scores](REVIEWS.md)

## The Illustrated Transformer

[Jay Alammar’s original](https://jalammar.github.io/illustrated-transformer/) · [Offline HTML](illustrated-transformer.html) · [Original attention prerequisite](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/) · [Offline prerequisite](attention.html)

The previous Markdown edition rendered 37 images but converted the YouTube player to a link. In a case-insensitive comparison of English words and numbers, 4,270 of 4,275 original tokens aligned. This was a formatting conversion, not a verified visual replica. Use the HTML edition.

![Original at left and offline article at right, showing the encoder and decoder](transformer-comparison.png)

The left panel shows the source HTML loaded with cached styles and images in Chromium, the right panel the locally saved article. At 1050 × 860 the first comparison produced identical screenshots. The final navigation shifted text rendering slightly. The panels above show the final comparison. That result applies to the pictured viewport. Across the article the normalized text, heading and figure sequence, image dimensions and image bytes matched, including both animated decoding GIFs and the equations in figures. Browser tests excluded advertising, site navigation, analytics and live YouTube playback. The local page adds navigation, credit and a video title.

## All readings

The [source catalog](source-catalog.md) records comparison sheets where available. Course guides and local exercises have no identical external original. The SSD and Blitz sheets predate the removal of redundant PyTorch references.

The sheets compare the rendered article body with the offline page in Chromium. Open a sheet to see the source on the left and the current copy on the right. Three-column sheets also show the earlier version in the middle. Some compare full pages and others sample positions from the beginning through the end. The evidence is compressed for the repository. It cannot establish pixel equality at every scroll position.

For sources served as HTML, the comparison used cached article markup. Most comparisons share local typography, rendering adjustments and image assets. Some reference and offline pages therefore use the same conversion code. The comparisons check content flow and can miss errors common to both sides. The notebook and textbook checks use the pinned author's files. OpenCV's live site blocked the browser, and D2L's live chapters differ from the revisions in the course. Generated D2L notebook outputs are outside the source Markdown. The TinyTorch reference shows unexpanded listing directives where the local edition includes the code.

### What changed

- The NumPy SVD reading now includes the six example plots. PyTorch distillation includes the original training logs. Long logs scroll within the page.
- Notebook repairs include missing tables, progress output, captions and escaped HTML. The D2L editions restore captions, lists, framework labels and cross-references.
- The Distill receptive field diagrams and CTC editor work within the readings. Stanford's demos open locally. Course quizzes and framework tabs retain their interactive controls where provided.
- Attention precedes the Transformer. CS231n Part 2 introduces initialization, regularization and loss before the separate normalization reading.
- Google exercises use local JavaScript and local feedback. Course completion does not sync with Google.

### Limits

The [coding dictionary](ai-coding-dictionary.md) is a local course glossary. Permission to redistribute the entire original text and screenshots is unverified, so its row records the comparison without a sheet. The skills reading uses Matt Pocock’s upstream skill files with required and optional sections. It does not reproduce the AI Hero website design.

YouTube, Arpeggio, hosted inference demos, optional further reading and some textbook cross-references require internet access. Code samples can need datasets, installed packages or compute. A rendered comparison does not test the results of running each author's code. The catalog lists remaining external background by reading.

Browser navigation follows [README.md](README.md). Use `python tools/render_reading_navigation.py` after changing the sequence. The Markdown converter preserves custom HTML editions. The [browser index](README.html) opens those editions directly.

### GitHub math and Markdown sources

The Otsu equations in [Image thresholding](thresholding.md) exposed a bug that a successful MathML preview missed. Markdown could consume a backslash before an ampersand, leaving the math renderer with an alignment character outside an alignment environment. Use fenced blocks with the language `math` for display equations. For inline TeX containing escaped Markdown punctuation, use GitHub’s dollar-and-backtick delimiters. Give a left superscript its own empty group after a spacing command. The importer protects the delimiters and the browser generator converts them back to TeX for MathML. Run `python tools/check_reading_math.py` before publishing. This check guards the markup. It does not run GitHub’s live renderer.

For an upstream README, keep Markdown as the source and generate the browser view from it. [Finding Lane Lines on the Road](finding-lane-lines-on-the-road.md) uses the project README instead of the separate shorter blog post. The [comparison](comparisons/finding-lane-lines-on-the-road.webp) uses the same browser styling on both sides. The source and offline Markdown bodies matched after reversing image paths and removing the local credit and navigation. All 14 images matched byte for byte and all 19 code blocks matched in the browser.

The Linux, FastAPI and GitLab exercises are separate from the [source ratings](REVIEWS.md#source-calibration). The [visual Git comparison](comparisons/visual-git.webp) uses the upstream page with local dependency paths on the left and the course edition on the right. It samples four of the six selected panels. The sandbox simulates commands without touching a repository.

## Multiple View Geometry and Fourier analysis

The geometry comparison uses the two supplied Markdown files as the reference. The Oxford link identifies the original lecture. The left panels render the supplied Markdown with MathML. The right panels use the course pages with source credits, GitHub math delimiters and navigation. All 56 PNGs match the archive byte for byte. The two earlier camera readings remain outside the sequence.

The Fourier comparison uses BetterExplained’s article body and cached images with the same typography on both sides. The offline edition keeps all 12 article illustrations and equations, serves the three simulations from local files and replaces two YouTube embeds with titled links. Videos and external references need a connection. The panels sample the visual flow. The offline checks also cover image order, formula rendering and changes to each simulation input.

## Foundations of Computer Vision and new interactive readings

[Full offline book](visionbook/index.html) · [MIT web edition](https://visionbook.mit.edu/) · [Copyright](visionbook/copyright.html)

All 75 pages stay together. The four MIT references use Markdown links. Browser navigation opens the local chapters directly. Figures are encoded for the browser as WebP at up to 2,000 pixels per side. The source pages retain the authors’ text, chapter order, captions and credit lines. MathJax, search data and the 3D model are local. External resources, including Colab, require a connection. The online chat widget was removed.

[Hough lines](hough-lines.md) uses Ron’s supplied Markdown and three original images. The [local visualization](hough-lines-demo.html) uses Hanbyul Joo’s supplied [SNU demo](https://jhugestar.github.io/snu-vision-lecture/hough-transform/hough_viz.html) with system fonts. For the circle experiment, place points manually before changing the radius.

[Morphological filtering](morphological-filtering.html) includes ten scikit-image figures. [Visualizing the receptive field](visual-receptive-field.html) uses the UvA notebook section from masked convolutions through the receptive-field visualization. [HNSW Lab](hnsw-lab.html) bundles the original modules into one script for local use.

## Optional 3Blue1Brown lessons

These nine introductions use the [3Blue1Brown lesson sources](https://github.com/3b1b/3Blue1Brown.com/tree/main/app/pages/lessons) with permission for this training repository. Each header links to the original and credits the contributors. The lessons remain outside the scored sequence.

The local renderer uses the original lesson text, figures, questions, explanations and interactive examples. It replaces the site menus, inline previews and media controls with local links, expandable explanations and image or animation switches. All 46 short videos are silent looping GIFs. The full YouTube talks and outside references require internet access. Keep the intuition folder alongside the visionbook folder for local math rendering.

The offline preview checks covered the nine introductions, 18 multiple-choice questions and five free responses. Choosing an option and checking it leaves the solution collapsed. The reader can open and close each explanation independently.

## Python examples and API practice

The course editions of Contingent, the Matt Pocock skills guide, YOLO v1, TinyTorch, the semantic segmentation cookbook, homography, meanshift and optical flow use Python equivalents. Where the original already supplied the matching Python example, duplicate implementations were removed. The native performance numbers in TinyTorch describe the original kernels. Earlier comparison sheets predate this change.

[Yan Lin’s article](fastapi-ml.html) includes the original SQLite material. Its score covers the endpoint section. The [local exercise](research-api.html#requests) uses a loopback server and needs no model download.
