# 3D vision, depth, reconstruction and learned scene representations

<!-- trainee-navigation -->
[← Previous — Autoencoders, VAEs, ELBO, GANs and diffusion](dl-generative.md) · [Next → — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Why is the far building so hard to place?

Two stereo matches are each wrong by one pixel. One puts a nearby wall a few centimetres away from its true position. The other moves a distant building by metres.

![A one-pixel error from 5 to 4 changes depth by 5 m. From 20 to 19 it changes depth by only 0.26 m.](assets/disparity.svg)

A one-pixel error from 5 to 4 changes depth by 5 m. From 20 to 19 it changes depth by only 0.26 m.

<details>
<summary>Jump to a concept</summary>

- [Geometry before architecture](#geometry-before-architecture)

- [Depth and ambiguity](#depth-and-ambiguity)

- [3D representations](#3d-representations)

- [Differentiable rendering and neural fields](#differentiable-rendering-and-neural-fields)

- [Data and evaluation](#data-and-evaluation)

- [Connection to airborne imagery](#connection-to-airborne-imagery)

</details>

## Geometry before architecture

A pixel specifies a ray through the camera centre. A second calibrated view supplies another ray. Triangulation estimates where the rays meet, or where they come closest when measurements are noisy.

Hold a finger in front of a distant wall and alternate eyes. The finger moves more against the background because its rays meet closer to you. In calibrated stereo the cameras supply the baseline and ray directions. With unknown camera poses, structure from motion estimates poses and sparse points from correspondences. Bundle adjustment jointly refines both by minimizing reprojection error. Multiview stereo then seeks denser surface coverage.

A reconstruction from ordinary uncalibrated-scale motion can have the right projections at many global scales. A measured distance, known baseline or trusted position information is needed to anchor metric scale.

### Self-check

A calibrated single image supplies the pixel location of a point. What does that location determine in the ideal camera model?

- A. Its unique distance from the camera

- B. Its depth without additional assumptions

- C. Its complete world coordinates

- D. A viewing ray along which the point could lie

<details>
<summary>Show answer and explanation</summary>

**D. A viewing ray along which the point could lie**

Several 3D points along the same ray project to the same pixel. Another observation or assumption is needed to determine distance.

</details>

## Depth and ambiguity

A single image can show a small nearby object and a large distant object at the same apparent size. A monocular model uses learned cues to prefer one explanation. Check how its scale relates to metres before measuring a building.

A vertical pole of height H at depth Z projects to approximately fH/Z pixels under a front-facing simplified model. Double both H and Z and the image height stays the same. A monocular network can exploit familiar sizes, shadows and perspective. Those cues can shift between scenes. Check whether the output represents depth, inverse depth or relative ordering before converting values into distances.

<a name="start-with-a-case"></a>

## How a small disparity error changes depth

Let focal length times baseline be 100 pixel-metres. At disparity 20 pixels the depth is 5 m. At 19 it is 5.26 m. At disparity 5 the depth is 20 m, but at 4 it jumps to 25 m. The same error has grown to five metres.

Differentiate $Z=\frac{fB}{d}$ with respect to d. The slope is −fB/d². Near disparity 20 with fB = 100, a small disparity error changes depth by roughly 0.25 m per pixel. Near disparity 5 the local sensitivity is 4 m per pixel. For a whole pixel the exact difference can be larger because the curve bends. Compare the derivative with the finite changes in the graph above. Low texture and occlusion also make the correspondence less reliable.

![One pixel of disparity can matter a lot. d=10 → Z=10 m; d=9 → Z≈11.1 m; Z=fB/d](assets/dl-3d-toy.svg)

### Self-check

For a rectified rig with fB = 100 metre-pixels, what depth corresponds to a disparity of 4 pixels?

- A. 4 metres

- B. 40 metres

- C. 10 metres

- D. 25 metres

<details>
<summary>Show answer and explanation</summary>

**D. 25 metres**

The depth is fB/d = 100/4 = 25 metres.

</details>

## 3D representations

A point cloud stores samples, a mesh connects vertices into surfaces and a voxel grid divides space into cells. Halving voxel width along all three axes multiplies dense storage by eight.

A point cloud samples a surface without specifying connections. A mesh connects vertices into faces. A voxel grid labels cells, while a signed distance field stores distance to a surface with opposite signs on its two sides. The zero level defines the boundary. A dense 512³ grid of float32 values takes 512 MiB before adding features.

A symmetric Chamfer-style distance averages nearest-point errors in both directions. One direction can miss absent surfaces. Even both directions depend on point density and can conceal poor topology. Evaluate completeness and accuracy at a stated physical tolerance.

## Differentiable rendering and neural fields

A differentiable renderer lets image errors change scene parameters through gradients. A neural radiance field predicts density and view-dependent colour along rays. Gaussian splatting projects and blends many spatial blobs to synthesize a view.

Sample a camera ray from front to back. For density σ over interval Δ, opacity is 1 − exp(−σΔ). Weight each colour by its opacity and the fraction of light transmitted through all earlier samples. If the first sample blocks 80%, a fully opaque second sample can contribute only the remaining 20%. A neural radiance field learns these densities and colours through image error.

Gaussian splatting instead projects spatial Gaussians with learned shape, colour and opacity and blends their footprints in depth order. Both approaches can reproduce appearances using geometry that is only approximately correct. Check unseen viewpoints and independent depth.

## Data and evaluation

Reserve cameras the model never saw. Compare rendered views there and measure depth against independent geometry where available. A convincing view can coexist with an incorrect surface.

Split by camera position and scene. A test photo taken centimetres from a training view is a weak test of extrapolation. Compare rendering errors on held-out views and geometry errors against independent measurements. State any scale or pose alignment performed before scoring. Fitting scale to test depths can hide a model’s inability to predict metric distance.

## Connection to airborne imagery

In aerial imagery, lay residuals over a height map. Large errors at building edges can indicate occlusion or parallax. Check coordinate frames and height references before blaming reconstruction.

Before declaring a roof extension between flights, inspect the direction of the camera shift and the local terrain. A road-plane warp can leave height-dependent displacement along the roof edge. Reproject a height estimate into both views, flag occluded surfaces and compare the remaining change with stable landmarks. Record the map projection, vertical reference and acquisition time used for each measurement.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_15.pdf](https://cs231n.stanford.edu/slides/2025/lecture_15.pdf)

</details>

**Try it yourself**

With the same camera pair, disparity halves. What happens to estimated depth?

<details>
<summary>Check my reasoning</summary>

It doubles because depth is inversely proportional to disparity.

</details>

<!-- trainee-navigation -->
[← Previous — Autoencoders, VAEs, ELBO, GANs and diffusion](dl-generative.md) · [Next → — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)
<!-- /trainee-navigation -->
