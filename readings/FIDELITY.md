# Offline edition checks

[Browser index](README.html) · [All sources and scores](REVIEWS.md)

## The Illustrated Transformer

[Jay Alammar’s original](https://jalammar.github.io/illustrated-transformer/) · [Offline HTML](illustrated-transformer.html) · [Original attention prerequisite](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/) · [Offline prerequisite](attention.html)

The previous Markdown edition rendered 37 images but converted the YouTube player to a link. In a case-insensitive comparison of English words and numbers, 4,270 of 4,275 original tokens aligned. This was a formatting conversion, not a verified visual replica. Use the HTML edition.

![Original at left and offline article at right, showing the encoder and decoder](transformer-comparison.png)

The left panel shows the source HTML loaded with cached styles and images in Chromium, the right panel the locally saved article. At 1050 × 860 the first comparison produced identical screenshots. The final navigation shifted text rendering slightly. The panels above show the final comparison. That result applies to the pictured viewport. Across the article the normalized text, heading and figure sequence, image dimensions and image bytes matched, including both animated decoding GIFs and the equations in figures. Browser tests excluded advertising, site navigation, analytics and live YouTube playback. The local page adds navigation, credit and a video title.

## All readings

The [source catalog and comparison sheets](source-catalog.md) cover 155 items. This includes 129 retained imports, 23 supporting pages linked from the lessons, two coding references and the course’s Writing good code mirror. The original architecture exercise has no external article to compare. Prerequisites are available for reference and have no new teaching score.

The sheets compare the rendered article body with the offline page in Chromium. Open a sheet to see the source on the left and the current copy on the right. Three-column sheets also show the earlier version in the middle. Some compare full pages and others sample positions from the beginning through the end. The evidence is compressed for the repository. It cannot establish pixel equality at every scroll position.

For sources served as HTML, the comparison used cached article markup. Most comparisons share local typography, rendering adjustments and image assets. Some reference and offline pages therefore use the same conversion code. The comparisons check content flow and can miss errors common to both sides. The notebook and textbook checks use the pinned author's files. OpenCV's live site blocked the browser, and D2L's live chapters differ from the revisions in the course. Generated D2L notebook outputs are outside the source Markdown. The TinyTorch reference shows unexpanded listing directives where the local edition includes the code.

### What changed

- The NumPy SVD reading now includes the six example plots. PyTorch distillation includes the original training logs. Long logs scroll within the page.
- Notebook repairs include missing tables, progress output, captions and escaped HTML. The D2L editions restore captions, lists, framework labels and cross-references.
- The Distill receptive field diagrams and CTC editor work within the readings. Stanford's demos open locally. The CS50 Git exercise, course quizzes and framework tabs retain their interactive controls where provided.
- The attention article precedes the Transformer. The feedforward lesson follows its introduction. Stanford neural networks part 2, PyTorch's Blitz and examples, the earlier YOLOv5 article, convolution basics, pooling, bounding boxes and segmentation are among the added background pages.
- Five large CS50 animations use local compressed chunks. Chromium reassembled the original GIFs byte for byte with networking disabled. Keep the media directory with the pages and allow local JavaScript.

### Limits

The [coding dictionary](ai-coding-dictionary.md) is a local course glossary. Permission to redistribute the entire original text and screenshots is unverified, so its row records the comparison without a sheet. The skills reading uses Matt Pocock’s upstream skill files with required and optional sections. It does not reproduce the AI Hero website design.

YouTube, Arpeggio, hosted inference demos, optional further reading and some textbook cross-references require internet access. Code samples can need datasets, installed packages or compute. A rendered comparison does not test the results of running each author's code. The catalog lists remaining external background by reading.

Browser navigation follows [README.md](README.md). Use `python tools/render_reading_navigation.py` after changing the sequence. The Markdown converter preserves custom HTML editions. The [browser index](README.html) opens those editions directly.
