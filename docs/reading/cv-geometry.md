# Hough voting, cameras, stereo and projective geometry

<!-- trainee-navigation -->
[← Previous — Signals, filters, edges and Fourier analysis](cv-filtering.md) · [Next → — Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The road is perfect. Why are there two roofs?

![Two aerial views agree on a road but their roof outlines differ by 36 pixels after alignment.](assets/openings/cv-geometry.svg)

Two images were taken from different positions. The stripes line up exactly. Which surface would you trust to measure a change?

<details>
<summary>Check your prediction</summary>

The camera moved sideways. The roof is closer to it than the road, so the roof shifts farther. A single warp fitted to the asphalt can leave a convincing ghost building.

</details>

Companion lab: [Plate rectification](../../labs/research/02-classical-cv.md#task-1-rectify-a-plate-before-recognition).

<details>
<summary>Jump to a concept</summary>

- [Collinear pixels vote for the same Hough peak](#voting-for-a-geometric-explanation)

- [A homography straightens a plane using four corner pairs](#homogeneous-coordinates-and-transformations)

- [Pinhole projection divides by depth](#camera-projection)

- [Parallax moves the roof farther than the road](#start-with-a-case)

- [A wrong dense match can pass the round-trip test](#checking-dense-matches)

- [Epipolar geometry narrows the search to a line](#stereo-and-epipolar-geometry)

- [Residual arrows reveal where registration failed](#reading-an-airborne-alignment)

</details>

<a name="voting-for-a-geometric-explanation"></a>

## Collinear pixels vote for the same Hough peak

Look back at the double roof. To decide whether it moved, we first need to know where the road moved. Take the simpler case of a straight painted stripe with gaps in it. How do we find a line when the edge detector only gives us disconnected pixels?

Pick a direction perpendicular to a candidate line. Project each edge pixel onto it. Pixels sharing a line give the same signed distance ρ. Writing the unit normal as (cos θ, sin θ) gives the Hough equation.

$\rho=x\cos\theta+y\sin\theta$

At 45°, (1, 4) and (2, 3) both vote for 5/√2. In the animation each pixel votes at many angles. Find the angle where all four agree.

![Each coloured point traces a curve of possible lines. All four curves meet at 45°, where the points agree on one line.](assets/votes.gif)

Each coloured point traces a curve of possible lines. All four curves meet at 45°, where the points agree on one line.

Count votes in angle and distance bins. Too fine and noise scatters the votes. Too coarse and adjacent borders merge. Use a peak to propose a line, then draw it on the image and check its support. A licence plate gives us an excellent test because we know what four convincing sides should enclose.

<a name="homogeneous-coordinates-and-transformations"></a>

## A homography straightens a plane using four corner pairs

We’ll straighten a photographed plate before returning to the roof. Pick the four corners in order around the frame. Now imagine cutting out the quadrilateral, pinning its top left to the top left of a rectangle and stretching the rest until the other three pins land.

![The four corner labels must travel with the plate. Read A, B, C, D around both outlines.](assets/worked/cv-geometry-0.svg)

The four corner labels must travel with the plate. Read A, B, C, D around both outlines.

A rigid move preserves distance. A similarity can also scale. An affine transformation still leaves parallel lines parallel. Our plate’s top and bottom appear to converge. We need the extra freedom of a projective mapping, called a homography.

Write a point as (x, y, 1) and multiply by a three-by-three matrix. The third column now contributes a translation. If the result is (u, v, w), the image point is (u/w, v/w). That division is what lets the apparent scale vary across the plate. Multiplying every matrix entry by the same nonzero constant changes nothing. Nine coefficients therefore have eight independent degrees of freedom. Four point pairs in general position supply eight scalar constraints.

Try a small example where the denominator is 1 + x/100. The farther right you move, the more the vertical edge shrinks.

```python
def project(x, y):
    w = 1 + x / 100
    return x / w, y / w

for p in [(0, 0), (100, 0), (100, 40), (0, 40)]:
    print(p, project(*p))
```

```text
(0, 0) (0.0, 0.0)
(100, 0) (50.0, 0.0)
(100, 40) (50.0, 20.0)
(0, 40) (0.0, 40.0)
```

The right edge is now half as tall. To fill a destination image, use the inverse mapping at each output pixel and interpolate the source. Swap two corner correspondences and the image may fold. Rotate all four by one place and your beautiful result arrives sideways. Check the orientation with a visible mark near the intended top left.

### Self-check

Which set can constrain a general planar homography from exact point pairs?

- A. Four points on a single edge

- B. One point and its destination

- C. Four correspondences in general position

- D. Three points on a single line

<details>
<summary>Show answer and explanation</summary>

**C. Four correspondences in general position**

Four corresponding points in general position provide independent constraints. Collinear points leave motion away from the line underdetermined.

</details>

<a name="camera-projection"></a>

## Pinhole projection divides by depth

Where did that denominator come from? Draw rays from the camera centre through the top and bottom of a pole. Similar triangles give image height fH/Z for focal length f in pixels, pole height H and camera depth Z. Doubling Z halves the projection.

![Equal height poles at depths Z and 2Z project to heights h and h/2.](assets/atlas/6-2.svg)

For an arbitrary world point P, first rotate and translate into camera coordinates with RP + t. Divide horizontal and vertical coordinates by camera depth. Scale by the focal lengths and add the principal point. These last quantities are the camera intrinsics. A crop moves the origin. Resizing changes the pixel scale. Lens distortion can push points farther from this ideal projection near the edges.

<a name="start-with-a-case"></a>

## Parallax moves the roof farther than the road

A camera rotating about its optical centre changes where a ray lands while keeping its origin. A homography can relate the two views even when the scene has several depths. Translate the camera sideways and the origins separate.

A sideways step B shifts the image of a point by fB/Z in the simple parallel setup. The road and roof sit at different Z values. Fit the road perfectly and the remaining shift is the difference between those two fractions. More road points give a better road fit. They cannot lower the building.

![Why do roads align but roofs drift? View A; One planar warp; View B](assets/cv-geometry-toy.svg)

<a name="checking-dense-matches"></a>

## A wrong dense match can pass the round-trip test

Registration means bringing views into a common coordinate system. A sparse matcher gives you a few landmarks. A dense one estimates a correspondence over a grid. Pick a road marking and a roof corner before admiring the whole overlay.

![The return match lands three columns right and four rows down. Its Euclidean error is five pixels.](assets/worked/cv-geometry-1.svg)

The return match lands three columns right and four rows down. Its Euclidean error is five pixels.

Run a forward match from (40, 20) and then a reverse match from its proposed destination. Returning to (43, 24) misses by √(3² + 4²) = 5 pixels. Map that round-trip error across the overlap. Mark occlusions separately. A surface visible in only one view has no correct match in the other.

A repeated window can lead you to the wrong floor and back again with zero round-trip error. Hold out landmarks across the scene and measure their one-way error as an independent check. In video an actual moving car can disagree with an otherwise excellent background alignment.

### Two wrong matches can close a perfect round trip

A dense matcher returns a displacement at each sampled point. Start at p, add the forward displacement to reach q and look up the backward displacement **at q**. A backward vector at p would describe a different point. For subpixel q, interpolate the reverse field only where the neighbours are valid. Mark out-of-bounds samples invalid.

![Two identical windows in the second view are ten pixels apart on the same row. A reverse match from either window returns to the first window in the first image. Only one lands on the independent reference.](assets/worked/registration.svg)

Both matches pass a round trip. The independent mark at column 38 exposes a ten-pixel mistake.

```python
from math import dist
p = (40, 20)
reference = (38, 20)   # marked independently, never used for fitting
backward = {(38, 20): (2, 0), (48, 20): (-8, 0)}
for dx in (-2, 8):
    q = (p[0] + dx, p[1])
    bx, by = backward[q]
    returned = (q[0] + bx, q[1] + by)
    print(q, dist(returned, p), dist(q, reference))
```

```text
(38, 20) 0.0 0.0
(48, 20) 0.0 10.0
```

On an aerial pair, hold back road markings and roof corners across the overlap. Fit the ground warp on other landmarks. A coherent residual on elevated roofs that changes with viewpoint suggests parallax. On ordinary-camera video, hold back background corners and measure moving objects separately. A bus can have correct optical flow and still be a terrible reference for stabilizing the street.

For both tasks reserve independent points before fitting or threshold selection. Compare the original alignment, a homography and the dense result on the same visible points in original pixels. Report median and 95th percentile endpoint error, counts of invalid returns and errors by surface. Keep a separate list of real occlusions. Never give a missing correspondence zero error. Plot residual arrows before blending. A perfect-looking seam can conceal a displaced building.

<a name="stereo-and-epipolar-geometry"></a>

## Epipolar geometry narrows the search to a line

A point in the first image defines a ray. That ray and the second camera centre define a plane. Its intersection with the second image is an epipolar line. Instead of searching the entire second image, search along that line. Write a pixel (u, v) as the column (u, v, 1). Call the two image points x₁ and x₂. The fundamental matrix F encodes the relationship between the cameras. In homogeneous coordinates the test is $x_2^\top F x_1=0$. Multiplying F by the first point gives line coefficients. A candidate in the second view should satisfy the equation within measurement tolerance.

![The same knot lies at column 80 in the left image and 60 in the right. Search along the matching row and subtract the columns.](assets/worked/dl-3d-0.svg)

Rectification arranges the two views so corresponding lines share a row. Subtract their horizontal projections and the point’s unknown sideways position cancels. The remaining disparity d gives $Z=\frac{fB}{d}$. With f = 800 pixels and B = 0.2 m, disparities of eight and four pixels mean 20 and 40 metres respectively. For satellite strips check the sensor model before assuming one straight epipolar line fits the entire image.

### Measure perpendicular distance to the epipolar line

F is the fundamental matrix for a pair of pinhole views. Estimate it from calibration or independent static correspondences in the same pixel coordinates. For a line (a, b, c) = F x₁, divide |au + bv + c| by √(a² + b²) to get the perpendicular distance in pixels from candidate (u, v). Why divide? Doubling all three coefficients leaves the line unchanged. The denominator cancels that arbitrary scale.

For the rectified line y = 20, the coefficients are (0, 1, −20). A point at (38, 23) misses by three pixels. Both windows in our drawing pass the row test. That test alone cannot identify the right window. In a calibrated stereo pair also check the allowed disparity range. For a rotating camera with no translation there is no stereo baseline to recover depth from.

### Self-check

A rooftop repeats every ten pixels. The proposed match has zero epipolar distance and zero forward-backward error. What should you show before trusting it?

<details>
<summary>Check your reasoning</summary>

Show a held-out roof landmark or an independently identified corner and its one-way error. Compare it with the road residuals. A consistent wrong window can pass both tests, while a hidden corner has no valid partner.

</details>

### Self-check

For the same rectified stereo rig, disparity changes from 10 pixels to 5. What happens to estimated depth?

- A. It doubles

- B. It increases by 5 metres

- C. It stays fixed

- D. It halves

<details>
<summary>Show answer and explanation</summary>

**A. It doubles**

Depth is fB/d. Holding focal length and baseline fixed while halving disparity doubles the estimated depth.

</details>

<a name="reading-an-airborne-alignment"></a>

## Residual arrows reveal where registration failed

Draw arrows from projected landmarks to observed ones before blending. A constant offset suggests checking the origin. Errors growing toward the edges suggest checking distortion. Errors grouped by height bring us back to that second roof.

![After a road fit the ground residuals are tiny. The roof points all miss in the same direction.](assets/atlas/6-6.svg)

Map the same corners after a height-aware correction. If the road stays aligned and the roof comes back together, you have evidence for parallax. If one building still disagrees, you have a smaller, more interesting change-detection problem.

**Try it yourself**

A stereo rig has f = 800 pixels and B = 0.2 m. What depth gives eight pixels of disparity?

<details>
<summary>Check my reasoning</summary>

Z = 800 × 0.2 / 8 = 20 m. Four pixels would mean 40 m.

</details>

<!-- trainee-navigation -->
[← Previous — Signals, filters, edges and Fourier analysis](cv-filtering.md) · [Next → — Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md)
<!-- /trainee-navigation -->
