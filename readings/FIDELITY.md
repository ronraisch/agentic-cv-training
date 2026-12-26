# Offline edition checks

[Browser index](README.html) · [All sources and scores](REVIEWS.md)

## The Illustrated Transformer

[Jay Alammar’s original](https://jalammar.github.io/illustrated-transformer/) · [Offline HTML](illustrated-transformer.html) · [Original attention prerequisite](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/) · [Offline prerequisite](attention.html)

The previous Markdown edition rendered 37 images but converted the YouTube player to a link. In a case-insensitive comparison of English words and numbers, 4,270 of 4,275 original tokens aligned. This was a formatting conversion, not a verified visual replica. Use the HTML edition.

![Original at left and offline article at right, showing the encoder and decoder](transformer-comparison.png)

The left panel shows the source HTML loaded with cached styles and images in Chromium, the right panel the locally saved article. At 1050 × 860 the first comparison produced identical screenshots. The final navigation shifted text rendering slightly. The panels above show the final comparison. That result applies to the pictured viewport. Across the article the normalized text, heading and figure sequence, image dimensions and image bytes matched, including both animated decoding GIFs and the equations in figures. Browser tests excluded advertising, site navigation, analytics and live YouTube playback. The local page adds navigation, credit and a video title.

## Other source formats

The [source catalog](source-catalog.md) links each imported reading to its original. In Jay Alammar’s static articles we used the original article HTML and local styles. The attention prerequisite has 11 local video loops. The basics and feedforward lessons use local scripts and fonts. The second article has an unfinished section in the original. The explainability reading uses Jay’s own introduction and chart, with the [Arpeggio resource](https://ex.pegg.io/) linked separately.

The 132 earlier imports were checked against recorded source hashes, using the saved maximum-likelihood snapshot where the live page had changed. The non-Alammar audit checked media references, output formats and embeds. We restored 23 SVG figures in three UvA notebooks, Stanford’s zoomable illustration and two Stanford demos. The D2L introductory reading now includes the entire chapter. The four demos open separately from the articles. In the CTC lesson only the opening interaction is local. The other CTC illustrations remain static. Notebook widget state, third-party embeds, dynamic charts, site styling and some table formatting may differ. A hash match verifies the input or output file, not visual equality. Full page-by-page visual equivalence remains unverified.

To refresh the browser versions of Markdown articles, run `python tools/build_browser_readings.py` with Pandoc installed, then `python tools/render_reading_navigation.py`. Original HTML editions are preserved. The reading order lives in [README.md](README.md).
