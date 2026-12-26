# Detection heads: dense CNNs and DETR-style decoders

<!-- trainee-navigation -->
[← Previous — Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Next → — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Can 64 predictions cover 90 cars?** Imagine that every prediction has perfect coordinates and a correct label. Under one-to-one matching each box can earn at most one true positive. Start by working out what this ideal detector still misses.

Companion lab: [Oriented detection](../../labs/research/04-oriented-detection.md).

Two trucks sit on a road. A classification head can answer “truck present.” A detector must return two separate boxes with scores. The head needs features that retain where things are, plus a training rule that decides which predictions should learn from which objects.

For worked anchor-assignment and query-ceiling diagnostics, see [Deep learning intuition: find the bottleneck](dl-intuition.md).

<details>
<summary>Jump to a concept</summary>

- [Dense detection turns four distances at a grid point into a box](#dense-detection)

- [DETR: let queries ask for objects](#set-detection)

- [DETR assigns credit jointly across all objects](#set-prediction-with-detr)

- [Distinct output slots put a ceiling on recall](#worked-dl-detection-head)

- [Trace a missed truck from features through assignment to filtering](#trace-a-small-object)

</details>

<a name="dense-detection"></a>

## Dense detection turns four distances at a grid point into a box

![From reference x 40, y 32 move 8 left and 4 up to 32,28 or 12 right and 6 down to 52,38.](assets/dense-distances.svg)

Image y increases downward. The distances are measured in image pixels here. Multiplying by the stride again would enlarge the box.

Start with a CNN map of shape B × D × H × W. Each location represents a neighborhood in the image. A dense head applies small convolutional branches across that map to predict class scores and box geometry at each location. In a simplified anchor-free design, each location predicts left, top, right and bottom distances from a reference point. For a reference point at image coordinates (40, 32), distances (8, 4, 12, 6) decode to corners (32, 28) and (52, 38). Check whether your distances are in grid units or image pixels.

<details>
<summary>Keep the reference in pixels. What if the distances are (1, 0.5, 1.5, 0.75) in stride-eight cells?</summary>

Multiply only the distances by eight. The decoded corners are still (32, 28) and (52, 38). The reference is already in pixels, so scaling it would move the entire box.

</details>

Anchor-based heads instead predict offsets from predefined boxes. A feature pyramid gives the head grids at several strides, so small objects have more possible prediction sites on finer maps. During training a rule assigns locations or anchors to targets. Several locations can legitimately learn about the same object, so typical dense inference filters overlapping detections with non-maximum suppression (NMS). A two-stage CNN detector such as Faster R-CNN first makes proposals, then pools features in each proposal and predicts its class and box refinement.

<a name="set-detection"></a>

## DETR: let queries ask for objects

Original DETR starts with a CNN feature map, projects and flattens it into spatial tokens, and supplies position information. A Transformer encoder contextualizes those image features. The decoder keeps a fixed number of object slots. Learned object-query embeddings distinguish those slots, and cross-attention lets each slot read spatial image features. Decoder self-attention lets slots exchange information. The resulting vector for each slot goes through two small heads, one for raw class scores (logits), including a no-object class for slots that represent no detection, and one for normalized box coordinates.

Try a 10 × 12 image grid and three slots. Each decoder cross-attention head makes a 3 × 120 score matrix. Each self-attention head over the slots makes a 3 × 3 matrix. The class head returns three rows, even for an empty road. An empty road should make all three favor no-object. A slot has no permanent assignment to a particular truck. One-to-one training helps the original DETR omit NMS at inference, though duplicates can still occur.

[![A CNN feature map feeds a Transformer encoder and decoder. Colored object queries become class-and-box or no-object outputs.](assets/paper-figures/detr-fig2.webp)](assets/paper-figures/detr-fig2.webp)

Original figure from [Carion et al., End-to-End Object Detection with Transformers (2020), Fig. 2](https://arxiv.org/abs/2005.12872). Open the image for full size.

<details>
<summary>Read the figure</summary>

Follow one colored object query from the bottom of the decoder to its prediction head. Where does the image enter, and what happens to an unused slot?

<details>
<summary>Show answer</summary>

The image enters through the CNN and encoder on the left. The decoder reads that spatial memory. A slot can predict no object, as shown for two of the slots in the diagram.

</details>

</details>

<a name="set-prediction-with-detr"></a>

## DETR assigns credit jointly across all objects

### Decide who gets credit for one object

An image contains one truck. A detector produces two nearly identical boxes over it and a third over empty road. If you trained all three predictions independently, both overlapping boxes could learn to say truck and leave duplication to a cleanup step.

DETR-style training uses one-to-one matching between predictions and labeled objects. For this image, a training cost compares each prediction with the truck using class and box terms. The best assignment pairs one prediction with the truck. The other predictions receive a no-object target. With several trucks, matching chooses assignments jointly so each prediction and labeled object can be used at most once.

This pairing is part of training. At inference there are no labeled boxes to assign, so you inspect the predicted classes, boxes and scores directly. If the label set missed a real truck, a good prediction on that truck can be treated as unmatched in training. For labels generated by another model (pseudo-labels), inspect those misses before interpreting unmatched predictions as ordinary background.

### What if both cars want the same query?

Two queries, A and B, compete for two cars. Lower costs mean better matches. A costs 1 for car 1 and 2 for car 2. B costs 2 for car 1 and 9 for car 2. Give A its favorite and you pay 1 + 9 = 10. Switch the assignments and you pay 2 + 2 = 4. A locally worse choice can improve the whole set.

| Query | Car 1 | Car 2 |
| --- | --- | --- |
| A | 1 | **2 ✓** |
| B | **2 ✓** | 9 |

The Hungarian algorithm solves this assignment problem. These are illustrative combined costs. In an actual run inspect the relative scales of the class, coordinate and overlap terms. An oversized coordinate penalty can change which query learns a class.

### Two objects and three predictions

Can a third slot change who wins? The new slot can take either car, but each car can still receive credit only once. This is a bipartite matching problem with predictions on one side and labels on the other.

Reuse the earlier costs and add a third candidate that costs 8 for either car. Cover row A with a finger. Which car would you trust B to find?

![Two cars compete for three predictions. The minimum total cost is four. Query C has no match.](assets/three-queries.svg)

Each numbered column needs one match. Each row can win at most once. Taking the cheapest cell first would leave car 2 with a choice between 9 and 8. The green pair costs only 4 in total.

Contrast this with a detector trained on dense locations. Several neighbouring locations may receive positive supervision for one object, with duplicate removal later during inference. The training assignment and the inference duplicate policy are therefore connected design choices. Inspect both before attributing a difference in crowded scenes to the backbone or class head.

Can you make C win without changing A or B?

<details>
<summary>Change C’s cost for car 2 from 8 to 1. What happens to B?</summary>

A takes car 1 and C takes car 2 for a total cost of 2. B now gets the no-object target. At inference, none of these label-based costs is available.

</details>

In tiled images, check the output limit per tile and inspect whether misses occur before or after merging across tiles.

### Self-check

A training image has two objects and three candidate slots. Under a one-to-one assignment covering both objects, how many slots are unmatched?

- A. 1

- B. 0

- C. 3

- D. 2

<details>
<summary>Show answer and explanation</summary>

**A. 1**

Two distinct slots can match the two labels. The remaining slot receives the unmatched or no-object training treatment.

</details>

### What changes across DETR variants?

| Family | How image features reach the queries | Why the change matters |
| --- | --- | --- |
| Original DETR | Full attention over flattened spatial CNN features | Introduces set prediction and learned query slots; fine grids are expensive |
| Deformable DETR | Samples a small set of learned offsets around reference points across feature levels | Makes multi-scale access practical and improves convergence and small-object performance in the paper |
| Detection DINO | Builds on deformable detection with box-related queries and refinement | Denoising training and improved query initialization strengthen the detector; this is a different model family from the self-supervised DINO encoder |

A DETR-style decoder can also read spatial ViT features. Remove special tokens before rebuilding a spatial grid, keep its dimensions and positional information, and project the channel width if the decoder expects another width. A dense convolutional head can also read a map built from ViT patch tokens. Backbone choice and head choice are separate decisions.

<a name="worked-dl-detection-head"></a>

## Distinct output slots put a ceiling on recall

Let G count ground-truth objects and Q count available boxes. True positives cannot exceed either count, so the largest possible recall for G > 0 is min(G, Q) / G. Count the boxes after any output cap as well as before it.

![64 slots (%) · 128 slots (%) — 32 cars → 100, 100 / 64 cars → 100, 100 / 90 cars → 71.11, 100 / 128 cars → 50, 100](assets/probe-detection-head.svg)

At 90 cars, 64 slots leave at least 26 cars unmatched. The upper bound is 71.1% recall. Raising a downstream cap above 64 adds no slots.

```python
objects = [32, 64, 90, 128]
rows = [(100*min(64, g)/g, 100*min(128, g)/g)
        for g in objects]
assert rows[-1] == (50, 100)
print(rows)
```

Suppose the decoder has 128 slots but the service returns only its top 50 boxes on that same tile. Even perfect ranking gives at most 50/90 ≈ 55.6% recall. If two returned boxes land on the same car and the other 48 are all correct and distinct, only 49 objects get credit. Compare distinct matches before and after each cutoff. The earlier 71.1% bound describes a different configuration.

<a name="trace-a-small-object"></a>

## Trace a missed truck from features through assignment to filtering

Start with the input resize and the ground-truth coordinates. A tiny truck may be represented by only a fraction of a patch or a few cells after resizing. Compare fine and coarse features. Then inspect candidate boxes or query predictions *before* thresholding, and map them back to the input image to check the coordinate transform. This separates failures in features, prediction, score filtering and post-processing. For rotated boxes, also track the angle convention and the geometry used in matching and evaluation.

### Self-check

Do you need a ViT backbone to use a DETR-style head? Where is the Transformer in the original DETR?

<details>
<summary>Show answer and explanation</summary>

Original DETR extracts image features with a CNN and then uses a Transformer encoder and decoder to process those features and produce object-slot representations. The class and box predictions are small heads on the slot vectors.

</details>

Primary sources: [DETR](https://arxiv.org/abs/2005.12872), [Deformable DETR](https://arxiv.org/abs/2010.04159) and [Detection DINO](https://arxiv.org/abs/2203.03605). See the [detection and segmentation survey](dl-detection.md) for the wider architecture families.

<!-- trainee-navigation -->
[← Previous — Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Next → — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md)
<!-- /trainee-navigation -->
