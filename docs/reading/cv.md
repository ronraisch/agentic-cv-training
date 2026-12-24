# 2 · Classical computer vision

<!-- trainee-navigation -->
[← Previous — Computer Vision syllabus](../syllabi/cv.md) · [Next → — Signals, filters, edges and Fourier analysis](cv-filtering.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Which four lines belong to the plate?

![A slanted number plate has a faint outline, strong vertical strokes and two mounting bolts.](assets/openings/cv.svg)

<details>
<summary>Check your prediction</summary>

The tall strokes of the ones make convincing edges. The four outer sides, taken together, form the shape we can rectify. A good edge detector can still leave us with a geometry problem.

</details>

Cover one side of the plate with a finger. You can still guess where the border goes because the visible pieces line up. The computer has to earn that guess. First we’ll turn changes in brightness into votes for a line. Then we’ll use four intersections to straighten the plate. Try the same geometry on two aerial views and watch what happens to a tall roof.

Use the chapters offline. The video links below are optional companions for study. Check the syllabus for your assigned work.

<details>
<summary>On this page</summary>

- [Learning route and expected understanding](#learning-route-and-expected-understanding)

- [Practical work](#practical-work)

- [Videos and course selection](#videos-and-course-selection)

- [Mentor conversations](#mentor-conversations)

- [Original learner material](#original-learner-material)

</details>

## Learning route and expected understanding

Recommended first-pass study: 12–18 active hours; viewing/reflection: 8–12 active hours. These are planning ranges, not deadlines or measured full-course runtimes. Skip known explanations; deepen gaps. Record actual time.

| Topic | Local reading | What to understand and apply |
| --- | --- | --- |
| Images, convolution, correlation and filters | [Signals, filters, edges and Fourier analysis](cv-filtering.md) | Explain sampling, padding, Gaussian/separable filters, normalized correlation and edge detection. |
| Hough and Fourier | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md)<br>[Signals, filters, edges and Fourier analysis](cv-filtering.md) | Draw line voting and explain accumulator bins. FFT filtering is optional. |
| Cameras, perspective and stereo | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md) | Fit a homography and explain parallax. Check epipolar distance and compute depth from disparity. |
| Corners, descriptors and robust matching | [Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md) | Explain Harris/SIFT, ambiguous matches, RANSAC and geometric model failure. |
| Warping, pyramids, flow and tracking | [Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md)<br>[Signals, filters, edges and Fourier analysis](cv-filtering.md) | Test registration and dense matching on aerial views and ordinary-camera video. Measure independent landmark errors alongside forward-backward consistency. Diagnose repeated patterns, occlusions and motion. Explain interpolation, pyramids and optical flow. |

## Practical work

Follow the [current syllabus assignment sequence](../syllabi/cv.md#practical-work).

Read selectively before and during implementation; discuss hypotheses with your agent, verify one counterexample and explain the evidence yourself. The manual Python capstone and first SAM2 service retain their existing manual rules.

## Videos and course selection

For optional video examples, use the matching parts of Udacity UD810 / CS4495 units 1, 2, 3, 4, 6, 7A, 9A and 9B. Focus on line voting in Hough. The FFT experiment is optional. Use [the original course](https://www.udacity.com/enrollment/ud810) and [the original unit/video index](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml). The old standalone PS exercises are historical alternatives; the required LPR/stitching work is linked above.

## Mentor conversations

Session 1: filters/Hough and a new toy derivation. Session 2: geometry, matching, warping and a difficult image pair; include flow/stereo reasoning even when the main implementation uses homography.

The mentor keeps the existing theory questions and probes your reasoning with a new example. Reading-page completion is not assessed. If you can answer and explain the assigned concepts yourself, your learning route is sufficient. Gaps lead to targeted study and another discussion, not an obligation to reread every source.

## Original learner material

Historical handouts are available locally. Their reading links point to the current chapters. Historical project requirements are not added to the current workload.

- [Original 2025 program outline](legacy-outline.md)

<!-- trainee-navigation -->
[← Previous — Computer Vision syllabus](../syllabi/cv.md) · [Next → — Signals, filters, edges and Fourier analysis](cv-filtering.md)
<!-- /trainee-navigation -->
