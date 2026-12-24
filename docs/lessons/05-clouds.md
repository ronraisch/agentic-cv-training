# Cloud segmentation as an operational decision

<!-- trainee-navigation -->
[← Previous — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md) · [Next → — Cloud segmentation research project](../../labs/research/04-clouds.md)
<!-- /trainee-navigation -->

[Deep syllabus](../syllabi/deep.md) · [Cloud segmentation research project](../../labs/research/04-clouds.md)

This companion is optional if you can already explain how a cloud prediction changes a detector decision. The project includes a proposal, team review and one baseline run.

## Would you skip a tile that’s 90% cloudy?

Both tiles below contain 18 cloudy cells out of 20. Assume the masks are perfect. A detector could still find two objects in the clear corner of B. A rule that skips both tiles has just lost two detections without making a single segmentation error.

![Two 5 by 4 grids with identical shaded cloud cells and two orange targets in the clear corner of B](../reading/assets/cv-cloud-pocket.svg)

Blue cells block the view in this constructed example. The orange dots show why the location of usable evidence matters. A skipped tile is **unobserved**. Returning an empty list of detections as if we examined it could mislead the next service.

Start with the product question in the [assignment](../../labs/research/04-clouds.md). Ask your mentor what should count as cloud for this detector. Bring actual examples of thick cloud, thin cloud, shadows, haze, snow and missing data. Decide which labels mean unusable, usable or uncertain. Thin cloud might obscure a small vehicle while leaving a runway visible. The decision depends on the task.

## Count every segmentation call, including the clear tiles

Imagine a serial pipeline. Running the detector costs 40 ms per tile and predicting a cloud mask costs 6 ms. We always pay for the mask. We save 40 ms only when a whole detector call disappears. These are teaching numbers, independent of hardware measurements.

| Calls skipped | Total time | Net saved |
|---|---:|---:|
| Detector alone | 4,000 ms | 0 ms |
| 10 | 600 + 3,600 ms | −200 ms |
| 25 | 600 + 3,000 ms | 400 ms |

Each row covers 100 tiles. The added 600 ms covers all 100 segmentation calls.

![The masks cost 600 ms for 100 tiles. Skipping 25 saves 1,000 ms of detection, or 400 ms net.](../reading/assets/cloud-cost.svg)

If s is the fraction skipped, the average saving per tile is 40s − 6. You break even at 6/40 = 15%. Coloring cloudy pixels black in a full-sized tensor may save no detector work at all. On a batched service, time the full pipeline including data movement, partially filled batches and retries.

## A 10% time saving can cost five recall points

Suppose 100 labeled objects are visible. The ungated detector finds 80. Five of those detections fall in the 25 tiles we skipped. Assume the retained predictions are unchanged. Recall drops from 80/100 to 75/100. The fraction of previous true positives lost is 5/80 = 6.25%. The denominators answer different questions.

```python
def compare(skipped, lost):
    # One hundred tiles and one hundred labeled objects in this example.
    baseline_ms = 100 * 40
    gated_ms = 100 * 6 + (100 - skipped) * 40
    return baseline_ms - gated_ms, (80 - lost) / 100

assert compare(10, 0) == (-200, 0.80)
assert compare(15, 0) == (0, 0.80)
assert compare(25, 5) == (400, 0.75)
```

**Try a different policy.** Send ten of those 25 skipped tiles back to the detector because they have clear corners. Recover all five detections. What did the extra protection cost?

<details>
<summary>Check the trade-off</summary>

You paid another 400 ms and returned to break-even. To save time as well, the mask must get cheaper, the detector more expensive, or the policy must recover the detections by restoring fewer than ten tiles.

</details>

## Design a benchmark that can reveal the hidden loss

Separate two thresholds. First call a pixel cloudy if its score reaches 0.6. Then skip a tile if at least 90% of its valid pixels are cloudy. These are example settings. Imagine 17 of 20 pixels already count as cloudy and the next score is 0.59. Lowering the first threshold to 0.58 can now cancel an entire detector call. What if two pixels are missing?

<details>
<summary>Check the denominator before skipping</summary>

If the two missing pixels were among the three clear ones, the original 17/20 becomes 17/18, or about 94%. The scene did not get cloudier. Decide how to handle missing data and when to send uncertain tiles for inspection. A tile with no valid pixels has undefined coverage.

</details>

Measure pixel precision and recall across thresholds. A false cloud prediction can hide usable ground. A missed cloud can waste computation. Inspect boundaries and show the original, label and prediction together. Repeat by sensor, coverage and acquisition conditions. For object recall, run both policies on the same labeled scenes. Keep objects in skipped tiles in the denominator and match predictions after merging any overlapping tiles. A pixel benchmark alone cannot estimate object recall. If you lack object annotations, label that effect unmeasured.

Record whether the model emits a probability map or a binary mask and how it becomes a tile decision. Compare processing uncertain tiles, expanding the mask to protect against missed cloud and falling back to the full detector. Expanding the mask can swallow the clear corner. Save the skip reason, acquisition time and model and mask revisions.

Compare sensors, geographic coverage, label protocols, available bands and ground sample distance, the ground length represented by a pixel. A model relying on infrared needs a different plan if the service provides only RGB. Keep all overlapping tiles and related acquisitions together when splitting. A new sensor deserves a separate check for domain shift.

## Present a proposal the team can disprove

Read relevant papers and inspect a real subset before review. Bring mask overlays and a tile-coverage histogram. Compare a published baseline with two plausible alternatives, such as a frozen encoder with a light segmentation head and an encoder–decoder tuned end to end. Justify the choice using your data and budget.

Explain sampling, augmentation, class imbalance and loss. Show which mask IDs are ignored, how resizing preserves labels and which valid pixels contribute to the average loss. Check an overlay and overfit a tiny subset before a larger run. Keep results already observed separate from planned plots.

A testable hypothesis might be that a conservative rule saves detector time on held-out scenes while staying inside an agreed recall budget. Name the data and compute required, the result that would change your recommendation and the fallback if the hypothesis fails. After review, record revisions, run the agreed published baseline and present the errors. The goal is one reproducible comparison. Building the entire operational cloud system falls outside this assignment.

<!-- trainee-navigation -->
[← Previous — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md) · [Next → — Cloud segmentation research project](../../labs/research/04-clouds.md)
<!-- /trainee-navigation -->
