# Features, RANSAC, warping, optical flow and tracking

<!-- trainee-navigation -->
[← Previous — Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Next → — Classical CV for plates and airborne imagery](../lessons/02-classical-cv.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Ten landmarks agree that a building shifted right. Where would you place it? Here are the ten horizontal shifts, measured in pixels between two views. We’ll assume zero vertical motion for this first experiment.

```text
18   19   20   20   20   21   22   100   101   102
```

![Seven shifts near twenty, three near a hundred and an empty gap containing their mean.](assets/cv-shift.svg)

Each bar counts exact shifts. A two-pixel tolerance around 20 collects the entire left group. The arithmetic mean predicts a location that none of the ten pairs supports.

These are constructed measurements in a one-dimensional example. The arithmetic looks fine. The correspondence list is suspect. Before we use a vote to decide between those two peaks, let’s find out how an incorrect match can look convincing in the first place. Keep the [two-image stitching exercise](../../labs/research/02-classical-cv.md#task-2-stitch-two-images-from-one-flight) in mind.

<details>
<summary>Jump to a concept</summary>

- [A corner pins down two directions. An edge leaves one free.](#choose-points-that-constrain-motion)

- [The closest descriptor may barely beat the runner-up](#ambiguity-before-geometry)

- [Repeated windows can shift an entire wall by one bay](#start-with-a-case)

- [RANSAC proposes a shift, counts agreement and refits](#ransac-and-model-validity)

- [A forward map places the image. Its inverse fills the pixels.](#warping-and-blending)

- [Lucas–Kanade turns the same gradients into motion](#optical-flow-from-local-evidence)

- [A motion estimate still needs an identity](#from-flow-to-tracks-and-scene-understanding)

</details>

<a name="choose-points-that-constrain-motion"></a>

## A corner pins down two directions. An edge leaves one free.

![Flat, vertical edge and corner patches constrain zero, one and two components of motion.](assets/cv-corners.svg)

Move a small viewing window down over each pattern. Only the corner reveals a vertical displacement while the edge stays inside the window.

Imagine nudging a patch by (u, v). For a small shift a pixel changes by roughly Iₓu + Iᵧv, where Iₓ and Iᵧ are the horizontal and vertical brightness slopes. On the straight edge Iᵧ is zero everywhere. Any v gives the same predicted change. At the corner some pixels respond to u and others respond to v.

### Harris corner detection measures the weakest direction indirectly

Take two pixels whose slopes are (3, 0) and (0, 3). A step (u, v) changes them by 3u and 3v. The total squared change is 9u² + 9v². Every unit step costs 9 because u² + v² = 1. Now turn both slopes horizontal, (3, 0) and (3, 0). The cost becomes 18u². Slide straight down and the cost vanishes. The same total gradient strength can hide a completely invisible direction.

For a larger patch, square each predicted change and add over the patch. The coefficients of u², uv and v² are ΣIₓ², 2ΣIₓIᵧ and ΣIᵧ². Collect them in the symmetric structure tensor M with ΣIₓIᵧ on both off-diagonals. Equivalently, stack one gradient per row in A and compute M = AᵀA.

The two eigenvalues of M give the minimum and maximum summed squared change for unit steps in this linear approximation. Our examples give (9, 9) and (0, 18). The determinant det(M) is their product and the trace is their sum. Large values in both directions indicate a good corner. Harris scores det(M) − k trace(M)². For eigenvalues 9 and 9 with k = 0.04, the score is 81 − 0.04 × 18² = 68.04. For 18 and 0 the same total variation gives −12.96.

A constant brightness offset drops out of derivatives. Doubling contrast doubles gradients, quadruples both eigenvalues and multiplies the Harris score by sixteen. A fixed threshold may select different points. Rotation ideally preserves the eigenvalues, though sampling changes the result. Zoom changes which details a fixed window contains.

<a name="ambiguity-before-geometry"></a>

## The closest descriptor may barely beat the runner-up

A detector chooses a location. A descriptor summarizes its surroundings for comparison. The scale-invariant feature transform (SIFT) subtracts neighboring levels of Gaussian blur and finds peaks and troughs across position and blur scale. It assigns a dominant orientation and counts gradient directions in local cells relative to that orientation. If a patch rotates 30° and its reference direction rotates with it, a slope 10° from that reference still falls at 10°. Normalization reduces sensitivity to contrast. A severe change in viewpoint can still rearrange the cells.

How far apart are two descriptors? For SIFT, take ordinary Euclidean distance. Square each difference between corresponding entries, add the squares and take the square root. Default ORB stores a series of yes/no brightness comparisons as bits. Use Hamming distance, the count of disagreeing bits.

Try matching the byte 00000000. Candidate 128 is 10000000 and candidate 3 is 00000011. Which wins? Numeric distance favors 3. Hamming favors 128 because only one answer changed. Check how your descriptor stores evidence before choosing a matcher.

Suppose the two smallest descriptor distances are 0.10 and 0.11. Their ratio is 0.91. Another patch gives 0.15 and 0.50, a ratio of 0.30. A rule keeping ratios below 0.8 would prefer the second patch despite its larger best distance. Treat two exact ties at zero as ambiguous. Tune the threshold against known pairs.

<a name="start-with-a-case"></a>

## Repeated windows can shift an entire wall by one bay

Suppose the true shift is 20 pixels and neighboring windows repeat every 81. Choosing the next window gives 101, explaining our second peak. Checking whether each patch also wins the reverse search helps with many-to-one matches. Two windows can still choose one another incorrectly. Look for an independent doorway or street sign.

<a name="ransac-and-model-validity"></a>

## RANSAC proposes a shift, counts agreement and refits

Random sample consensus (RANSAC) starts with just enough pairs to determine a model. For translation that’s one pair. Draw 101 first. Subtract it from each observed shift and keep absolute errors of at most two pixels. Three survive. Draw 18 next. You get five votes, missing 21 and 22. A draw of 20 gathers seven.

Here we can enumerate every possible sample instead of drawing randomly. Each inlier is a pair that meets the tolerance. On the winning subset the mean minimizes summed squared horizontal error. In the code, `None` inserts a new axis. Subtracting a 1 × 10 row from a 10 × 1 column tests every proposal against every pair. Row zero starts with errors 0, 1, 2, 2, 2 and then exceeds tolerance.

```python
import numpy as np

dx = np.array([18, 19, 20, 20, 20, 21, 22, 100, 101, 102])
errors = abs(dx[:, None] - dx[None, :])  # proposal × pair
agree = errors <= 2
winner = agree.sum(axis=1).argmax()
kept = dx[agree[winner]]
print(dx.mean(), kept.size, kept.mean())  # 44.3 7 20.0
assert abs(kept.mean() - 20) < 1e-8
```

### Why four-point hypotheses need more attempts

If each draw independently has inlier probability w, all s points are good with probability wˢ. One trial misses with probability 1 − wˢ. After N independent trials the miss probability is (1 − wˢ)ᴺ. To reach success probability p, require this to be at most 1 − p. Taking logs and dividing by a negative number reverses the inequality.

$$
N\geq\frac{\log(1-p)}{\log(1-w^s)}
$$

At w = 0.7 and p = 0.99, round up to 4 attempts for translation and 17 for a four-point homography. This estimate assumes 0 < w,p < 1 and usable samples. Drawing four distinct pairs from exactly seven good and three bad gives only (7/10)(6/9)(5/8)(4/7) = 1/6 probability, even before rejecting collinear points. With fresh independent four-point subsets each trial, 17 attempts now succeed only about 95.5% of the time. You need 26 for 99% under that sampling rule.

Now reverse the counts. Seven repeated windows vote for 101 while three unique signs vote for 20. More attempts can expose both peaks but the biggest still wins incorrectly. Plot residuals at held-out landmarks across the overlap. A threshold too loose accepts false pairs and one too tight discards noisy true pairs. No threshold fixes parallax across distinct depths.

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

<a name="warping-and-blending"></a>

## A forward map places the image. Its inverse fills the pixels.

Double the horizontal scale. Source columns 0 and 1 land at 0 and 2, leaving column 1 empty. Shrink instead and several samples can collide. Visit every output pixel and apply the inverse transformation to find its source. If the answer lies between pixels, bilinear interpolation uses four neighbors.

![A fractional coordinate one quarter across and halfway down gives intensity fifty.](assets/cv-sample.svg)

The orange point is one quarter of the way across each row. Interpolate the top row as (3 × 0 + 40) / 4 = 10 and the bottom as (3 × 80 + 120) / 4 = 90. Halfway down gives (10 + 90) / 2 = 50.

Transform the corners to size your canvas and translate negative coordinates into it. Warp an all-ones validity mask with nearest-neighbor sampling and zero outside the image. Black pavement is valid data. Blend only where both images have support. A Laplacian pyramid lets broad exposure changes fade gradually while sharp details cross a narrow seam. Save the unblended overlay first. A double roof can disappear into blur and still be misplaced.

<a name="optical-flow-from-local-evidence"></a>

## Lucas–Kanade turns the same gradients into motion

What if the views are successive video frames? A visible point that keeps its brightness satisfies I(x + u, y + v, t + 1) ≈ I(x, y, t). At a fixed pixel, the next frame changes brightness by Iₜ. Moving a little in that frame adds roughly Iₓu + Iᵧv. To follow a point of unchanged brightness, those changes must cancel. With temporal change Iₜ over one frame we get Iₓu + Iᵧv ≈ −Iₜ.

One equation leaves two unknowns. This is the aperture problem we saw at the edge. Lucas–Kanade assumes a common displacement across a patch. Stack the equations into A and solve for the displacement that minimizes squared residuals. The same M = AᵀA from corner detection measures how well this problem is constrained.

Take right and down as positive. At A the image darkened by one unit. Moving half a pixel to the right recovers that unit because brightness increases by two units per pixel. At B the image brightened, so we need to move up.

![Brightness changes give two independent equations. The repeated horizontal gradient adds no vertical information.](assets/flow-constraint.svg)

The slopes are brightness units per pixel. The time change covers one frame. If B disappears, A and C agree on the horizontal displacement but leave every vertical displacement possible.

```python
import numpy as np

A = np.array([[2., 0.], [0., 4.], [2., 0.]])
dt = np.array([-1., 1., -1.])
for rows in ([0, 1, 2], [0, 2]):
    flow, _, rank, _ = np.linalg.lstsq(A[rows], -dt[rows], rcond=None)
    print(rank, flow.round(2).tolist())
```

```text
2 [0.5, -0.25]
1 [0.5, 0.0]
```

![The horizontal gradient fixes u only. A vertical gradient fixes v and gives a unique intersection.](assets/cv-flow.svg)

Every point on the green vertical line satisfies 2u = 1. The orange constraint 4v = −1 leaves one solution. Removing it makes the entire green line possible again.

Remove the only vertical constraint and the solver returns zero for v because it chooses the shortest solution. Every vertical velocity fits equally well. Rank counts independent constraints here. Even rank two can mislead. Replace B’s slope 4 with 0.01. The same one-unit brightness change now demands −100 pixels of motion, far outside the small-step approximation. A tiny second singular value of A warns that one direction is this sensitive to noise.

A 16-pixel jump becomes two pixels after three halvings. Estimate motion there, double displacement when moving to the next finer grid and refine the remaining error. A tiny car may vanish at the coarsest level. Shadows break brightness constancy, and a window crossing the car boundary mixes two motions.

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

<a name="from-flow-to-tracks-and-scene-understanding"></a>

## A motion estimate still needs an identity

Two cars pass behind a bus. Even perfect flow on the bus cannot tell you which car reappeared. A tracker predicts each car’s state, associates new detections with identities and updates the states. A Kalman filter weights prediction and measurement using their uncertainty. It still needs an association decision.

Record timestamps and missing detections. A shift of 20 pixels over four frame intervals is five pixels per interval on average. Treating it as a single step invents a speed jump. Inspect identity switches, occlusion and camera motion before blaming a trajectory classifier. Keep whole source videos together when splitting data so nearby frames cannot leak into evaluation.

<!-- trainee-navigation -->
[← Previous — Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Next → — Classical CV for plates and airborne imagery](../lessons/02-classical-cv.md)
<!-- /trainee-navigation -->
