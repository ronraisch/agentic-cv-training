# Depth maps and optional camera pose

<!-- trainee-navigation -->
[← Previous — Autoencoders, VAEs, GANs and diffusion](dl-generative.md) · [Next → — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The same one-pixel mistake. Which wall moves farther?

![A near stereo pair shifts by 20 pixels and a far pair by 5. Each disparity measurement may be off by one pixel.](assets/openings/dl-3d.svg)

A one-pixel error changes one measurement from 20 to 19 and the other from 5 to 4. Depth is proportional to 1/disparity.

<details>
<summary>Check your prediction</summary>

Depth is proportional to one divided by disparity. Moving from 20 to 19 barely changes the fraction. Moving from 5 to 4 changes depth by a quarter. The far wall pays the bigger price.

</details>

![A one-pixel error from 5 to 4 changes depth by 5 m. From 20 to 19 it changes depth by only 0.26 m.](assets/disparity.svg)

A one-pixel error from 5 to 4 changes depth by 5 m. From 20 to 19 it changes depth by only 0.26 m.

<details>
<summary>Jump to a concept</summary>

- [Geometry before architecture](#geometry-before-architecture)

- [Depth and ambiguity](#depth-and-ambiguity)

- [Optional camera pose](#camera-pose)

</details>

<a name="geometry-before-architecture"></a>

## What is depth?

Two stereo matches are each wrong by one pixel. One puts a nearby wall a few centimetres away from its true position. The other moves a distant building by metres.

Imagine a road behind a fence. A depth map gives one value per visible pixel. A relative map may correctly place the fence closer without telling us how many meters separate them.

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

<a name="camera-pose"></a>

## Optional · What is camera pose?

Pose describes where the camera is and which way it points relative to a reference frame. A camera can rotate without moving its center. That can shift the image without giving us a stereo baseline.

## Checking depth estimates

Compare predictions with independent distance measurements. Check near and distant surfaces separately and inspect object edges, where one view may be occluded. Report metric errors only when scale is known.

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
[← Previous — Autoencoders, VAEs, GANs and diffusion](dl-generative.md) · [Next → — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)
<!-- /trainee-navigation -->
