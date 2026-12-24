# Classical CV for plates and airborne imagery

<!-- trainee-navigation -->
[← Previous — Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.md) · [Next → — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md)
<!-- /trainee-navigation -->

[CV syllabus](../syllabi/cv.md) · [Plate rectification and stitching](../../labs/research/02-classical-cv.md)

Use this optional companion to rehearse the two geometry checks. If you can already demonstrate them, go straight to the exercise.

## The corner lands in the right crop but the wrong place on the frame

You’ve found a plate corner at (20, 20). Draw it on the full image and the dot appears on the windshield. Before tuning your line detector, find out which image owns that coordinate.

Suppose the detector returns a region of interest (ROI) spanning x from 100 up to but excluding 160 and y from 50 up to but excluding 80. That’s 60 pixels wide and 30 high. Double both dimensions and add ten pixels of padding above and below. Measure positions from the top-left **boundary** of each image, with x right and y down.

![Green crop inside a larger frame and the same crop after resizing with vertical padding](../reading/assets/cv-crop-offset.svg)

The orange corner has four addresses. The crop moves the origin, the resize changes the units and the padding moves the top edge again.

| Space | Corner | Calculation |
|---|---|---|
| Original image | (110, 55) | Starting point |
| Unscaled crop | (10, 5) | Subtract (100, 50) |
| Resized crop | (20, 10) | Double both components |
| Padded input | (20, 20) | Add (0, 10) |

To put the corner back, undo the operations in reverse order. Here the crop origin is expressed in original pixels and the padding in resized pixels. Subtracting padding after division would move the corner five original pixels too far up.

![Undo ten pixels of top padding, divide by two, then add the crop origin. Moving right by eight input pixels moves the frame point by four.](../reading/assets/undo-padding.svg)

```python
import numpy as np

origin = np.array([100., 50.])
padding = np.array([0., 10.])
scale = 2.

def to_frame(point):
    return (np.asarray(point) - padding) / scale + origin

p = to_frame([20, 20])
assert np.allclose(p, [110, 55])
assert np.allclose((p - origin) * scale + padding, [20, 20])
assert np.allclose(to_frame([0, 10]), origin)
```

Is every point inside the padded input a point in the original crop? Try (20, 4). The formula gives (110, 47), above the original crop. Reject it before using the result. The unpadded content runs from y = 10 up to 70 in the resized input.

Check your resize library’s convention. With a half-pixel resize rule, add 0.5 to convert center indices to boundary coordinates before scaling and subtract 0.5 to return to center indices. For example, center index 0 becomes (0 + 0.5) × 2 − 0.5 = 0.5 before padding. A rule that aligns the first and last pixel centers uses a different scale. A round trip alone can hide a shared mistake. Overlay an independently marked corner on the original too.

<a name="filtering-and-coordinates"></a>

## When a bolt wins the edge detector

Look at a plate crop in color before converting it to grayscale. Red and blue exchange places if RGB data enters a BGR conversion. Cast unsigned 8-bit values to a signed or floating type before taking differences. A drop from 10 to 0 should give −10. Unsigned array subtraction can wrap to 246.

A [small filter experiment](../reading/cv-filtering.md) shows why a symmetric Gaussian gives the same result under convolution and correlation. Its two separable passes suppress fine detail as the scale grows. Before downsampling, a little smoothing reduces aliasing. Before edge extraction, too much can erase the frame itself. Preserve mask class IDs with nearest-neighbor resizing.

Sobel measures brightness changes. Canny can connect those responses into edges, including the edge around a bolt. Binary morphology can help bridge a broken border. Try a horizontal three-pixel neighborhood on the row below. Each 1 is an edge pixel and positions outside the row are zero.

| Operation | Pixel row |
|---|---|
| Input with one gap | `00111011100` |
| Dilate | `01111111110` |
| Erode the result | `00111111100` |

Dilation keeps a pixel when any neighbor in the window is on. Both runs expand. Erosion requires all three. The outer boundaries return and the gap stays filled.

That order is **closing**. Reverse it for opening, which can remove an isolated bolt response. Closing can also join adjacent characters. Inspect both the frame and the text.

<a name="hough-and-plate-rectification"></a>

## Intersect lines before choosing the warp

Each edge point votes for lines satisfying ρ = x cos θ + y sin θ. At θ = 0° and ρ = 20 the line is x = 20. At θ = 90° and ρ = 20 it is y = 20. Their intersection gives the corner you just mapped. What about a tilted side? Keep x = 20 and use a second line at 45° with ρ = 15√2. Since sine and cosine are both 1/√2, the second line says x + y = 30. The corner is (20, 10), exactly on the top content boundary. Nearly parallel lines make this calculation unstable. With y = 20 and y = 0.01x + 19 you meet at x = 100. Move the second line up one pixel and they meet at x = 200.

Standard Hough returns line parameters. Probabilistic Hough can return finite segments. Coarser bins pool votes, a higher support threshold removes weaker peaks, a minimum length rejects short segments and a larger gap allows interruptions. Show the candidate overlay. Four strong lines may surround the lettering instead of the plate.

Check winding, convexity, area and near-collinearity before fitting a [homography](../reading/cv-geometry.md). A 3 × 3 matrix acts on (x, y, 1), followed by division by the last coordinate. That division handles convergence an affine map cannot represent. Four general-position pairs suffice algebraically. They still need reliable placement.

If the ROI cuts off a corner, retry with a documented margin on the original. If the border remains uncertain, use the agreed fallback and record why. Show the crop and geometry in part 2. Measure any recognition improvement in part 3.

<a name="stitching-exactly-two-images"></a>

## A negative coordinate adds space to a two-image stitch

Suppose both photos are 100 pixels wide. The transform from B into A sends B’s left edge to −30 and its right edge to 70, with no vertical change. The combined range is [−30, 100). Translate **both** views by +30 on a canvas 130 pixels wide. B now occupies [0, 100) and A occupies [30, 130). Blend only the 70-pixel overlap. Try a shift of −100. The two images touch along one boundary but share zero columns. A shift of −130 would leave a 30-pixel gap. Reject the no-overlap case before attempting a blend.

For real pairs, transform all corners and round outer bounds outward. Find features that constrain both axes and describe the nearby texture. Choose the distance for that descriptor, reject ambiguous matches and inspect where [RANSAC inliers](../reading/cv-matching-motion.md) fall. Repeated windows can support the wrong translation. Detailed Harris, SIFT and optical-flow derivations are optional follow-up here.

**Self-check.** Intersect the lines with (θ, ρ) equal to (0°, 20) and (90°, 24). Map the corner forward and back. Why might an accurately aligned road still have a double roof?

<details>
<summary>Check the numbers and the model</summary>

The padded point (20, 24) maps to (110, 57). Subtracting the origin, doubling and adding padding returns (20, 24). A translated airborne camera sees parallax between roofs and roads. Compare reprojection errors on independent points from each. A smooth seam can hide a large error.

</details>

Check lens distortion, rolling shutter, moving objects and exposure differences before changing models. Reject a global warp when independent residuals exceed the agreed tolerance. Geospatial accuracy requires a reference system and independent measurements. A two-image planar approximation does not establish an orthomosaic. Stitch exactly two images. Extending the exercise requires explicit mentor approval.

<!-- trainee-navigation -->
[← Previous — Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.md) · [Next → — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md)
<!-- /trainee-navigation -->
