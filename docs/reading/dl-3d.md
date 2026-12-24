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

- [A depth map gives each pixel a distance or a relative order](#geometry-before-architecture)

- [The same image size can mean small and near or large and far](#depth-and-ambiguity)

- [Depth is inversely proportional to stereo disparity](#start-with-a-case)

- [Optional · Camera pose locates and orients the camera in the world](#camera-pose)

- [Check depth against independent measurements at several distances](#checking-depth-estimates)

</details>

<a name="geometry-before-architecture"></a>

## A depth map gives each pixel a distance or a relative order

Point at a fence, then at a wall through a gap. A depth map attaches a number to each visible pixel. Along the same viewing ray you might have both fence and wall, but a conventional depth map records the front surface. The hidden wall is still a mystery.

![A depth map separates the near fence from the distant wall even when they have the same colour.](assets/atlas/29-0.svg)

A relative map may correctly order fence and wall. A metric map also lets you ask whether there’s room for a three-metre van between them. Check whether the numbers measure distance along a ray or depth along the camera’s forward axis. They differ toward the edges.

<a name="depth-and-ambiguity"></a>

## The same image size can mean small and near or large and far

Hold a pencil upright, then move it twice as far away. Its image height roughly halves. Replace it with a pencil twice as long and you’ve undone the change. For a front-facing object of height H at depth Z, similar triangles give image height fH/Z, where f is focal length in pixels.

A second camera gives us a known length, the separation B between the cameras. Rectify the two images so corresponding points lie on the same row. Find a knot in the fence and subtract its right image column from its left. That horizontal shift is disparity d. Repeated fence posts make this a dangerous place to guess.

![The same knot lies at column 80 in the left image and 60 in the right. Search along the matching row and subtract the columns.](assets/worked/dl-3d-0.svg)

The same knot lies at column 80 in the left image and 60 in the right. Search along the matching row and subtract the columns.

The two projected columns are fX/Z and f(X − B)/Z for a point at horizontal coordinate X in the left camera frame. Subtraction removes X. The remaining shift is fB/Z.

<a name="start-with-a-case"></a>

## Depth is inversely proportional to stereo disparity

Rearrange to get $Z=\frac{fB}{d}$. Take fB = 100 pixel-metres. Before running the code, guess whether losing one pixel of disparity will matter more at the fence or at the far wall.

```python
for d in (20, 5):
    before, after = 100/d, 100/(d-1)
    print(d, before, round(after, 2), round(after-before, 2))
```

```text
20 5.0 5.26 0.26
5 20.0 25.0 5.0
```

The derivative −fB/d² gives the local rate in metres per pixel. At 20 it predicts about 0.25 m for a one-pixel decrease. At 5 it predicts 4 m, already quite different from the actual 5 m change. A whole pixel is a fifth of the small disparity. The tangent is a rough guide over that much of the curve. Reject invalid matches before dividing.

Try an intermediate distance on the same rig. How much does the estimated distance change when you measure nine pixels instead of ten?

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

## Optional · Camera pose locates and orients the camera in the world

Bolt the cameras to a van and turn a corner. The rig’s internal separation stays fixed. Its position and orientation in the street change together. Those two pieces make up its pose. To compare yesterday’s wall with today’s, express both in the same reference frame. Label whether the transformation takes world points into camera coordinates or the reverse.

| Van turns | Camera pair | World pose |
| --- | --- | --- |
| Before | 20 cm apart | north |
| After | 20 cm apart | east |

<a name="checking-depth-estimates"></a>

## Check depth against independent measurements at several distances

Measure a few distances independently of the stereo matches. Compare absolute errors in metres for near and far surfaces separately. Overlay the bad pixels on the image. A stripe along the fence may mark an occlusion where only one camera sees the wall. A regular jump by one fence post suggests a wrong match on the correct row. Count invalid pixels too. A system that refuses every distant point can look excellent on the remainder.

![Adding 0.1 m to two metres and two metres to twenty gives 5% and 10% relative error.](assets/atlas/29-4.svg)

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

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
