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

- [Voting for a geometric explanation](#voting-for-a-geometric-explanation)

- [Homogeneous coordinates and transformations](#homogeneous-coordinates-and-transformations)

- [Camera projection](#camera-projection)

- [Stereo and epipolar geometry](#stereo-and-epipolar-geometry)

- [Reading an airborne alignment](#reading-an-airborne-alignment)

</details>

## Voting for a geometric explanation

Represent a line by its normal angle θ and distance ρ from the origin. Each edge pixel votes for every line through it using ρ = x cos θ + y sin θ. Several pixels on the same stripe vote together at one angle and distance. That peak is a Hough detection.

![Each coloured point traces a curve of possible lines. All four curves meet at 45°, where the points agree on one line.](assets/votes.gif)

Each coloured point traces a curve of possible lines. All four curves meet at 45°, where the points agree on one line.

In $\rho=x\cos\theta+y\sin\theta$, the normal vector (cos θ, sin θ) has length one. Projecting a point onto that direction gives the signed distance of its line from the origin. Points (1, 4) and (2, 3) both give 5/√2 at 45°. The normal form also represents vertical lines without an infinite slope.

Discretize angle and distance into bins. Very fine bins split noisy votes across neighbours. Coarse bins merge nearby borders. Look for local peaks and check how much of each proposed line has support.

## Homogeneous coordinates and transformations

Write a point as (x, y, 1). A 3 × 3 matrix can now express translation as well as rotation. When the result is (u, v, w), divide by w to recover (u/w, v/w). A projective mapping between planes is called a homography.

Translate the point (2, 3) by (5, −1). In homogeneous coordinates the last column of the matrix contributes that offset because the third component is one. You get (7, 2, 1). Scaling all three coordinates by two represents the same point. A zero last coordinate describes a direction at infinity.

A rigid transform preserves distances, a similarity also allows uniform scaling and an affine transform preserves parallel lines. A homography can send parallel edges toward a finite vanishing point. It has nine coefficients up to a common scale, hence eight degrees of freedom. Each matched point supplies two equations. Four well-spread pairs in general position suffice in exact arithmetic.

Order corners consistently. A swapped pair can fold the plate. Check orientation and area, then map held-out points forward and back. A tiny residual on the four fitted corners says little about stability beyond them.

For OCR, a consistent clockwise order still leaves four possible starting corners. A cyclic shift can rotate a geometrically perfect plate by 90°. Put a visible marker near the intended top left in a test image and verify where it lands.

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

## Camera projection

In a pinhole camera, similar triangles give x − cₓ = fX/Z. Here f is focal length in pixels, cₓ is the image centre along x, and X and Z are sideways position and depth in camera coordinates. Double the depth and the offset halves.

Start with world coordinates P. Rotate and translate into the camera frame using RP + t. Divide the first two components by camera depth. Intrinsics then scale the normalized coordinates by focal lengths in pixels and add the principal point. The principal point can differ from the image centre. Lens distortion adds another displacement, especially near the edges.

If the image is resized by half, halve focal lengths and principal-point coordinates under the same coordinate convention. Cropping shifts the origin. Using intrinsics from the original image on a resized crop introduces systematic error even with perfect correspondences.

<a name="start-with-a-case"></a>

## When one warp aligns the road but misses the roof

Move the camera sideways. Nearby surfaces shift farther across the image than distant ones. This difference is parallax. A homography fitted to the road captures its depth geometry. The roof belongs to another plane.

A camera that rotates about its optical centre sees each ray from the same origin. A homography can then relate views across many depths. Translation changes the origin. For a horizontal displacement B, two front-facing surfaces at depths Z₁ and Z₂ differ in shift by fB(1/Z₁ − 1/Z₂). Align one surface and that difference remains on the other. Increasing the match count cannot remove this residual.

![Why do roads align but roofs drift? View A; One planar warp; View B](assets/cv-geometry-toy.svg)

<a name="checking-dense-matches"></a>

## What makes a dense match trustworthy?

Registration aligns two views. A sparse matcher pairs landmarks. A dense matcher estimates a corresponding location across a grid. Pick a roof corner and a road marking. If the road aligns but the roof shifts, a change in viewpoint can explain the difference through parallax. In video a moving car can shift independently of the background.

Start with stable points spread across the overlap. Hold some back to measure pixel error after fitting. Map a pixel forward and then back. If (40, 20) returns to (43, 24), the round trip misses by five pixels. Flag uncertain matches and occlusions. Two identical windows may match each other perfectly in both directions, so check independent landmarks as well.

## Stereo and epipolar geometry

Where should you search for a match? In a pinhole stereo pair with known geometry, the epipolar line narrows the search for a visible static point. Several windows can lie on the same line. Compare their appearance and surrounding matches. For satellite strips, check the sensor model before assuming a single straight line applies across the image.

In a rectified stereo pair corresponding points lie on the same row. Subtract their horizontal coordinates to get disparity d. With cameras B metres apart, d = fB/Z. A general camera pair constrains the match to an epipolar line.

The first camera centre, the second centre and a scene point define a plane. Its intersection with the second image plane is the epipolar line. In homogeneous pixel coordinates $x_2^\top F x_1=0$. Multiplying the fundamental matrix F by x₁ yields the line coefficients. A candidate x₂ must lie on that line within measurement tolerance.

Rectification warps both images so the lines become horizontal. In the ideal parallel pair, subtracting the two projection equations cancels the point’s horizontal position. Rearrangement gives $Z=\frac{fB}{d}$. Occlusion can leave no valid correspondence at all. Check that the right-to-left match returns near the starting pixel before accepting depth.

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

## Reading an airborne alignment

Draw residual arrows from predicted to measured positions on independent landmarks. If arrows agree on rooftops and vanish on asphalt, try separating surfaces before fitting a more flexible warp.

Choose independent landmarks on both asphalt and roofs. Draw the vector from each projected location to the observed one. A common offset suggests a translation or origin error. Residuals growing toward image edges suggest distortion. Errors that change with height suggest parallax. Keep those as hypotheses until you compare a corrected model on held-out landmarks with known coordinate units.

**Try it yourself**

A stereo rig has f = 800 pixels and B = 0.2 m. What depth gives eight pixels of disparity?

<details>
<summary>Check my reasoning</summary>

Z = 800 × 0.2 / 8 = 20 m. Four pixels would mean 40 m.

</details>

<!-- trainee-navigation -->
[← Previous — Signals, filters, edges and Fourier analysis](cv-filtering.md) · [Next → — Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md)
<!-- /trainee-navigation -->
