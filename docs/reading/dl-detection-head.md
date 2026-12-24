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

- [Distinct output slots put a ceiling on recall](#worked-dl-detection-head)

- [Trace a missed truck from features through assignment to filtering](#trace-a-small-object)

</details>

<a name="dense-detection"></a>

## Dense detection turns four distances at a grid point into a box

![From reference x 40, y 32 move 8 left and 4 up to 32,28 or 12 right and 6 down to 52,38.](assets/dense-distances.svg)

Image y increases downward. The distances are measured in image pixels here. Multiplying by the stride again would enlarge the box.

Start with a CNN map of shape B × D × H × W. Each location represents a neighborhood in the image. A dense head applies small convolutional branches across that map to predict class scores and box geometry at each location. In a simplified anchor-free design, each location predicts left, top, right and bottom distances from a reference point. For a reference point at image coordinates (40, 32), distances (8, 4, 12, 6) decode to corners (32, 28) and (52, 38). Real implementations define whether distances are in grid units or image pixels.

Anchor-based heads instead predict offsets from predefined boxes. A feature pyramid gives the head grids at several strides, so small objects have more possible prediction sites on finer maps. During training a rule assigns locations or anchors to targets. Several locations can legitimately learn about the same object, so typical dense inference filters overlapping detections with non-maximum suppression (NMS). A two-stage CNN detector such as Faster R-CNN first makes proposals, then pools features in each proposal and predicts its class and box refinement.

<a name="set-detection"></a>

## DETR: let queries ask for objects

Original DETR starts with a CNN feature map, projects and flattens it into spatial tokens, and supplies position information. A Transformer encoder contextualizes those image features. The decoder keeps a fixed number of object slots. Learned object-query embeddings distinguish those slots, and cross-attention lets each slot read spatial image features. Decoder self-attention lets slots exchange information. The resulting vector for each slot goes through two small heads, one for raw class scores (logits), including a no-object class for slots that represent no detection, and one for normalized box coordinates.

Take three prediction slots for two trucks. The training matcher considers the class and box costs for each slot–truck pair, and chooses a one-to-one assignment with the lowest total cost. Two slots receive object targets and the remaining slot learns no-object. When predicting on a new image there are no target boxes to match against. The model outputs its slot predictions and you read their class scores and boxes. The one-to-one training objective is what lets the original DETR omit NMS in its standard inference path.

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

At 90 cars, 64 slots permit 71.1% recall. Raising the cap cannot rescue an object if no feature ever represented it.

```python
objects = [32, 64, 90, 128]
rows = [(100*min(64, g)/g, 100*min(128, g)/g)
        for g in objects]
assert rows[-1] == (50, 100)
print(rows)
```

If two queries land on the same car, the second does not earn another match. Compare recall before and after deduplication, then inspect empty slots and duplicates. This helps diagnose the bottleneck. A low score threshold, duplicate predictions and a poor assignment can all change the number of usable slots.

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
