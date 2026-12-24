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

The plate ends at column 314. Your crop ends at 300. The next ten minutes of tuning edge thresholds can recover exactly zero of those fourteen missing columns. Go back to the full photograph, expand the crop where possible and record its origin.

<a name="filtering-and-coordinates"></a>

## Subtract in a signed type to preserve the direction of an edge

Try a row that goes from bright paint at 240 to dark ink at 20. The signed change is −220. An unsigned eight-bit subtraction can wrap to 36. Convert to a signed or floating type first, check the intensity range and confirm whether the loader returns RGB or BGR.

Follow [one stroke through a filter](../reading/cv-filtering.md). Reverse an asymmetric kernel to see why convolution and correlation can disagree on the sign. Widen a Gaussian blur until the stroke fades. A separable Gaussian works in two passes, along rows then columns. Before shrinking, blur enough to suppress detail the new grid cannot represent.

Save the Sobel response, which measures brightness changes, beside the linked edges from Canny. The strongest edge may be a bolt. We need a way for a long, faint border to win.

<a name="hough-and-plate-rectification"></a>

## Hough votes locate borders. Four corners rectify the plate

Watch [the voting animation](../reading/cv-geometry.md). Scattered border pixels agree on a line. Finer angle and distance bins give finer choices but can split the votes. Lower the threshold and inspect what joins the border. Standard Hough returns line parameters. A probabilistic variant can give segments, with length and gap settings that decide whether a broken border survives.

![Four corners on the slanted plate correspond to four corners on the rectangle.](../reading/assets/worked/cv-geometry-0.svg)

Intersect neighbouring sides and mark the corners clockwise starting at top left. Match them to the same order on a rectangle. A homography maps one plane to another. Swap the bottom two assignments deliberately and look at the warp. A list of four points can have the right shape and the wrong meaning.

Keep crop offset, padding and output dimensions. A corner at crop column 20 with six pixels of left padding and source origin 180 belongs at 180 + 20 − 6 = 194. Round-trip a point through the transform. When a border is missing, return a clear failure or the agreed fallback and keep that case in evaluation.

<a name="stitching-exactly-two-images"></a>

## Test the warp on points outside the fit before blending

Find corners in A and B, describe the surrounding patches and compare descriptors with a suitable distance, such as Hamming for binary strings. Reject ambiguous matches. Fit B into A with [RANSAC](../reading/cv-matching-motion.md). Plot the agreeing matches. If they all sit on one roof, what constrains the opposite edge?

Transform B’s corners and combine them with A’s. The smallest horizontal coordinate tells us how far to shift **both** images.

```python
a = [0, 640]
b_in_a = [-30, 610]
left = min(a + b_in_a)
print(-left, max(a + b_in_a) - left)
```

With these boundary coordinates the shift is 30 pixels and the canvas is 670 wide. Repeat for height. Before blending, measure errors at independent landmarks on roads and roofs. Parallax can let one plane align beautifully while the other doubles. Check repeated windows, occlusion, lens distortion, rolling shutter, movement and exposure too.

Try a pair with no overlap. A useful system can refuse. Geographic accuracy needs an identified coordinate reference system and independent checks. Discuss any extension beyond two images with your mentor.

<!-- trainee-navigation -->
[← Previous — Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.md) · [Next → — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md)
<!-- /trainee-navigation -->
