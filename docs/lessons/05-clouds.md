# Cloud segmentation as an operational decision

<!-- trainee-navigation -->
[← Previous — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md) · [Next → — Cloud segmentation research project](../../labs/research/04-clouds.md)
<!-- /trainee-navigation -->

## Would you skip this tile?

![Cloud covers most of a tile. A tiny yellow truck remains visible in a clear corner at lower right.](../reading/assets/openings/lesson-05.svg)

<details>
<summary>Check your prediction</summary>

A mostly cloudy tile can still contain the object you need. Compare the cost saved by skipping this tile with the price of losing that truck. A cloud label alone cannot tell you how often that happens.

</details>

Full theory and original course links: [Deep syllabus](../syllabi/deep.md).

Imagine skipping 30 of 100 tiles because a cloud model marks them unusable. One skipped tile contains the only visible truck. Would the person waiting for detections accept that trade?

## Decide what counts as usable

Draw examples of thick cloud, haze, thin cloud, shadow, snow and missing coverage. Decide whether the consumer needs a probability, a mask or one decision per tile. Mark skipped areas as unobserved. For partial coverage, compare processing the uncertain area, expanding the mask and falling back to full detection.

## Choose a fair comparison

Compare one baseline and two alternatives. Check channels, sensor, ground distance per pixel, geography and annotation policy. An RGB service cannot supply extra spectral bands. Hold out complete acquisitions so overlapping tiles stay together.

For a small segmentation head or encoder–decoder, explain which layers learn, how you sample rare cases and how augmentation moves masks with images. Define ignored labels, resizing and loss averaging. Before scaling up, overlay predictions and try fitting a few examples.

## Count the cost of skipping

If detection takes 10 ms per tile and segmentation takes 2 ms, the original run costs 1,000 ms. Processing all masks and 70 detector inputs costs 200 + 700 = 900 ms in a serial model. Measure the actual pipeline too.

Report clear areas hidden by mistake, missed clouds, boundary errors and performance on unseen sensors. Measure lost object recall using object annotations. Without them, leave that impact explicitly unknown. Save the reason for skipping, mask and model versions and acquisition time.

End the proposal with the smallest experiment that could overturn your recommendation. Specify the data and compute it needs and what result would change your decision. The assignment ends at the proposal.

<!-- trainee-navigation -->
[← Previous — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md) · [Next → — Cloud segmentation research project](../../labs/research/04-clouds.md)
<!-- /trainee-navigation -->
