# Depth maps and optional camera pose

<!-- trainee-navigation -->
[← Previous — Autoencoders, VAEs, GANs and diffusion](dl-generative.md) · [Next → — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Does a one-pixel error always cost the same number of metres?** A stereo matcher misses by one pixel at a fence and again on the distant road. The very same pixel residual can make the road unusable for measurement.

A camera records where a point appears in its image, and several points at different distances can appear in the same place. A second viewpoint can supply information about distance. To understand when it helps, start with the geometry of projecting a 3D point into each camera.

<details>
<summary>Jump to a concept</summary>

- [Geometry before architecture](#geometry-before-architecture)

- [A nearby small object can project like a distant large one](#depth-and-ambiguity)

- [How a small disparity error changes depth](#start-with-a-case)

- [Asymmetric distance errors](#worked-dl-3d)

- [Check the matches](#audit-depth)

- [Optional camera pose](#camera-pose)

</details>

<a name="geometry-before-architecture"></a>

## What is depth?

Imagine a road behind a fence. For this camera, depth Z measures distance along the viewing axis. A depth map stores an estimate at each valid pixel. A metric prediction of 10 metres should agree with an independent measurement in those units. A relative map may correctly place the fence closer without telling us how many meters separate them.

<a name="depth-and-ambiguity"></a>

## A nearby small object can project like a distant large one

With a pinhole camera, an upright object of height H at distance Z projects to height fH/Z when the object plane is parallel to the image. A one-metre marker at ten metres and a two-metre marker at twenty metres both occupy 60 pixels for f = 600 pixels. A second viewpoint gives us a measurement that depends on distance even when we don’t know the marker height.

### Move your head and watch the near object

Hold a finger in front of a far wall and alternate which eye is open. The finger appears to move more against the wall. Two cameras observe a similar effect. After aligning their images so matches lie on the same rows, the horizontal difference between two views of the same point is called disparity.

Take parallel, aligned cameras with the same focal length f and principal point. Put the right camera B metres to the right. Relative to the common principal point, a point at horizontal position X and depth Z projects to fX/Z on the left and f(X − B)/Z on the right. Subtract right from left. The unknown X cancels, leaving disparity d = fB/Z in pixels. Solve for depth by dividing fB by d. With a focal length of 600 pixels and camera separation of 0.2 meters, a point with disparity 12 pixels is 10 meters away. A disparity of 3 pixels gives 40 meters.

If the second match is off by one pixel, the 40-meter estimate can jump to 30 or 60 meters. The same one-pixel error matters less at larger disparities. This makes distant geometry sensitive to matching error, especially on repeated patterns or surfaces with little texture. Mark uncertain or unmatched regions when you show the result.

A monocular network, given just one view, can learn typical object sizes or camera heights. Those clues can fail on a new road. Suppose a model reports 5 and 20 where measured depths are 10 m and 40 m. It orders the points correctly. Multiplying by two even gives perfect agreement. But if you learned that factor from the test measurements, the score describes an aligned map. It cannot establish that the deployed model predicts metres unaided.

<a name="start-with-a-case"></a>

## How a small disparity error changes depth

For the next sketch, switch rigs. The same geometry gives $`Z=\frac{fB}{d}`$. With a focal length of 100 pixels and a one-metre baseline, a disparity of ten pixels corresponds to ten metres. A disparity of nine pixels corresponds to about 11.1 metres.

![One pixel of disparity can matter a lot. d=10 → Z=10 m; d=9 → Z≈11.1 m; Z=fB/d](assets/dl-3d-toy.svg)

The same one-pixel change matters much more at smaller disparities: changing two pixels to one changes the inferred depth from 50 to 100 metres. A visually small matching error can therefore become a large error in world coordinates.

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

<a name="worked-dl-3d"></a>

## The reciprocal turns symmetric pixel errors into asymmetric distances

Switch back from the 100-pixel example to the first rig. For the 600-pixel focal length and 0.2 m baseline above, depth in metres is 120 / d. Underestimating disparity by one adds 120 / (d − 1) − 120 / d = 120 / [d(d − 1)] metres. Overestimating it subtracts 120 / [d(d + 1)].

![Too far (m) · Too near (m) — d = 3 → 20, 10 / d = 4 → 10, 6 / d = 6 → 4, 2.857 / d = 12 → 0.9091, 0.7692](assets/probe-3d.svg)

At three pixels the point is 40 m away. The far estimate is 60 m and the near estimate is 30 m. Reporting a symmetric ±10 m interval would miss one endpoint.

Compare the two error bars at disparities 3 and 12. With a one-pixel error, 3 pixels gives 30 to 60 m. At 12 pixels the same calculation gives 120/13 to 120/11, about 9.23 to 10.91 m. In the interactive version, move the match and watch the interval shrink as disparity grows.

```python
rows = []
for d in [3, 4, 6, 12]:
    z = 120/d
    rows.append((120/(d-1)-z, z-120/(d+1)))
assert rows[0] == (20, 10)
print(rows)
```

At d = 1 the lower endpoint reaches zero disparity and there is no finite far bound. Flag the estimate as uncertain. Clipping the denominator silently invents a distance.

<a name="audit-depth"></a>

## Audit distance errors by range and reject unreliable correspondences

A fence repeats every eight pixels. The correct disparity is 12 pixels. Can an incorrect match eight pixels farther left in the right image still lie on the correct row?

<details>
<summary>Check the depth on the 600-pixel rig</summary>

Yes. The disparity becomes 20 pixels and gives a plausible 6 m instead of 10 m. Row alignment alone cannot select the right fence post.

</details>

Check independent points with known distances at several ranges. Include repeated texture, reflective surfaces, low parallax and occlusion edges where the other view may have no match. Compare errors by range and report how many points were rejected. A low error on the few easiest points can conceal an unusable map.

<a name="camera-pose"></a>

## Optional · What is camera pose?

Pose describes where the camera is and which way it points relative to a reference frame. A camera can rotate without moving its center. That can shift the image without giving us a stereo baseline.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_15.pdf](https://cs231n.stanford.edu/slides/2025/lecture_15.pdf)

</details>

<!-- trainee-navigation -->
[← Previous — Autoencoders, VAEs, GANs and diffusion](dl-generative.md) · [Next → — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)
<!-- /trainee-navigation -->
