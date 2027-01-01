<!-- reading-navigation -->
[← Previous · Finding Lane Lines on the Road (optional)](finding-lane-lines-on-the-road.md) · [Contents](README.md) · [Next · Multiple View Geometry — Part 2: Reconstruction and Estimation →](part2-reconstruction-and-estimation.md)
> Recommended first · [Read the illustrated walkthrough](part1-basics-and-two-view-geometry.html)
<!-- /reading-navigation -->

> [Original](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf) · Andrew Zisserman and Marc Pollefeys · CVPR 2003 · Supplied Markdown edition, part 1 of 2.

# Multiple View Geometry — Part 1: Basics and Two View Geometry

![University of North Carolina logo](images/p1-logo-unc.png) ![University of Oxford logo](images/p1-logo-oxford.png)

**Andrew Zisserman**, University of Oxford — <az@robots.ox.ac.uk>
**Marc Pollefeys**, University of North Carolina at Chapel Hill — <marc@cs.unc.edu>

---

## Outline

We will look at two types of problem:

1. **Transfer:** given a point in one image where does it appear in another?
2. **Reconstruction:** compute the cameras and 3D structure

- Informal treatment – no proofs or derivations
- Three aspects: geometry, algebra, estimation
- Notes available at
  - <http://www.robots.ox.ac.uk/~az/tutorials>
  - <http://www.cs.unc.edu/~marc/tutorial/>

## The reconstruction problem …

Given a video sequence

![Unknown camera viewpoints along a path around a scene](images/p1-video-sequence.png)

Reconstruct

- Scene geometry
- Camera motion

## Example

![Image sequence, and the recovered cameras and points](images/p1-image-sequence.png)

## Application – movie special effects

![Movie special effect](images/p1-movie-effects.png)

## Organization

**Part 1: Basics and two view geometry**
- projective cameras, affine cameras
- 2 view geometry: homographies, epipolar geometry

**Part 2: Reconstruction and estimation**
- projective reconstruction from 2 views
- triangulation, estimation of the fundamental matrix

**Break (9.45-10.15)**

**Part 3: Three and more views**
- trifocal tensor, factorization
- bundle adjustment, auto-calibration

**Part 4: Reconstruction from multiple views and applications**
- correspondences for sequences
- augmenting video sequences
- surface reconstruction from sequences

---

## Part I

- projective cameras, affine cameras
- 2 view geometry: homographies, epipolar geometry

# Camera geometry

## Imaging and camera geometry

- perspective projection
- camera centre, image point and scene point are collinear
- an image point back projects to a ray in 3-space
- depth of the scene point is unknown

![Camera centre C, image point x on the image plane, and scene point X](images/p1-imaging-geometry.png)

## Notation – A Projective Camera

The camera model for perspective projection is a linear map between homogeneous point coordinates

```math
\underbrace{\begin{pmatrix} x \\ y \\ 1 \end{pmatrix}}_{\text{Image Point}}
=
\begin{bmatrix} \quad & \mathtt{P}\;(3\times 4) & \quad \end{bmatrix}
\underbrace{\begin{pmatrix} \mathrm{X} \\ \mathrm{Y} \\ \mathrm{Z} \\ 1 \end{pmatrix}}_{\text{Scene Point}}
```

```math
\lambda \mathbf{x} = \mathtt{P}\,\mathbf{X}
```

e.g. if $`\mathtt{P} = [\mathtt{I} \mid 0]`$ then

```math
x = \frac{\mathrm{X}}{\mathrm{Z}} \qquad y = \frac{\mathrm{Y}}{\mathrm{Z}}
```

- $`\mathtt{P}`$ has 11 degrees of freedom (essential parameters).

## Camera calibration and pose

```math
\mathtt{P} = \mathtt{K}\,[\,\mathtt{R} \mid \mathbf{t}\,]
```

- $`\mathtt{K}`$: internal calibration
- $`\mathtt{R}`$: rotation, and $`\mathbf{t}`$: translation, from world to camera coordinate frame

![P = K[R|t] with camera and world coordinate frames](images/p1-calibration-equation.png)

$`\mathtt{K}`$ is a $`3\times3`$ upper triangular matrix, called the camera calibration matrix:

```math
\mathtt{K} = \begin{bmatrix} \alpha_x & s & x_0 \\ & \alpha_y & y_0 \\ & & 1 \end{bmatrix}
```

![Image and camera coordinates around the principal point p](images/p1-image-coords.png)

There are five parameters:

1. The **scaling** in the image $`x`$ and $`y`$ directions, $`\alpha_x`$ and $`\alpha_y`$.
2. The **principal point** $`(x_0, y_0)`$, which is the point where the optic axis intersects the image plane.
3. The **skew** $`s`$, which is the angle between the image $`x`$ and $`y`$ axes.

## Weak Perspective

Track back, whilst zooming to keep the image size fixed

![From perspective to weak perspective: increasing focal length and distance](images/p1-weak-perspective.png)

The imaging rays become parallel, and the result is:

```math
\mathtt{P} = \mathtt{K}\begin{bmatrix} r_{11} & r_{12} & r_{13} & * \\ r_{21} & r_{22} & r_{23} & * \\ 0 & 0 & 0 & * \end{bmatrix}
```

A generalization is the **affine camera**

## The Affine Camera

```math
\mathtt{P} = \begin{bmatrix} m_{11} & m_{12} & m_{13} & t_1 \\ m_{21} & m_{22} & m_{23} & t_2 \\ 0 & 0 & 0 & 1 \end{bmatrix}
```

The matrix $`\mathtt{M}_{2\times3}`$ has rank two.

Projection under an affine camera is a linear mapping on **non**-homogeneous coordinates composed with a translation:

```math
\begin{pmatrix} x \\ y \end{pmatrix} =
\begin{bmatrix} m_{11} & m_{12} & m_{13} \\ m_{21} & m_{22} & m_{23} \end{bmatrix}
\begin{pmatrix} \mathsf{x} \\ \mathsf{y} \\ \mathsf{z} \end{pmatrix}
+ \begin{pmatrix} t_1 \\ t_2 \end{pmatrix}
```

- The point $`(t_1, t_2)^\top`$ is the image of the world origin.
- The centre of the affine camera is at infinity.
- An affine camera has 8 degrees of freedom.
- It models weak-perspective and para-perspective.

# Planar transformations for image transfer

## Plane projective transformations

![A world plane π imaged by a camera with centre C](images/p1-plane-to-image.png)

Choose the world coordinate system such that the plane of the points has zero z coordinate. Then the $`3\times4`$ matrix $`\mathtt{P}`$ reduces to

```math
\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} =
\begin{bmatrix} p_{11} & p_{12} & p_{13} & p_{14} \\ p_{21} & p_{22} & p_{23} & p_{24} \\ p_{31} & p_{32} & p_{33} & p_{34} \end{bmatrix}
\begin{pmatrix} \mathsf{x} \\ \mathsf{y} \\ 0 \\ 1 \end{pmatrix}
=
\begin{bmatrix} p_{11} & p_{12} & p_{14} \\ p_{21} & p_{22} & p_{24} \\ p_{31} & p_{32} & p_{34} \end{bmatrix}
\begin{pmatrix} \mathsf{x} \\ \mathsf{y} \\ 1 \end{pmatrix}
```

which is a $`3\times3`$ matrix representing a general plane to plane projective transformation.

## Projective transformations continued

```math
\begin{pmatrix} x'_1 \\ x'_2 \\ x'_3 \end{pmatrix} =
\begin{bmatrix} h_{11} & h_{12} & h_{13} \\ h_{21} & h_{22} & h_{23} \\ h_{31} & h_{32} & h_{33} \end{bmatrix}
\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix}
```

or $`\mathbf{x}' = \mathtt{H}\mathbf{x}`$, where $`\mathtt{H}`$ is a $`3\times3`$ non-singular homogeneous matrix.

![Projective map between planes π and π'](images/p1-homography-planes.png)

- This is the most general transformation between the world and image plane under imaging by a perspective camera.
- It is often only the 3 x 3 **form** of the matrix that is important in establishing properties of this transformation.
- A projective transformation is also called a "homography" and a "collineation".
- H has 8 degrees of freedom.

## Four points define a projective transformation

**Given** $`n`$ point correspondences $`\{x_i, y_i\} \leftrightarrow \{x'_i, y'_i\}`$

**Compute** $`\mathtt{H}`$ such that $`\mathbf{x}'_i = \mathtt{H}\mathbf{x}_i`$

- Each point correspondence gives two constraints

```math
x' = \frac{x'_1}{x'_3} = \frac{h_{11}x + h_{12}y + h_{13}}{h_{31}x + h_{32}y + h_{33}}, \qquad
y' = \frac{x'_2}{x'_3} = \frac{h_{21}x + h_{22}y + h_{23}}{h_{31}x + h_{32}y + h_{33}}
```

and multiplying out generates two **linear** equations for the elements of $`\mathtt{H}`$

```math
\begin{aligned}
x'\,(h_{31}x + h_{32}y + h_{33}) &= h_{11}x + h_{12}y + h_{13} \\
y'\,(h_{31}x + h_{32}y + h_{33}) &= h_{21}x + h_{22}y + h_{23}
\end{aligned}
```

- If $`n \geq 4`$ (no three points collinear), then $`\mathtt{H}`$ is determined uniquely.
- The converse of this is that it is possible to transform any four points in general position to any other four points in general position by a projectivity.

## The importance of the camera centre

![Two image planes sharing the camera centre C](images/p1-camera-centre.png)

- The two image planes are related by a homography H
- H only depends on the camera centre, C, and the planes, **not** on the 3D structure

## Example 1: Removing Perspective Distortion

**Given:** the coordinates of four points on the scene plane
**Find:** a projective rectification of the plane

![Original view and rectified view of a building facade](images/p1-rectification.png)

- This **rectification** does not require knowledge of **any** of the camera's parameters or the pose of the plane.
- It is not always necessary to know coordinates for four points.

## Example 2: Synthetic Rotations

![Original corridor image and two synthetic rotations](images/p1-synthetic-rotations.png)

The synthetic images are produced by projectively warping the original image so that four corners of an imaged rectangle map to the corners of a rectangle. Both warpings correspond to a synthetic rotation of the camera about the (fixed) camera centre.

For a rotation $`\mathtt{H} = \mathtt{KRK}^{-1}`$

## Example III: Building panoramic mosaics

30 frames

![One of the input frames](images/p1-mosaic-input.png)

The camera rotates (and zooms) with fixed centre

## Choice of mosaic frame

Choose central image as reference

![Frames projected onto the reference image plane](images/p1-mosaic-frame.png)

This produces the classic "bow-tie" mosaic.

![Bow-tie panoramic mosaic](images/p1-mosaic-bowtie.png)

## Example IV: Video augmentation

![Original frame](images/p1-augment-original.png)

Original – camera panning sequence

## Augmented sequence

![Augmented frame with text painted on the wall](images/p1-augment-result.png)

# Two View Geometry

Camera centres **not** coincident

- Given an image point in the first view, where is the corresponding point in the second view?
- What is the relative position of the cameras?
- What is the 3D geometry of the scene?

## Notation

The two cameras are P and P′, and a 3D point $`\mathbf{X}`$ is imaged as

```math
\mathbf{x} = \mathtt{P}\mathbf{X} \qquad \mathbf{x}' = \mathtt{P}'\mathbf{X}
```

![Two cameras C and C' viewing the point X](images/p1-two-cameras.png)

```math
\begin{array}{rcl}
\mathtt{P} & : & 3\times4 \text{ matrix} \\
\mathbf{X} & : & \text{4-vector} \\
\mathbf{x} & : & \text{3-vector}
\end{array}
```

> **Warning:** for equations involving homogeneous quantities '=' means 'equal up to scale'

## Images of Planes

Projective transformations between images induced by a plane

```math
\mathbf{x} = \mathtt{H}_{1\pi}\mathbf{x}_\pi \qquad \mathbf{x}' = \mathtt{H}_{2\pi}\mathbf{x}_\pi
```

```math
\begin{aligned}
\mathbf{x}' &= \mathtt{H}_{2\pi}\mathbf{x}_\pi \\
&= \mathtt{H}_{2\pi}\mathtt{H}_{1\pi}^{-1}\mathbf{x} = \mathtt{H}\mathbf{x}
\end{aligned}
```

![Homography between two views induced by the plane π](images/p1-plane-induced.png)

- H can be computed from the correspondence of four points on the plane

# Epipolar geometry

## Epipolar geometry

Given an image point in one view, where is the corresponding point in the other view?

![Baseline, epipole and epipolar line](images/p1-epipolar-query.png)

- A point in one view "generates" an **epipolar line** in the other view
- The corresponding point lies on this line

## Epipolar line

![A point in one image and its epipolar line in the other](images/p1-epipolar-line.png)

**Epipolar constraint**

- Reduces correspondence problem to 1D search along an **epipolar line**

## Epipolar geometry continued

Epipolar geometry is a consequence of the **coplanarity** of the camera centres and scene point

![The epipolar plane](images/p1-epipolar-plane.png)

The camera centres, corresponding points and scene point lie in a single plane, known as the **epipolar plane**

## Nomenclature

![Epipoles and left and right epipolar lines](images/p1-nomenclature.png)

- The **epipolar line** $`\mathbf{l}'`$ is the image of the ray through $`\mathbf{x}`$
- The **epipole** $`\mathbf{e}`$ is the point of intersection of the line joining the camera centres with the image plane
  - this line is the **baseline** for a stereo rig, and
  - the translation vector for a moving camera
- The epipole is the image of the centre of the other camera: $`\mathbf{e} = \mathtt{P}\mathbf{C}'`$, $`\mathbf{e}' = \mathtt{P}'\mathbf{C}`$

## The epipolar pencil

![Epipolar planes rotating about the baseline](images/p1-epipolar-pencil.png)

As the position of the 3D point $`\mathbf{X}`$ varies, the epipolar planes "rotate" about the baseline. This family of planes is known as an **epipolar pencil**. All epipolar lines intersect at the epipole.

(a pencil is a one parameter family)

## Epipolar geometry example I: parallel cameras

![Parallel cameras with the epipoles at infinity](images/p1-parallel-diagram.png)

![Points and corresponding horizontal epipolar lines](images/p1-parallel-images.png)

Epipolar geometry depends **only** on the relative pose (position and orientation) and internal parameters of the two cameras, i.e. the position of the camera centres and image planes. It does **not** depend on the scene structure (3D points external to the camera).

## Epipolar geometry example II: converging cameras

![Converging cameras](images/p1-converging-diagram.png)

![Epipolar lines on two views of a vase](images/p1-converging-images.png)

Note, epipolar lines are in general **not** parallel

## Homogeneous notation for lines

Recall that a point $`(x, y)`$ in 2D is represented by the homogeneous 3-vector $`\mathbf{x} = (x_1, x_2, x_3)^\top`$, where $`x = x_1/x_3,\; y = x_2/x_3`$

A **line** in 2D is represented by the homogeneous 3-vector

```math
\mathbf{l} = \begin{pmatrix} l_1 \\ l_2 \\ l_3 \end{pmatrix}
```

which is the line $`l_1 x + l_2 y + l_3 = 0`$.

**Example** represent the line $`y = 1`$ as a homogeneous vector.

Write the line as $`-y + 1 = 0`$ then $`l_1 = 0, l_2 = -1, l_3 = 1`$, and $`\mathbf{l} = (0, -1, 1)^\top`$.

Note that $`\mu(l_1 x + l_2 y + l_3) = 0`$ represents the same line (only the ratio of the homogeneous line coordinates is significant).

Writing both the point and line in homogeneous coordinates gives

```math
l_1 x_1 + l_2 x_2 + l_3 x_3 = 0
```

- **point on line** $`\quad \mathbf{l}.\mathbf{x} = 0`$ or $`\mathbf{l}^\top\mathbf{x} = 0`$ or $`\mathbf{x}^\top\mathbf{l} = 0`$

![Point x on line l](images/p1-point-on-line.png)

## Lines and points: cross products

- The line $`\mathbf{l}`$ through the two points $`\mathbf{p}`$ and $`\mathbf{q}`$ is $`\mathbf{l} = \mathbf{p} \times \mathbf{q}`$

![Line l through points p and q](images/p1-line-two-points.png)

**Proof**

```math
\mathbf{l}.\mathbf{p} = (\mathbf{p}\times\mathbf{q}).\mathbf{p} = 0 \qquad \mathbf{l}.\mathbf{q} = (\mathbf{p}\times\mathbf{q}).\mathbf{q} = 0
```

- The intersection of two lines $`\mathbf{l}`$ and $`\mathbf{m}`$ is the point $`\mathbf{x} = \mathbf{l} \times \mathbf{m}`$

**Example:** compute the point of intersection of the two lines $`\mathbf{l}`$ and $`\mathbf{m}`$ in the figure below

![Lines y = 1 and x = 2](images/p1-line-intersection.png)

```math
\mathbf{l} = \begin{pmatrix} 0 \\ -1 \\ 1 \end{pmatrix} \qquad
\mathbf{m} = \begin{pmatrix} -1 \\ 0 \\ 2 \end{pmatrix}
```

```math
\mathbf{x} = \mathbf{l}\times\mathbf{m} =
\begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 0 & -1 & 1 \\ -1 & 0 & 2 \end{vmatrix}
= \begin{pmatrix} -2 \\ -1 \\ -1 \end{pmatrix}
```

which is the point (2,1)

## Matrix representation of the vector cross product

The vector product $`\mathbf{v}\times\mathbf{x}`$ can be represented as a matrix multiplication

```math
\mathbf{v}\times\mathbf{x} = \begin{pmatrix} v_2x_3 - v_3x_2 \\ v_3x_1 - v_1x_3 \\ v_1x_2 - v_2x_1 \end{pmatrix} = [\mathbf{v}]_\times \mathbf{x}
```

where

```math
[\mathbf{v}]_\times = \begin{bmatrix} 0 & -v_3 & v_2 \\ v_3 & 0 & -v_1 \\ -v_2 & v_1 & 0 \end{bmatrix}
```

- $`[\mathbf{v}]_\times`$ is a $`3\times3`$ skew-symmetric matrix of rank 2.
- $`\mathbf{v}`$ is the null-vector of $`[\mathbf{v}]_\times`$, since $`\mathbf{v}\times\mathbf{v} = [\mathbf{v}]_\times\mathbf{v} = \mathbf{0}`$.

## Algebraic representation of epipolar geometry

We know that the epipolar geometry defines a mapping

```math
\underbrace{\mathbf{x}}_{\text{point in first image}} \;\rightarrow\; \underbrace{\mathbf{l}'}_{\text{epipolar line in second image}}
```

![Mapping from a point x to the epipolar line l'](images/p1-map-x-to-line.png)

- the map only depends on the cameras P, P′ (not on structure)
- it will be shown that the map is **linear** and can be written as $`\mathbf{l}' = \mathtt{F}\mathbf{x}`$ where $`\mathtt{F}`$ is a $`3\times3`$ matrix called the **fundamental matrix**

For corresponding points $`\mathbf{x}`$ and $`\mathbf{x}'`$,

```math
\mathbf{x}'^\top \mathtt{F}\mathbf{x} = 0
```

## Fundamental matrix – sketch derivation

![Point transfer via the plane π, and the epipolar line l'](images/p1-f-derivation.png)

**Step 1:** Point transfer via a plane $`\mathbf{x}' = \mathtt{H}_\pi \mathbf{x}`$

**Step 2:** Construct the epipolar line $`\mathbf{l}' = \mathbf{e}'\times\mathbf{x}' = [\mathbf{e}']_\times\mathbf{x}'`$

```math
\mathbf{l}' = [\mathbf{e}']_\times \mathtt{H}_\pi \mathbf{x} = \mathtt{F}\mathbf{x}
```

```math
\mathtt{F} = [\mathbf{e}']_\times \mathtt{H}_\pi
```

This shows that $`\mathtt{F}`$ is a $`3\times3`$ rank 2 matrix.

## The Fundamental matrix properties

```math
\mathbf{x}'^\top \mathtt{F}\,\mathbf{x} = 0 \qquad\qquad \mathbf{l}' = \mathtt{F}\,\mathbf{x}
```

- $`\mathtt{F}`$ is a $`3\times3`$ rank 2 homogeneous matrix
- $`\mathtt{F}^\top\mathbf{e}' = \mathbf{0}`$
- It has 7 degrees of freedom
- Compute from 7 (or more) image point correspondences
- Compute from camera matrices:
  If $`\mathtt{P} = [\mathtt{I} \mid \mathbf{0}]`$ and $`\mathtt{P}' = [\mathtt{M} \mid \mathbf{m}]`$, then $`\mathtt{F} = [\mathbf{m}]_\times\mathtt{M}`$

<!-- reading-navigation -->
[← Previous · Finding Lane Lines on the Road (optional)](finding-lane-lines-on-the-road.md) · [Contents](README.md) · [Next · Multiple View Geometry — Part 2: Reconstruction and Estimation →](part2-reconstruction-and-estimation.md)
<!-- /reading-navigation -->
