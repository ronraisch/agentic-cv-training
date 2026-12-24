# Classical CV for plates and airborne imagery

<!-- trainee-navigation -->
[← Previous — Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.md) · [Next → — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md)
<!-- /trainee-navigation -->

## Which corner can a warp recover?

![A tilted plate extends past the right edge of a dotted crop rectangle. Two corners are missing from the crop.](../reading/assets/openings/lesson-02.svg)

<details>
<summary>Check your prediction</summary>

The original frame still has all four corners. Return to that frame or enlarge the region before estimating the warp. Straightening the clipped crop can only stretch what it received.

</details>

[CV syllabus](../syllabi/cv.md) · [Plate rectification and stitching](../../labs/research/02-classical-cv.md)

You have a photograph of a car and a box around its plate. Before straightening anything, look at all four corners. If one falls outside the crop, go back to the original image while you still have it.

## Filtering and coordinates

Write down the channel order and range. Swapping RGB and BGR changes colours. Subtracting unsigned bytes can wrap around. Convert to a suitable type before measuring differences.

Follow [one stroke through a filter](../reading/cv-filtering.md). Reverse an asymmetric kernel to compare convolution with correlation. Increase the Gaussian width and watch the stroke fade. A separable blur runs along rows and then columns. Blur before shrinking to reduce aliasing.

Sobel estimates intensity changes. Canny links selected edges. A bolt can produce a stronger response than a plate border. On a binary mask, erosion removes foreground near the boundary and dilation expands it. Opening erodes then dilates to remove small features. Closing reverses the steps to bridge gaps. Check for merged letters. Resize class IDs with nearest-neighbour sampling.

## Hough and plate rectification

Use [the voting animation](../reading/cv-geometry.md) to see how points agree on a line. Standard Hough returns line parameters. A probabilistic variant can return segments. Adjust angle and distance bins to control resolution, the vote threshold to control support, and segment length and gap settings to handle broken borders.

Overlay the candidates. Choose four sides that form a plausible plate. Intersect them, order the corners consistently and inspect area, convexity and orientation. Four point pairs in general position determine a homography, but nearly collinear points make it unstable. A projective transform can straighten converging edges that an affine transform leaves converging.

Record the crop offset, padding, width and height. Map a point from the original to the result and back. Decide what the caller sees when an edge is missing. You’ll measure recognition gains in Part 3. Here you’re checking geometry.

## Stitching exactly two images

Choose distinctive corners, describe their neighbourhoods and compare descriptors using an appropriate distance. Reject ambiguous pairs. Fit a homography with [RANSAC](../reading/cv-matching-motion.md) and plot the agreeing matches. A cluster on one building leaves the far side poorly constrained.

If you map image B into A, transform B’s corners into A’s coordinates. Include both sets of corners when computing the canvas. A minimum x of −30 means both images need a 30-pixel shift to the right. Warp first and inspect independent landmark errors before blending.

Try a pair with no overlap. Reject unsupported alignments. For aerial views, check whether parallax separates rooftops from roads. Lens distortion, rolling shutter, movement and exposure changes can also spoil a seam. Claim geographic accuracy only after checking the coordinate reference system and measuring independent landmarks. Ask your mentor before extending this exercise beyond two images.

<!-- trainee-navigation -->
[← Previous — Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.md) · [Next → — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md)
<!-- /trainee-navigation -->
