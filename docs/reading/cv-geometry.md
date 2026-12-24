# Hough voting, cameras, stereo and projective geometry

<!-- trainee-navigation -->
[← Previous — Signals, filters, edges and Fourier analysis](cv-filtering.md) · [Next → — Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Can a camera make two parallel borders meet? Extend the sides of a tilted license plate in a photo and they often intersect. Cropping the surrounding box leaves the characters squeezed at one end. We need the mapping that makes the two sides parallel again.

Try this on the [plate rectification lab](../../labs/research/02-classical-cv.md#task-1-rectify-a-plate-before-recognition). First find each border, then intersect neighboring borders to get corners. The order of those four corners will matter as much as their locations.

<details>
<summary>Jump to a concept</summary>

- [Hough voting turns three scattered pixels into one line](#voting-for-a-geometric-explanation)

- [Four pairs in general position determine a homography. Which corners correspond?](#homogeneous-coordinates-and-transformations)

- [Why a nearer point moves farther when the camera translates](#camera-projection)

- [A road warp leaves a double roof](#start-with-a-case)

- [Epipolar geometry narrows the search to a line](#stereo-and-epipolar-geometry)

- [A dense match can pass a round trip and still be wrong](#checking-dense-matches)

- [Read the residuals before blending](#reading-an-airborne-alignment)

</details>

<a name="voting-for-a-geometric-explanation"></a>

## Hough voting turns three scattered pixels into one line

Count pixels right and down from the top left. Start at (1, 2). Infinitely many lines pass through that pixel. Pick a direction perpendicular to a candidate line. This is its normal. Measure the angle θ from the positive x axis toward the positive y axis. Its unit vector is (cos θ, sin θ). Project a point onto it and you get the signed distance ρ from the origin to the line.

$$
\rho=x\cos\theta+y\sin\theta
$$

At 0° the distance equals x. The three pixels below vote for three different vertical lines. At 90° each distance equals y, so all three vote for the same horizontal line. There’s no special case for infinite slope.

![Three sinusoids intersect at a normal angle of ninety degrees and a distance of two.](assets/cv-votes.svg)

At 0°, each curve starts at the x coordinate of its point. Follow those three curves to their intersection. The three votes coincide only at the horizontal border’s normal. The vertical guide marks 90° and the horizontal guide marks zero distance.

Make a table with angle columns in [0°, 180°) and signed distance rows. For each edge pixel, increment the nearest distance bin in each column. This table is the Hough accumulator. A one-degree change at a point 100 pixels along the line changes its projection by about 100π/180 ≈ 1.75 pixels. Even perfect samples can split across narrow distance bins.

Coarse bins can merge both sides of a narrow mark. Keep local peaks, suppress nearby duplicates and refit a line to each group of supporting pixels. A gradient gives you an approximate normal, so you can restrict the angles tested. A fence also votes beautifully. Check that your four lines enclose the plate.

<a name="homogeneous-coordinates-and-transformations"></a>

## Four pairs in general position determine a homography. Which corners correspond?

Use image coordinates increasing right and down. A tempting shortcut for upright rectangles picks the largest x − y as top right and the smallest as bottom left. Try it on A (10, 10), B (70, 5), C (85, 45), D (35, 30). The differences are 0, 65, 40 and 5. A wins bottom left even though the smallest x + y already assigned it top left.

![Corner D sits below and to the right of A, yet both become left corners.](assets/cv-order.svg)

A and D have the two smallest x coordinates. A and B have the two smallest y coordinates. Yet A beats D for the smallest x − y. Mark the corners in cyclic order before fitting the warp.

For four distinct vertices of a convex plate, average their coordinates to get an interior point. Sort by the angle around it using `atan2`. For these points the center is (50, 22.5). Sorting by `atan2(y − 22.5, x − 50)` visits A, B, C, D in order. You still need an anchor such as a known mark or readable text to resolve rotation. Match the winding direction in both images to avoid mirroring.

### Perspective division lets the scale change across a plate

A translation sends (100, 50) to (120, 45) by adding (20, −5) everywhere. Allow rotation and you have rigid motion. A similarity also permits uniform scale. An affine map can shear and stretch the axes separately, but parallel lines remain parallel. For the converging edges above, give each point its own divisor.

Write a point as the column (x, y, 1). Multiplying by a 3 × 3 matrix H gives (u, v, w). The first two rows produce ordinary linear combinations plus offsets. The last produces w = h₃₁x + h₃₂y + h₃₃. Divide to get (u/w, v/w) when w is nonzero. This is a projective map, or homography. Straight lines stay straight. Setting the last row to (0, 0, 1) recovers the affine case.

Try a simpler map by hand before fitting the plate. Keep u = x and v = y but use w = 1 + x/100. The vertical segment from (0, 0) to (0, 40) keeps its height. How tall is the matching segment at x = 100?

<details>
<summary>Follow the two endpoints</summary>

The divisor there is 2. The endpoints (100, 0) and (100, 40) become (50, 0) and (50, 20). The right side is half as tall as the left. Skipping the division would leave both heights at 40.

</details>

Uniformly scaling H by any nonzero factor cancels in division. Nine entries therefore leave eight free parameters. Each target (a, b) imposes two linear constraints, u = aw and v = bw. Four pairs with no three collinear in either view determine the map. Compare the two distinct pairs for an orientation-preserving similarity and three noncollinear pairs for an affine map.

### The detector hands you C, A, D, B. Which one goes first?

Draw an arrow from the center to each point. `atan2(dy, dx)` returns the direction of that arrow, using the signs of both components to distinguish opposite directions. Here angles increase clockwise on the picture because y points down. Sorting makes a walk around the rim. That direction of travel is the **winding**.

A small stamp identifies A as the original top-left corner. Rotate the sorted list so A comes first. The destination starts at top left and walks clockwise too. If the plate rotates in the camera, follow the stamp even when another point has the smallest angle.

```python
import cv2
import numpy as np

raw = np.float32([[85,45], [10,10], [35,30], [70,5]])
delta = raw - raw.mean(axis=0)
order = np.argsort(np.arctan2(delta[:, 1], delta[:, 0]))
stamp = 1  # A is at index 1 in raw
first = np.flatnonzero(order == stamp)[0]
p = raw[np.roll(order, -first)]
assert p.tolist() == [[10,10], [70,5], [85,45], [35,30]]
q = np.float32([[0,0], [80,0], [80,40], [0,40]])
H = cv2.getPerspectiveTransform(p, q)
points = np.column_stack([p, np.ones(4)])
uvw = points @ H.T  # rows store points
xy = uvw[:, :2] / uvw[:, 2:]
assert np.allclose(xy, q)
print(np.round(xy[2], 2))  # [80. 40.]
```

Suppose a fifth mark at (45, 20) was measured separately at (53, 12) on the reference plate. It never entered the fit. Would it pass a one-pixel tolerance? Keep H from the previous block.

```python
u, v, w = H @ np.array([45., 20., 1.])
error = np.linalg.norm([u/w - 53, v/w - 12])
print(round(float(error), 2))
```

<details>
<summary>Compare the fifth mark</summary>

The warp predicts about (52.87, 11.50). The straight-line error is 0.52 pixels, so this one check passes. Four fitted corners alone could never have caught a cyclic shift in which all four were sent to the wrong corners. Check several independent marks across the plate.

</details>

Each row of `points` is one corner with a final 1. Multiplying on the right by `H.T` applies H to each point. The slice `uvw[:, 2:]` keeps the divisors in a 4 × 1 column so each corner divides both coordinates by its own w.

For a real crop `cv2.warpPerspective(image, H, (81, 41))` includes both endpoints. It samples through the inverse map so every destination has a lookup. A perfect fit to these four points is almost guaranteed. Check extra landmarks. For noisy data use more well-spread points, center and scale coordinates before a numerical fit and watch for near-collinearity. Tiny corner errors can then move distant pixels dramatically.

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

## Why a nearer point moves farther when the camera translates

Imagine a tiny hole admitting one ray from a scene point (X, Y, Z). X is distance right and Z is depth straight ahead. At X = 1 m and Z = 5 m the ray moves one unit right for every five forward. On a virtual image plane f = 500 pixels ahead, it lands 100 pixels right of the point straight ahead, called the principal point. These similar triangles give horizontal offset fX/Z, with focal length f in pixels. At half the depth the same sideways displacement spans twice as many pixels.

In matrix form p ∼ K [R | t] P. P is a world point with a final 1. Rotation R and translation t bring it into camera coordinates. The intrinsic matrix K scales by focal lengths and adds the principal point after division. The symbol ∼ allows a nonzero common scale. Correct lens distortion separately before relying on straight lines.

<a name="start-with-a-case"></a>

## A road warp leaves a double roof

![A road pixel moves ten pixels left. A roof pixel moves twenty.](assets/cv-stereo.svg)

Both landmarks start at the same column on different rows. Shift the right image ten pixels right to align the road and the roof still misses by ten.

With pure rotation about the camera center, only ray directions matter, so one homography can cover multiple depths. Translate the camera and a plane still admits a homography, but depth-dependent motion between planes produces parallax. Fitting the road more carefully cannot remove the roof error.

<a name="stereo-and-epipolar-geometry"></a>

## Epipolar geometry narrows the search to a line

One pixel in the left image fixes a ray, leaving depth unknown. The ray and both camera centers usually define a plane. Its intersection with the right image is an epipolar line.

![Top view of two camera centers. Two points share one left viewing ray but have distinct projections at the right.](assets/cv-rays.svg)

View the camera pair from above. The thin horizontal line marks virtual image planes. The two possible points give one left pixel and two different right pixels. The nearer one shifts farther left in the right image.

The 3 × 3 fundamental matrix F takes a homogeneous left pixel x₁ to the three line coefficients (a, b, c). For a matching right pixel x₂ = (u, v, 1), the test x₂ᵀ F x₁ = au + bv + c = 0 follows immediately. With camera intrinsics removed use the essential matrix instead.

Try line coefficients (0, 1, −20). Both (30, 20) and (60, 20) pass. The candidate (30, 23) misses by three rows. For a general line, divide the absolute value of au + bv + c by √(a² + b²) to get pixel distance. Otherwise doubling all three coefficients would double the reported error for the very same line. Check the sensor model for satellite strips before assuming this straight-line constraint.

Rectification warps the images to put corresponding lines on the same row. For ideal aligned cameras with equal focal lengths and principal points, shift the right camera by baseline B to the right. Subtract its coordinate f(X − B)/Z from fX/Z. The unknown X cancels, leaving disparity d = fB/Z.

### Halve disparity and depth doubles

Set f = 500 pixels and B = 0.2 meters. In our diagram the roof is 100/20 = 5 meters away along the optical axis and the road is at 100/10 = 10 meters. Try adding one pixel of error to a distant point. At disparity 2, changing to 3 moves the estimate from 50 m to about 33.3 m. At disparity 20, changing to 21 changes depth by only about 0.24 m.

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

<a name="checking-dense-matches"></a>

## A dense match can pass a round trip and still be wrong

A sparse matcher pairs selected landmarks. A dense matcher estimates locations across a grid. Map (40, 20) forward and back. A return to (43, 24) misses by √(3² + 4²) = 5 pixels. A return to (40, 20) can still pair identical windows one bay apart in both directions.

Suppose we accept returns within one pixel. Before you follow the red arrows, use the door to decide where window 1 belongs.

![The red match skips one window and returns to its own starting point. The cycle error is zero even though the doorway proves the match wrong.](assets/false-return.svg)

Number the windows from the doorway. Both directions can agree on the same bad pair. Returning to (43, 24) would fail the one-pixel check, but returning exactly to (40, 20) still leaves the wrong window.

Use independent points across the overlap. A larger comparison patch can include a unique doorway but can also cross a depth boundary. Reflections change appearance, moving vehicles violate static geometry and occlusions leave no physical counterpart. Mark such regions uncertain.

<a name="reading-an-airborne-alignment"></a>

## Read the residuals before blending

On the airborne pair, plot arrows from predicted to observed landmarks. Uniformly reversed shifts warrant a transform-direction check. Errors concentrated on roofs suggest parallax. If both road and roof align but a single vehicle drifts, check acquisition times. The next chapter tackles the problem we assumed away here. Where do reliable landmark pairs come from?

<!-- trainee-navigation -->
[← Previous — Signals, filters, edges and Fourier analysis](cv-filtering.md) · [Next → — Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md)
<!-- /trainee-navigation -->
