# Features, RANSAC, warping, optical flow and tracking

<!-- trainee-navigation -->
[← Previous — Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Next → — Classical CV for plates and airborne imagery](../lessons/02-classical-cv.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## You matched every window. Are you one floor off?

![Two repeated window grids have three parallel matches displaced down by one floor. The chipped upper corner stays in the same place.](assets/openings/cv-matching-motion.svg)

Trust the three coloured matches for a moment. Where would they put the yellow corner?

<details>
<summary>Check your prediction</summary>

The three matches agree on a translation, but the chipped corner contradicts them. A consensus can be large and wrong when the same pattern repeats. Look for evidence that breaks the symmetry.

</details>

Companion lab: [Two-image stitching](../../labs/research/02-classical-cv.md#task-2-stitch-two-images-from-one-flight).

<details>
<summary>Jump to a concept</summary>

- [Choose points that constrain motion](#choose-points-that-constrain-motion)

- [Ambiguity before geometry](#ambiguity-before-geometry)

- [RANSAC and model validity](#ransac-and-model-validity)

- [Warping and blending](#warping-and-blending)

- [Optical flow from local evidence](#optical-flow-from-local-evidence)

- [From flow to tracks and scene understanding](#from-flow-to-tracks-and-scene-understanding)

</details>

## Choose points that constrain motion

Move a small patch up, down and sideways. A blank wall looks the same in every direction. Along a straight edge one direction remains ambiguous. At a corner both directions change. Corner detectors measure that local variation.

Approximate the change under a small patch shift by the image gradient dotted with the shift. Summing squared changes gives a quadratic form whose matrix sums gradient outer products. Both eigenvalues small means a nearly flat patch. One large eigenvalue means strong change across an edge. Two large eigenvalues indicate a well-constrained corner. Harris combines determinant and trace to score this pattern.

A constant brightness offset disappears under differentiation. A contrast gain still rescales gradients. Descriptors such as SIFT use normalized histograms of local gradient orientations to tolerate some appearance change. Choose an appropriate scale and orientation before comparing patches.

## Ambiguity before geometry

A descriptor summarizes the neighbourhood so you can compare patches numerically. If the closest match is almost as far away as the runner-up, its identity is doubtful. Test the ratio of distances before fitting geometry.

For a floating-point descriptor, compare Euclidean distances. For a binary descriptor, Hamming distance counts disagreeing bits. If the two nearest distances are 12 and 13, the winner has little advantage. Distances 12 and 40 are more persuasive. The ratio test asks about distinctiveness, while a mutual-nearest check asks whether the second image chooses the first point in return. Neither proves a physical match.

<a name="start-with-a-case"></a>

## Matching a building with repeated windows

A whole row of windows can shift by one bay and still look convincing. Add matches from the roof and the chipped corner. Spread matters because a tiny error near one window can grow far away from it.

Suppose the windows repeat every 40 pixels. A whole group of matches can be off by 40 in the same direction. Their reprojection errors may be tiny under the wrong translation. Add an asymmetric sign or a roof corner and inspect the agreement there. A useful test set includes places where the competing transformations predict visibly different results.

![Twenty confident matches. One wrong wall. Image A; Candidate matches; Image B](assets/cv-matching-motion-toy.svg)

## RANSAC and model validity

What is RANSAC? It tries candidate alignments from small random samples and counts how many other matches agree.

RANSAC repeatedly fits a model to a small random sample and counts matches within a chosen error tolerance. Refit on the best consensus. With independent draws and inlier fraction w, a sample of s matches is all good with probability wˢ.

For a translation, one pair proposes a displacement. For a homography you need four pairs in general position. Draw the smallest sample, fit, project all candidate points and count how many land within a stated pixel tolerance. Refit on the winning inliers and recompute errors.

If the inlier fraction is w and sample size is s, a random trial fails with probability 1 − wˢ under independent sampling. After N independent trials that failure probability is raised to N. Requiring it to be at most 1 − p gives a trial budget of $\frac{\log(1-p)}{\log(1-w^s)}$ rounded up. At w = 0.5, s = 4 and p = 0.99 you need 72 trials.

An all-inlier sample can still be nearly collinear. Fifteen matches concentrated on a single vehicle may describe its motion better than the road. Plot coverage and test fixed landmarks before calling the consensus camera motion.

### Self-check

Most inliers lie on one building wall, but the road and roof do not align. What is the most informative next check?

- A. Assume a global fit is verified

- B. Blend the panorama more strongly

- C. Increase iteration count immediately

- D. Plot the spatial distribution of residuals and inliers

<details>
<summary>Show answer and explanation</summary>

**D. Plot the spatial distribution of residuals and inliers**

Inliers concentrated on one surface can support a local warp. The spatial pattern of disagreement helps diagnose a model that fails elsewhere.

</details>

## Warping and blending

For each output pixel, map backward into the source and interpolate nearby samples. Forward rounding can leave holes. Blend overlaps only after inspecting alignment, since blending can hide doubled edges.

Suppose the inverse mapping lands at (3.25, 5.5). Bilinear interpolation weights columns 3 and 4 by 0.75 and 0.25 and both rows equally. The four weights are 0.375, 0.125, 0.375 and 0.125. For class IDs, use a categorical rule such as nearest neighbour so interpolation never invents a class.

Project both sets of corners into one coordinate frame. Translate the minimum corner to a nonnegative location and allocate the canvas from the extrema. Warp validity masks too. A black pixel may contain genuine data, so it cannot double as the marker for empty canvas.

## Optical flow from local evidence

Optical flow estimates motion per pixel. Assuming brightness stays constant gives Iₓu + Iᵧv + Iₜ ≈ 0. One equation leaves two velocity components unknown. Lucas–Kanade borrows equations from neighbours assumed to move together.

Expand the next frame’s intensity at a displaced location to first order. Cancel the original brightness and you obtain $I_xu+I_yv+I_t=0$. Along a straight vertical edge the vertical gradient is close to zero, leaving vertical speed unconstrained. This aperture problem is the same ambiguity you met when selecting corners.

Lucas–Kanade stacks nearby equations into a least-squares system for a shared velocity. A nearly singular gradient matrix makes the estimate unstable. For large motion solve at coarse resolution, scale the displacement up, warp and estimate the remaining shift. Test for occlusion and lighting changes where brightness constancy breaks.

### Self-check

A patch contains only a vertical edge with constant appearance along its height. Which motion is hardest to infer locally?

- A. Motion across the edge

- B. Horizontal displacement

- C. Motion along the edge

- D. The component normal to the edge

<details>
<summary>Show answer and explanation</summary>

**C. Motion along the edge**

Moving along a uniform edge preserves its local appearance. The horizontal intensity change constrains motion across it.

</details>

## From flow to tracks and scene understanding

A tracklet is a short chain of observations believed to belong to one object. Predict where it should appear, compare nearby detections and record ambiguous crossings. Camera movement alone can make a parked car trace a long path.

A tracker predicts the next location and uses a gate to discard implausible associations. A cost combining overlap, motion and appearance scores the remaining pairs. A one-to-one assignment prevents two tracks from claiming the same detection. Carry an unmatched track briefly with growing uncertainty. After a long occlusion a new tracklet may be more honest than a confident identity switch.

For a crossing event, count a persistent identity changing sides of a line. Stabilize the camera or express motion relative to fixed landmarks first. Audit duplicate counts when one physical trajectory is broken into several tracklets.

**Try it yourself**

Half the matches are correct. How often is a random four-match sample entirely correct under the independent model?

<details>
<summary>Check my reasoning</summary>

One time in sixteen. Even that sample needs a usable spatial layout to determine a homography.

</details>

<!-- trainee-navigation -->
[← Previous — Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Next → — Classical CV for plates and airborne imagery](../lessons/02-classical-cv.md)
<!-- /trainee-navigation -->
