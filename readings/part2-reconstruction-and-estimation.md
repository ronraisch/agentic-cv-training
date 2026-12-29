<!-- reading-navigation -->
[← Previous · Multiple View Geometry — Part 1: Basics and Two View Geometry](part1-basics-and-two-view-geometry.md) · [Contents](README.md) · [Next · MIT · Optical flow estimation →](mit-flow.md)
> Recommended first · [Read the illustrated walkthrough](part2-reconstruction-and-estimation.html)
<!-- /reading-navigation -->

> [Original](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf) · Andrew Zisserman and Marc Pollefeys · CVPR 2003 · Supplied Markdown edition, part 2 of 2.

# Multiple View Geometry — Part 2: Reconstruction and Estimation

Computing multiview relations (45 min + questions)

- projective reconstruction from two views
- triangulation
- computing the fundamental matrix

# Reconstruction from Two Views

Camera centres **not** coincident

## Reconstruction from two views

![Two cameras viewing a 3D object](images/p2-two-view.png)

Given only image points and their correspondences, what can be determined?

## Two View Reconstruction Ambiguity – algebra

**Given:** image point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$, compute a **reconstruction**:

```math
\{\mathtt{P},\ \mathtt{P}',\ \mathbf{X}_i\} \quad\text{with}\quad \mathbf{x}_i = \mathtt{P}\mathbf{X}_i \quad \mathbf{x}'_i = \mathtt{P}'\mathbf{X}_i
```

**Ambiguity**

```math
\mathbf{x}_i = \mathtt{P}\mathbf{X}_i = \mathtt{P}\,\mathtt{H}(\mathtt{H})^{-1}\,\mathbf{X}_i = \tilde{\mathtt{P}}\tilde{\mathbf{X}}_i
```

```math
\mathbf{x}'_i = \mathtt{P}'\mathbf{X}_i = \mathtt{P}'\,\mathtt{H}(\mathtt{H})^{-1}\,\mathbf{X}_i = \tilde{\mathtt{P}}'\tilde{\mathbf{X}}_i
```

$`\{\tilde{\mathtt{P}},\ \tilde{\mathtt{P}}',\ \tilde{\mathbf{X}}_i\}`$ is an equivalent **Projective Reconstruction**.

Same problem holds however many views we have

## Projective ambiguity

![Two views of a mug](images/p2-ambiguity-mugs.png)

![Reconstruction of the mug, projectively distorted](images/p2-ambiguity-model.png)

How is this ambiguity removed? See part 3.

## Basic Theorem

**Given:** sufficiently many points to compute unique fundamental matrix

- 8 points in general position

**Then:** cameras and 3D points may be reconstructed from two views – **up to a 3D projective transformation**

- except for points on the line between the camera centres

## Projective reconstruction in three steps

1. Compute the epipolar geometry (represented by the fundamental matrix F) from point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$
2. Compute the cameras (**motion**) from the matrix F. Obtain

   $`\displaystyle \mathtt{P} = [\,\mathtt{I} \mid \mathbf{0}\,] \quad \mathtt{P}' = [\,[\mathbf{e}']_\times\mathtt{F} \mid \mathbf{e}'\,], \quad\text{where } \mathtt{F}^\top\mathbf{e}' = 0`$

   where P and P′ are up to a projective ambiguity
3. Compute the 3D structure $`\mathbf{X}_i`$ from the cameras P, P′ and point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$ (**triangulation**)

# Triangulation

## Corresponding points

**Corresponding points** are images of the same scene point

![The same scene point marked in two images](images/p2-corresponding-points.png)

**Triangulation**

![Back-projected rays intersecting](images/p2-triangulation.png)

The back-projected points generate rays which intersect at the 3D scene point

## Problem statement

**Given:** corresponding measured (i.e. noisy) points $`\mathbf{x}`$ and $`\mathbf{x}'`$, and cameras (exact) P and P′, compute the 3D point $`\mathbf{X}`$

**Problem:** in the presence of noise, back projected rays do not intersect

![Skew rays](images/p2-skew-rays.png)

![Measured points off their epipolar lines](images/p2-noisy-epipolar.png)

Measured points do **not** lie on corresponding epipolar lines

## 1. Vector solution

![Mid-point of the shortest segment between two rays](images/p2-midpoint.png)

Compute the mid-point of the shortest line between the two rays

## 2. Linear triangulation (algebraic solution)

Use the equations $`\mathbf{x} = \mathtt{P}\mathbf{X}`$ and $`\mathbf{x}' = \mathtt{P}'\mathbf{X}`$ to solve for $`\mathbf{X}`$

For the first camera:

```math
\mathtt{P} = \begin{bmatrix} p_{11} & p_{12} & p_{13} & p_{14} \\ p_{21} & p_{22} & p_{23} & p_{24} \\ p_{31} & p_{32} & p_{33} & p_{34} \end{bmatrix} = \begin{bmatrix} \mathbf{p}^{1\top} \\ \mathbf{p}^{2\top} \\ \mathbf{p}^{3\top} \end{bmatrix}
```

where $`\mathbf{p}^{i\top}`$ are the rows of $`\mathtt{P}`$

- eliminate unknown scale in $`\lambda\mathbf{x} = \mathtt{P}\mathbf{X}`$ by forming a cross product $`\mathbf{x}\times(\mathtt{P}\mathbf{X}) = \mathbf{0}`$

```math
\begin{aligned}
x(\mathbf{p}^{3\top}\mathbf{X}) - (\mathbf{p}^{1\top}\mathbf{X}) &= 0 \\
y(\mathbf{p}^{3\top}\mathbf{X}) - (\mathbf{p}^{2\top}\mathbf{X}) &= 0 \\
x(\mathbf{p}^{2\top}\mathbf{X}) - y(\mathbf{p}^{1\top}\mathbf{X}) &= 0
\end{aligned}
```

- rearrange as (first two equations only)

```math
\begin{bmatrix} x\mathbf{p}^{3\top} - \mathbf{p}^{1\top} \\ y\mathbf{p}^{3\top} - \mathbf{p}^{2\top} \end{bmatrix} \mathbf{X} = \mathbf{0}
```

Similarly for the second camera:

```math
\begin{bmatrix} x'\mathbf{p}'^{3\top} - \mathbf{p}'^{1\top} \\ y'\mathbf{p}'^{3\top} - \mathbf{p}'^{2\top} \end{bmatrix} \mathbf{X} = \mathbf{0}
```

Collecting together gives

```math
\mathtt{A}\mathbf{X} = \mathbf{0}
```

where $`\mathtt{A}`$ is the $`4\times4`$ matrix

```math
\mathtt{A} = \begin{bmatrix} x\mathbf{p}^{3\top} - \mathbf{p}^{1\top} \\ y\mathbf{p}^{3\top} - \mathbf{p}^{2\top} \\ x'\mathbf{p}'^{3\top} - \mathbf{p}'^{1\top} \\ y'\mathbf{p}'^{3\top} - \mathbf{p}'^{2\top} \end{bmatrix}
```

from which $`\mathbf{X}`$ can be solved up to scale.

**Problem:** does not minimize anything meaningful
**Advantage:** extends to more than two views

## 3. Minimizing a geometric/statistical error

The idea is to estimate a 3D point $`\widehat{\mathbf{X}}`$ which exactly satisfies the supplied camera geometry, so it projects as

```math
\hat{\mathbf{x}} = \mathtt{P}\widehat{\mathbf{X}} \qquad \hat{\mathbf{x}}' = \mathtt{P}'\widehat{\mathbf{X}}
```

and the aim is to estimate $`\widehat{\mathbf{X}}`$ from the image measurements $`\mathbf{x}`$ and $`\mathbf{x}'`$.

![Estimated point and its reprojection distances d and d'](images/p2-geometric-error.png)

```math
\min_{\widehat{\mathbf{X}}}\ \mathcal{C}(\mathbf{x}, \mathbf{x}') = d(\mathbf{x}, \hat{\mathbf{x}})^2 + d(\mathbf{x}', \hat{\mathbf{x}}')^2
```

where $`d(*,*)`$ is the Euclidean distance between the points.

- It can be shown that if the measurement noise is Gaussian mean zero, $`\sim N(0, \sigma^2)`$, then minimizing geometric error is the **Maximum Likelihood Estimate** of X
- The minimization appears to be over three parameters (the position X), but the problem can be reduced to a minimization over one parameter

## Projective reconstruction in three steps (recap)

1. Compute the epipolar geometry (represented by the fundamental matrix F) from point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$
2. Compute the cameras (**motion**) from the matrix F. Obtain

   $`\displaystyle \mathtt{P} = [\,\mathtt{I} \mid \mathbf{0}\,] \quad \mathtt{P}' = [\,[\mathbf{e}']_\times\mathtt{F} \mid \mathbf{e}'\,], \quad\text{where } \mathtt{F}^\top\mathbf{e}' = 0`$

   where P and P′ are up to a projective ambiguity
3. Compute the 3D structure $`\mathbf{X}_i`$ from the cameras P, P′ and point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$ (**triangulation**)

# Computing the fundamental matrix

## F computation – various options

- Linear method (given 8 or more point correspondences)
- Non-linear method (7 point correspondences)
- Automatic estimation – obtain point correspondences and estimate F
- Maximum likelihood estimate

## Problem statement

**Given:** $`n`$ corresponding points $`\{\mathbf{x}_i \leftrightarrow \mathbf{x}'_i,\ i = 1, \ldots, n\}`$ compute the fundamental matrix F such that

```math
\mathbf{x}'^\top_i \mathtt{F}\mathbf{x}_i = 0 \qquad 1 \leq i \leq n
```

**Solution**

Each point correspondence $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$ generates one constraint on $`\mathtt{F}`$

```math
\begin{pmatrix} x'_i & y'_i & 1 \end{pmatrix}
\begin{bmatrix} f_1 & f_2 & f_3 \\ f_4 & f_5 & f_6 \\ f_7 & f_8 & f_9 \end{bmatrix}
\begin{pmatrix} x_i \\ y_i \\ 1 \end{pmatrix} = 0
```

which may be written

```math
x'xf_1 + x'yf_2 + x'f_3 + y'xf_4 + y'yf_5 + y'f_6 + xf_7 + yf_8 + f_9 = 0
```

## The 8 point algorithm

```math
(x'x,\ x'y,\ x',\ y'x,\ y'y,\ y',\ x,\ y,\ 1)
\begin{pmatrix} f_1 \\ f_2 \\ f_3 \\ f_4 \\ f_5 \\ f_6 \\ f_7 \\ f_8 \\ f_9 \end{pmatrix} = 0
```

For n points

```math
\mathtt{A}\mathbf{f} = \begin{bmatrix} x'_1x_1 & x'_1y_1 & x'_1 & y'_1x_1 & y'_1y_1 & y'_1 & x_1 & y_1 & 1 \\ \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\ x'_nx_n & x'_ny_n & x'_n & y'_nx_n & y'_ny_n & y'_n & x_n & y_n & 1 \end{bmatrix}
\begin{pmatrix} f_1 \\ f_2 \\ f_3 \\ f_4 \\ f_5 \\ f_6 \\ f_7 \\ f_8 \\ f_9 \end{pmatrix} = \mathbf{0}
```

A is an n x 9 measurement matrix, and $`\mathbf{f}`$ is the fundamental matrix written as a 9-vector

- For 8 points, A is an 8 x 9 matrix and $`\mathbf{f}`$ can be computed as the null-vector of A, i.e. $`\mathbf{f}`$ is determined up to scale

This method is known as the **"8 point algorithm"**

## More on the 8 point algorithm

For $`n > 8`$ point correspondences, $`\mathtt{A}`$ is a $`n\times9`$ matrix,

```math
\begin{bmatrix} x'_1x_1 & x'_1y_1 & x'_1 & y'_1x_1 & y'_1y_1 & y'_1 & x_1 & y_1 & 1 \\ \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\ x'_nx_n & x'_ny_n & x'_n & y'_nx_n & y'_ny_n & y'_n & x_n & y_n & 1 \end{bmatrix} \mathbf{f} = \mathbf{0}
```

There is not an exact solution, $`\Rightarrow`$ a least-squares solution

**Least-squares solution**

1. Minimize $`\|\mathtt{A}\mathbf{f}\|`$ subject to $`\|\mathbf{f}\| = 1`$.
2. Take Singular Value Decomposition (SVD): $`\mathtt{A} = \mathtt{UDV}^\top`$.
3. Solution is last column of $`\mathtt{V}`$ (corresp: smallest singular value)

## The singularity constraint

Fundamental matrix has rank 2: $`\det(\mathtt{F}) = 0`$.

![Epipolar lines when F is not rank 2, and when it is](images/p2-singularity.png)

- F estimated by the 8-point algorithm will **not** satisfy this constraint in general

## Enforcing the singularity constraint via the SVD

1. SVD: $`\mathtt{F} = \mathtt{UDV}^\top`$
2. $`\mathtt{U}`$ and $`\mathtt{V}`$ are orthogonal, $`\mathtt{D} = \mathrm{diag}(r, s, t)`$.
3. $`r \geq s \geq t`$.
4. Set $`\mathtt{F}' = \mathtt{U}\,\mathrm{diag}(r, s, 0)\,\mathtt{V}^\top`$.
5. Resulting $`\mathtt{F}'`$ is singular.
6. Minimizes the Frobenius norm of $`\mathtt{F} - \mathtt{F}'`$
7. $`\mathtt{F}'`$ is the "closest" singular matrix to $`\mathtt{F}`$.

## Solution for 7 points

1. Form the $`7\times9`$ set of equations $`\mathtt{A}\mathbf{f} = \mathbf{0}`$
2. The system has a 2-dimensional solution set
3. General solution (use SVD) has the form

   $`\displaystyle \mathbf{f} = \lambda\mathbf{f}_0 + \mu\mathbf{f}_1`$
4. In matrix terms

   $`\displaystyle \mathtt{F} = \lambda\mathtt{F}_0 + \mu\mathtt{F}_1`$
5. Condition $`\det\mathtt{F} = 0`$ gives cubic equation in $`\lambda`$ and $`\mu`$
6. Either one or three real solutions for ratio $`\lambda : \mu`$

# Automatic Computation of the fundamental matrix

## First image

![First image of a corridor](images/p2-first-image.png)

## Second image

![Second image of the corridor](images/p2-second-image.png)

## The task

**Given** Image pair

![The image pair](images/p2-image-pair.png)

**Find** The fundamental matrix $`\mathtt{F}`$ **and** correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$.

- Compute image points
- Compute correspondences
- Compute epipolar geometry

## Step 1: interest points

![Harris corners in both images](images/p2-harris.png)

**Harris corner detector**

100's of points per image

## Step 2a: match points – proximity

![Disparity search window](images/p2-proximity.png)

- proximity - search within disparity window

## Step 2b: match points – cross-correlate

![Correlation patches inside the search window](images/p2-cross-correlate.png)

- cross-correlate on intensity neighbourhoods

## Correlation matching results

![Corners and putative matches](images/p2-correlation-matches.png)

- Many wrong matches (10-50%), but enough to compute F

## Robust line estimation - RANSAC

Fit a line to 2D data containing outliers

![Least-squares fit versus RANSAC fit](images/p2-ransac-line.png)

There are two problems

1. a line **fit** which minimizes perpendicular distance
2. a **classification** into inliers (valid points) and outliers

**Solution**: use robust statistical estimation algorithm RANSAC (RANdom Sample Consensus) [Fishler & Bolles, 1981]

## RANSAC robust line estimation

**Repeat**

1. Select random sample of 2 points
2. Compute the line through these points
3. Measure support (number of points within threshold distance of the line)

**Choose the line with the largest number of inliers**

- Compute least squares fit of line to inliers (regression)

## Algorithm summary – RANSAC robust F estimation

**Repeat**

1. Select random sample of 7 correspondences
2. Compute F (1 or 3 solutions)
3. Measure support (number of inliers within threshold distance of epipolar line)

**Choose the F with the largest number of inliers**

## Correspondences consistent with epipolar geometry

![Inlier correspondences](images/p2-ransac-inliers.png)

- Use **RANSAC** robust estimation algorithm
- Obtain correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$ **and** $`\mathtt{F}`$

## Computed epipolar geometry

![Epipolar lines meeting at the epipole](images/p2-computed-epipolar.png)

## Projective reconstruction in three steps (recap)

1. Compute the epipolar geometry (represented by the fundamental matrix F) from point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$
2. Compute the cameras (**motion**) from the matrix F. Obtain

   $`\displaystyle \mathtt{P} = [\,\mathtt{I} \mid \mathbf{0}\,] \quad \mathtt{P}' = [\,[\mathbf{e}']_\times\mathtt{F} \mid \mathbf{e}'\,], \quad\text{where } \mathtt{F}^\top\mathbf{e}' = 0`$

   where P and P′ are up to a projective ambiguity
3. Compute the 3D structure $`\mathbf{X}_i`$ from the cameras P, P′ and point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$ (**triangulation**)

## Optimal Estimation of Reconstruction (2-views)

**Given:** $`n > 7`$ imperfectly measured image point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$, compute a **Maximum Likelihood Estimate**

![Maximum likelihood estimation with Gaussian measurement noise](images/p2-optimal-estimation.png)

```math
\min_{\hat{\mathtt{F}},\,\hat{\mathbf{X}}_i}\ \sum_i d\,(\mathbf{x}_i,\ \hat{\mathbf{x}}_i)^2 + d\,(\mathbf{x}'_i,\ \hat{\mathbf{x}}'_i)^2 \quad\text{with } \hat{\mathbf{x}}'^\top_i\,\mathtt{F}\,\hat{\mathbf{x}}_i = 0
```

- Parametrize $`\mathtt{F}`$ as rank 2 matrix, e.g. $`[\mathbf{e}']_\times\mathtt{M}`$, 12 parameters
- Minimize over $`4n + 12`$ parameters using Levenberg–Marquardt

## Summary: computing multiple view relations

We have seen that $`\mathtt{F}`$ can be computed from $`n`$ point correspondences starting from $`\mathbf{x}'^\top_i\mathtt{F}\mathbf{x}_i = 0`$

- $`n \geq 8`$: linear solution of form $`\mathtt{A}\mathbf{x} = \mathbf{0}`$, but have to impose constraint
- $`n = 7`$: minimal solution, non-linear but obeys constraint
- Maximum Likelihood Estimation (MLE), robust estimation

Similar issues apply in estimating other multiple view relations, e.g.

- **Homography** $`\mathtt{H}`$: estimate from $`n`$ image-image point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i`$ starting from $`\mathbf{x}'_i = \mathtt{H}\mathbf{x}_i`$.
  - $`n \geq 4`$: linear solution, no internal constraints
  - MLE, robust estimation
- **Camera resectioning**: Estimate $`\mathtt{P}`$ from world-image point correspondences $`\mathbf{X}_i \leftrightarrow \mathbf{x}_i`$ starting from $`\mathbf{x}_i = \mathtt{P}\mathbf{X}_i`$
  - Require $`n \geq 5.5`$.
- **Trifocal tensor** for three views: Estimate from $`n`$ image-image-image point correspondences $`\mathbf{x}_i \leftrightarrow \mathbf{x}'_i \leftrightarrow \mathbf{x}''_i`$
  - $`n \geq 7`$: linear solution of form $`\mathtt{A}\mathbf{x} = \mathbf{0}`$, but have to impose eight constraints
  - $`n = 6`$ minimal solution, non-linear but obeys constraints
  - MLE, robust estimation

<!-- reading-navigation -->
[← Previous · Multiple View Geometry — Part 1: Basics and Two View Geometry](part1-basics-and-two-view-geometry.md) · [Contents](README.md) · [Next · MIT · Optical flow estimation →](mit-flow.md)
<!-- /reading-navigation -->
