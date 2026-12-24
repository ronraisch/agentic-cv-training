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

The cloud mask could be right on 99% of the pixels and still cost us the only truck. Take that clear corner to the first proposal meeting. Would the team skip this tile?

<a name="decide-what-counts-as-usable"></a>

## A cloudy tile can still contain a visible target

Draw the boundary you would accept on thick cloud, haze and thin cloud. Try a shadow, a snowfield and a sensor gap. A missing observation and a real white surface can produce similar numbers. Ask what the next system consumes. A probability lets it choose a threshold. A mask lets it keep the clear corner. A single skip decision discards everything.

Compare running detection on uncertain regions, expanding the cloud mask and falling back to the whole tile. Mark skipped areas as unobserved. Reporting zero trucks there would turn a compute decision into a claim about the world.

<a name="choose-a-fair-comparison"></a>

## Compare models using only channels available in service

Choose a baseline and two alternatives that could receive the service’s actual channels. An infrared band available only during evaluation would give one candidate a rather generous head start. Align sensor, geography, ground distance per pixel and labelling rules. Hold out complete acquisitions so neighbouring tiles cannot teach the model the test landscape.

For a small segmentation head or an encoder–decoder, sketch the resolution after each resize and label the layers you would train. Plan how to sample rare cases, transform each image with its mask, handle ignored pixels and divide the loss. Specify the overlays and tiny fitting test you would use before scaling up.

<a name="count-the-cost-of-skipping"></a>

## Skipping 30 of 100 tiles saves 100 ms after paying for masks

Draw a hundred boxes. Every box pays 2 ms for a cloud mask. Cross out thirty. Only the uncrossed boxes pay another 10 ms for detection.

```python
for skipped in [0, 20, 30]:
    cost = 100*2 + (100-skipped)*10
    print(skipped, cost, 1000-cost)
```

At twenty skipped tiles the savings are exactly zero. At thirty you save 100 ms in a serial estimate. In general the skipped fraction must exceed mask time divided by detector time. Batches and queues can move that break-even point. Include a real timing plan.

![A class mask says which pixels are cloudy. Object IDs answer another question.](../reading/assets/worked/dl-segmentation-head-0.svg)

Report clear pixels lost, missed clouds, boundary errors and unseen-sensor performance separately. To measure the change in truck recall, compare with and without skipping using independent object annotations. Without them the effect remains unknown. Log mask and model versions, skip reason and acquisition time.

Close the proposal with a result that would change your mind, the smallest experiment capable of producing it and the data and compute it needs. Stop at the proposal.

<!-- trainee-navigation -->
[← Previous — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md) · [Next → — Cloud segmentation research project](../../labs/research/04-clouds.md)
<!-- /trainee-navigation -->
