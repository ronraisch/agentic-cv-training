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

- [A corner constrains motion along two axes](#choose-points-that-constrain-motion)

- [The runner-up tells you how distinctive a match is](#ambiguity-before-geometry)

- [Repeated windows can agree on the wrong floor](#start-with-a-case)

- [RANSAC needs at least one good sample and a valid model](#ransac-and-model-validity)

- [Inverse warping samples the source for each output pixel](#warping-and-blending)

- [Optical flow loses motion along a uniform edge](#optical-flow-from-local-evidence)

- [A tracklet connects observations through time](#from-flow-to-tracks-and-scene-understanding)

</details>

<a name="choose-points-that-constrain-motion"></a>

## A corner constrains motion along two axes

A window repeats twenty times. A chip in the brickwork appears once. Which would you bet the alignment on? Start by moving a tiny patch sideways and vertically. On a blank wall both moves look harmless. Along an edge one move is almost invisible. At a corner both cost you something.

For a small shift, brightness change is approximately the dot product of the gradient and the shift. Square it and sum over the patch. The resulting two-by-two matrix sums gradient outer products. Its two eigenvalues tell you how strongly the patch constrains motion in two perpendicular directions.

![Move the little patch sideways or down. Only the corner changes clearly in both directions.](assets/worked/cv-matching-motion-0.svg)

Move the little patch sideways or down. Only the corner changes clearly in both directions.

Harris combines the trace and determinant of this matrix to score corners. A high score answers “could I measure a shift here?” We still need to ask whether we can find this particular corner again.

<a name="ambiguity-before-geometry"></a>

## The runner-up tells you how distinctive a match is

A descriptor compresses the neighbourhood into numbers we can compare. SIFT summarizes local gradient orientations after choosing scale and orientation. Differentiation removes a constant brightness offset. Normalization helps with contrast. For floating vectors try Euclidean distance. For binary strings Hamming distance counts unequal bits.

![The nearest descriptor is 12 units away in both cases. Only the second candidate moves.](assets/atlas/7-1.svg)

Two candidates lie at distances 12 and 13. Elsewhere the nearest two are 12 and 40. The best distance ties. The strength of the evidence doesn’t. Divide the best by the runner-up to get 0.92 and 0.30. A ratio closer to one warns that a tiny perturbation could change the winner. A reverse lookup asks whether the winning candidate chooses us back.

<a name="start-with-a-case"></a>

## Repeated windows can agree on the wrong floor

Every window one level down has the right texture. All those wrong matches agree on a vertical shift of one floor. A reverse lookup can happily bring you up the same stairs.

Find a feature outside the repeating pattern. A chipped corner or a sign makes the two candidate transformations disagree. Put that feature aside for evaluation. You’ve just built a test specifically capable of rejecting the tempting wrong answer.

![Twenty confident matches. One wrong wall. Image A; Candidate matches; Image B](assets/cv-matching-motion-toy.svg)

<a name="ransac-and-model-validity"></a>

## RANSAC needs at least one good sample and a valid model

One pair of points proposes a translation. Subtract the source coordinate from the destination, apply that displacement to all the other points and count how many land within tolerance. RANSAC repeats this game, then refits the model using the best group of agreeing points, called inliers.

| Inlier share | Four good pairs | Trials for 99% |
| --- | --- | --- |
| 50% | 6.25% | 72 |
| 80% | 40.96% | 9 |

A homography needs four point pairs. If half the matches are correct, independent draws give an all-good set with probability (½)⁴ = 1/16. The probability of missing every good set in N trials is (15/16)ᴺ. How many tries buy a 99% chance of at least one success?

```python
from math import ceil, log
p, w = 0.99, 0.5
for size in [1, 4]:
    n = ceil(log(1-p) / log(1-w**size))
    print(size, "pairs per trial:", n, "trials")
```

```text
1 pairs per trial: 7 trials
4 pairs per trial: 72 trials
```

In general let p be the desired success probability, w the inlier fraction and s the sample size. Take logs of (1 − wˢ)ᴺ ≤ 1 − p. Dividing by the negative logarithm reverses the inequality. Round $\frac{\log(1-p)}{\log(1-w^s)}$ up to the next integer.

That calculation assumes independent trials and a useful sample. Four nearly collinear points can still produce an unstable fit. Fifteen inliers on one bus may describe the bus. Check their spatial coverage and the held-out chip before accepting the model.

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

## Inverse warping samples the source for each output pixel

Forward mapping is rather like sending everyone to their nearest seat. Two people sit in one chair and the next chair stays empty. Instead, visit each output pixel and ask where it came from.

![The point is closer to the left column. The two left samples each receive three times the weight of either right sample.](assets/worked/cv-matching-motion-1.svg)

The point is closer to the left column. The two left samples each receive three times the weight of either right sample.

At (3.25, 5.5), columns 3 and 4 get weights 0.75 and 0.25. The rows split evenly. Multiplying gives four weights, 0.375, 0.125, 0.375 and 0.125. For class IDs choose a categorical rule such as nearest neighbour. Averaging classes two and four could invent class three.

Project both images’ corners into one frame. Shift the minimum coordinates onto the canvas and allocate space for the maxima. Warp a separate validity mask so real black pixels survive. Inspect the overlap before blending. A soft seam can make a doubled window remarkably hard to spot.

<a name="optical-flow-from-local-evidence"></a>

## Optical flow loses motion along a uniform edge

Optical flow is the apparent displacement of image points between frames. Paint an arrow at each point from its old location to its new one. Camera motion, object motion and changing visibility all affect that picture. For registration we might want only the background arrows. For following a cyclist we want exactly the ones that disagree with the street.

![A vertical edge sliding up looks unchanged inside the window. Sliding right shifts the boundary.](assets/atlas/7-5.svg)

Imagine the same point moving by (u, v) between frames while its brightness stays fixed. Expand the next brightness to first order and cancel the current one. The leftover terms give $I_xu+I_yv+I_t=0$. The subscripts denote changes along x, y and time. Two unknowns, one equation. Along a vertical edge the vertical derivative nearly vanishes, so vertical motion is invisible. This is the aperture problem.

Suppose a vertical edge gives 2u + 0v − 6 = 0. We can infer three pixels of horizontal movement and nothing about vertical movement. Add a horizontal edge from the same moving corner with 0u + 4v + 8 = 0. Now we know v = −2 as well. This is why corners keep turning up in tracking.

Lucas–Kanade borrows nearby equations and solves for one shared velocity by least squares. The matrix controlling stability is the same gradient matrix we met at the corner. For larger movement, solve on a coarse pyramid level, expand the shift, warp and estimate the residual. Large errors can signal occlusion or a lighting change.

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

## A tracklet connects observations through time

Link a few reliable detections of the same car and you have a tracklet. Predict the next position and exclude implausible jumps. Score the remaining pairs by motion, appearance and overlap. One-to-one assignment stops two tracks from claiming a single detection.

| Frame | 41 | 42 | 43 | 44 |
| --- | --- | --- | --- | --- |
| Track A | x = 8 | x = 10 | missing | x = 14 |
| Prediction | — | — | x = 12 | x = 14 |

After an occlusion, uncertainty grows. A fresh tracklet may be safer than confidently giving one car another’s history. To count crossings, remember which side of a line each identity last occupied. Stabilize the camera with background landmarks first. Otherwise one bad match on the windows can send the entire car park across the finish line.

**Try it yourself**

Half the matches are correct. How often is a random four-match sample entirely correct under the independent model?

<details>
<summary>Check my reasoning</summary>

One time in sixteen. Even that sample needs a usable spatial layout to determine a homography.

</details>

<!-- trainee-navigation -->
[← Previous — Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Next → — Classical CV for plates and airborne imagery](../lessons/02-classical-cv.md)
<!-- /trainee-navigation -->
