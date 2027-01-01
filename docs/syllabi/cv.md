# 2 · Classical computer vision

<!-- trainee-navigation -->
[← Previous — Add SAM2-assisted annotation and deploy your first service](../../labs/research/01b-sam2-service.md) · [Next → — Computer Vision course videos and reading](../reading/cv.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md) · [Study plan and self-checks](../reading/chapter-index.md#stage-cv) · [Open the offline syllabus](../reading/chapter-index.html#stage-cv)

Learn what you can do with an image before you train a model. You'll straighten a tilted
license plate and stitch two aerial photos together, then explain what makes those steps fail.

Start with [how an image is represented](../../readings/image-basics.html). Then use [one photograph and four different outputs](../../readings/vision-tasks.html) to distinguish the tasks. For each one, say what goes in and what a correct answer must contain.

## Topics and local reading

Use the [study plan](../reading/chapter-index.md#stage-cv) to choose between reading and watching, see which materials go together and check your understanding. Use the other references below for extra practice.

Recommended first (optional) · 3Blue1Brown · [Fourier transforms](../../readings/intuition/fourier-transforms.html) and [Fourier series](../../readings/intuition/fourier-series.html). Follow one frequency as it winds around a circle. Then start MIT’s chapter and look for the same idea along two image axes.

Start with the [illustrated readings for this stage](../../readings/README.md#computer-vision).

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Images, convolution, correlation and filters | [Signals, filters, edges and Fourier analysis](../reading/cv-filtering.md) · [Filtering](../../readings/1-image-filters.md) · [Thresholding](../../readings/thresholding.md) · [Morphological filtering](../../readings/morphological-filtering.html) | Explain sampling, padding, Gaussian/separable filters, normalized correlation and edge detection. |
| Hough and Fourier | [Hough voting, cameras, stereo and projective geometry](../reading/cv-geometry.md); [Signals, filters, edges and Fourier analysis](../reading/cv-filtering.md) · [Finding lane lines](../../readings/finding-lane-lines-on-the-road.md) · [MIT · Fourier analysis](../../readings/mit-fourier.md) · [Interactive Fourier guide](../../readings/interactive-fourier.html) · [Hough lines, intuitively](../../readings/hough-lines.md) | Draw line voting and explain accumulator bins. FFT filtering is optional. |
| Cameras, perspective and stereo | [Hough voting, cameras, stereo and projective geometry](../reading/cv-geometry.md) · [Part 1 · Cameras and two-view geometry](../../readings/part1-basics-and-two-view-geometry.md) | Use homogeneous coordinates, transforms, epipolar constraints and depth/disparity assumptions. |
| Corners, descriptors and robust matching | [Features, RANSAC, warping and optical flow](../reading/cv-matching-motion.md) · [Part 2 · Reconstruction, estimation and RANSAC](../../readings/part2-reconstruction-and-estimation.md) | Explain Harris/SIFT, ambiguous matches, RANSAC and geometric model failure. |
| Warping and optical flow | [Features, RANSAC, warping and optical flow](../reading/cv-matching-motion.md); [Signals, filters, edges and Fourier analysis](../reading/cv-filtering.md) · [MIT · Optical flow estimation](../../readings/mit-flow.md) | Inspect inverse warp, interpolation, aliasing, brightness constancy and temporal confidence. |

## Practical work

1. [Straighten a plate](../../labs/research/02-classical-cv.md#task-1-rectify-a-plate-before-recognition). Keep the original IDs, including detector misses. Save both crops when available, the settings, elapsed time and why you fell back to the original. In [Machine Learning](ml.md) you’ll compare the same cases, including failures.
2. [Stitch two images](../../labs/research/02-classical-cv.md#task-2-stitch-two-images-from-one-flight). Hold back points on the road and a rooftop when fitting the warp. If only the road lines up, how could depth explain the error? Both teams should [check dense matches](../reading/cv-geometry.md#checking-dense-matches) on independent points. Try repeated windows, parallax and an occluded point. Show an example where you would refuse the stitch.

Companion lesson: [Classical CV lesson](../lessons/02-classical-cv.md).

## Viewing and study

Recommended first-pass study: 12–18 h; viewing/reflection: 8–12 h. These ranges are estimates, not hard caps or measured course runtimes. Record actual effort and deepen unfamiliar subjects.
See [course videos](../reading/cv.md#videos-and-course-selection).

For the video route, use UD810 / CS4495 units 1, 2, 3, 4, 6, 7A, 9A and 9B.

## Mentor conversations

Session 1: filters/Hough and a new toy derivation. Session 2: geometry, matching, warping and a difficult image pair; include flow/stereo reasoning even when the main implementation uses homography.

The mentor continues using the existing theory questions. Understanding is assessed, not reading completion.

<!-- trainee-navigation -->
[← Previous — Add SAM2-assisted annotation and deploy your first service](../../labs/research/01b-sam2-service.md) · [Next → — Computer Vision course videos and reading](../reading/cv.md)
<!-- /trainee-navigation -->
