# Classical vision editorial review

These three chapters follow the [CV syllabus](../syllabi/cv.md) in order. These are author assessments of the rendered HTML. There was no human comprehension trial. The scores describe evidence from didactic examples and do not establish production performance.

| Reading | Intuition /20 | Visual /20 | Flow /15 | Math /15 | Skim /10 | Example /10 | Code /5 | Judgment /5 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Signals, filters, edges and Fourier analysis](../reading/cv-filtering.html) | 18 | 17 | 13 | 13 | 8 | 9 | 5 | 5 | 88 |
| [Hough voting, cameras, stereo and projective geometry](../reading/cv-geometry.html) | 18 | 18 | 13 | 14 | 9 | 9 | 4 | 5 | 90 |
| [Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.html) | 18 | 17 | 13 | 14 | 9 | 9 | 5 | 5 | 90 |

## 1. Predict what survives a filter

The original repeated a single impulse calculation and explained two-dimensional filtering in prose. Starting from array indexing and averages, the rewrite contrasts a short stroke with an isolated speck. Four figures show the filtered patch, shared windows, a two-peak derivative and sampling phase. The reduced page recovers why blur spreads a peak, how thresholding can save one mark and why skipping samples can invent structure. The optional FFT section still relies on reading code to reconstruct the phase test.

The first review found that the edge calculation disappeared during a skim. A step, mean and slope now share the same columns. In a fresh case, a stroke only two pixels tall gives 450/9 = 50 at either center. Changing the test from ≥ to > loses both. The threshold example supplies the needed comparison. NumPy reproduced three 3s, OpenCV gave center pairs (225,225), (75,25), (45,9), and the circular shift retained magnitude 320 with a quarter-cycle phase shift. Reset restored width three after testing width seven.

## 2. Diagnose a failed warp

This assumes gradients, matrix multiplication and pixel coordinates. The original repeated transform definitions without showing a bad ordering. The rewrite moves from Hough votes to a convex counterexample to coordinate extrema. The reduced view recovers the common vote, four correspondences, scale division, separate road and roof errors, and the disparity-depth relationship. An early caption blurred the distinction between sorting by x and sorting by x − y. It now identifies the exact collision. A fourth figure opens the epipolar constraint into one left ray and two possible depths.

OpenCV and homogeneous division reproduced all four target corners within NumPy tolerance. The interactive check at 30 px gives 3.33 m, then 3.23 m with one extra pixel. Transfer to a camera with double baseline at fixed depth predicts double disparity from the cancellation of X. The derivation assumes rectified pinhole cameras. The example verifies points and leaves real image resampling to the lab.

## 3. Separate consensus from correctness

After registration and projection, the reader uses local slopes and least squares to test a motion estimate. The original ten-match story supplied no reproducible input. The rewrite follows ten explicit shifts to their mean, winning subset and refit. The reduced view recovers two competing modes, edge ambiguity, a proposal and refit, inverse interpolation and the rank loss in flow. The initial review missed the connection between the final solver and the edge figure. A fourth illustration now shows exactly which constraint disappears. Association still relies on a verbal occlusion scenario.

The enumerated model search returned mean 44.3, seven inliers and refit 20. Moving the proposed shift to 105 gave zero support without dividing by zero. Rank dropped from two to one when the vertical equation was removed. In a new case with only horizontal edges the same derivation leaves horizontal displacement unknown. The four-pair probability distinguishes replacement from distinct samples.

## Acceptance evidence and limits

* Tests 1, 6 and 8 were checked by calculation and execution of the six Python blocks in NumPy and OpenCV. These use illustrative arrays. No restricted lab imagery was available.
* Tests 2–5, 7 and 9 were assessed by the author as described above. The visual pass used rendered figures, captions and headings with body prose removed. The examples give strong evidence for the central mechanism of each article. Neither beginners nor experts were recruited.
* Tests 10 and 11 used Chromium with offline browser contexts at 390 and 1280 CSS pixels. The browser scrolled through figures, loaded all images, showed no document overflow and responded to keyboard End and Reset on all three controls. Rendered figure captures were inspected, including the revisions. No assistive technology or cross-browser trial was performed.
* For test 12 all six original self-check sections and chapter IDs were retained. FFT filtering remains optional. The checked-in syllabus, link and renderer checks are the final integration gate. Independent review and final integrated acceptance remain separate from these scores.

## Companion lessons

The following author assessments use the same rubric. Each optional lesson preserves its assigned lab. The examples use constructed inputs and do not claim benchmark results.

| Lesson | Intuition | Visual | Flow | Math | Skim | Example | Code | Judgment | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Classical CV](../lessons/02-classical-cv.md) | 18 | 16 | 13 | 13 | 8 | 9 | 5 | 5 | 87 |
| [Cloud segmentation](../lessons/05-clouds.md) | 18 | 17 | 14 | 13 | 9 | 9 | 4 | 5 | 89 |
| [Video representations](../lessons/06-video.md) | 19 | 17 | 14 | 13 | 9 | 9 | 4 | 5 | 90 |

* **Classical CV** builds on array indexing and the preceding geometry chapters. The reduced view recovers the coordinate reversal, closing a one-pixel gap and why the stitch needs a translated canvas. NumPy verified the inverse and crop-origin tests. OpenCV reproduced both morphological rows. Changing the second line distance to 24 tests transfer to a new point. The initial mobile table wrapped binary strings. A two-column replacement keeps the entire row together. The negative-canvas case remains a prose calculation.
* **Cloud segmentation** assumes segmentation masks and recall. Equal cloud fractions hide unequal losses. The diagram and timing table recover why skipping 25 tiles saves only 400 ms and can cost five recall points. Assertions exercised losses, break-even and savings. The transfer question restores ten tiles to break even. A narrow screen hid the final timing column, so the revised table places policies in rows. Real service batching is outside this arithmetic model.
* **Video** follows the open-model introduction. Two timelines and an evidence table show why a sky-only conclusion can fail and pooling loses order. Integer timestamps tested two sampling phases plus the excluded upper endpoint. A revised reveal tests a shorter dip missed by both schedules. The argument assumes exact sampling and leaves decoding to the lab.

All three Python snippets ran successfully. Markdown rendered locally with Pandoc in GitHub-flavored mode, using the reading stylesheet and offline Chromium at 390 and 1280 pixels. Figures loaded, answer disclosures opened and document widths fit. Reduced mobile views were inspected after the corrections. GitHub's production rendering and human understanding remain unverified. The course link check passed after restoring mentor guide anchors.
