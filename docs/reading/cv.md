# 2 · Classical computer vision

<!-- trainee-navigation -->
[← Previous — Computer Vision syllabus](../syllabi/cv.md) · [Next → — Signals, filters, edges and Fourier analysis](cv-filtering.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

[Topics, self-checks and assignment prerequisites](chapter-index.md#stage-cv)

**Reading is for you; page completion is optional.** If you can explain the concepts and answer the mentor's questions yourself, that is enough. Use these pages and the course videos to deepen understanding during the exercises with your approved agent. [Learning route and manual-work boundaries](chapter-index.md).

<a name="yard-question"></a>

## Road and roof alignment

![Two views of the same yard show an unchanged road marking and a roof edge moving from x = 44 to x = 50.](assets/yard-cv.svg)

An airborne camera moved between visits. You aligned the images using marks painted on the road. Has the warehouse shifted six pixels, or could a stationary building do this?

<details>
<summary>Check your prediction</summary>

The warehouse can be stationary. A sideways change in viewpoint shifts objects at different depths by different amounts. Aligning the ground removes the ground motion. A tall roof can retain a residual shift. This is parallax.

[Inspect the registration on independent landmarks](cv-geometry.md#reading-an-airborne-alignment)

</details>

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
| Cameras, perspective and stereo | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md) | Use homogeneous coordinates, transforms, epipolar constraints and depth/disparity assumptions. |
| Corners, descriptors and robust matching | [Features, RANSAC, warping and optical flow](cv-matching-motion.md) | Explain Harris/SIFT, ambiguous matches, RANSAC and geometric model failure. |
| Warping and optical flow | [Features, RANSAC, warping and optical flow](cv-matching-motion.md)<br>[Signals, filters, edges and Fourier analysis](cv-filtering.md) | Inspect inverse warp, interpolation, aliasing, brightness constancy and temporal confidence. |

### Registration error

You measure six pixels of residual shift on every ground mark as well as every roof. What would you inspect first?

<details>
<summary>Check the changed case</summary>

A shared offset points to a common alignment or coordinate issue. Check crop origins, scale and the direction of the warp on independently marked ground points before adding a more flexible model.

</details>

## Practical work

Follow the [current syllabus assignment sequence](../syllabi/cv.md#practical-work).

Read selectively before and during implementation; discuss hypotheses with your agent, verify one counterexample and explain the evidence yourself. The manual Python capstone and first SAM2 service retain their existing manual rules.

## Videos and course selection

Use the matching UD810 / CS4495 units (1, 2, 3, 4, 6, 7A, 9A and 9B) when you choose video. Other units remain optional. Use [the original course](https://www.udacity.com/enrollment/ud810) and [the original unit/video index](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml). The old standalone PS exercises are historical alternatives; the required LPR/stitching work is linked above.

## Mentor conversations

Session 1: filters/Hough and a new toy derivation. Session 2: geometry, matching, warping and a difficult image pair; include flow/stereo reasoning even when the main implementation uses homography.

The mentor keeps the existing theory questions and probes your reasoning with a new example. Reading-page completion is not assessed. If you can answer and explain the assigned concepts yourself, your learning route is sufficient. Gaps lead to targeted study and another discussion, not an obligation to reread every source.

## Original learner material

Complete historical handouts are preserved locally with their reading links redirected. Historical project requirements are not added to the current workload.

- [Original 2025 program outline](legacy-outline.md)

<!-- trainee-navigation -->
[← Previous — Computer Vision syllabus](../syllabi/cv.md) · [Next → — Signals, filters, edges and Fourier analysis](cv-filtering.md)
<!-- /trainee-navigation -->
