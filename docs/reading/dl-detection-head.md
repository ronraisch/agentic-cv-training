# Detection heads: dense CNNs and DETR-style decoders

<!-- trainee-navigation -->
[← Previous — Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Next → — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Who owns the truck parked on a grid line?

![One truck straddles two adjacent grid cells. Both candidate locations A and B have evidence for the same object.](assets/openings/dl-detection-head.svg)

Suppose both locations predict the same truck. Should training reward both of them?

<details>
<summary>Check your prediction</summary>

Both cells can see it. A matching rule tells them which predictions get credit in training. At inference, two high scores could mean a duplicate or two vehicles parked very closely. You need the coordinates to tell.

</details>

Companion lab: [Oriented detection](../../labs/research/04-oriented-detection.md).

For worked anchor-assignment and query-ceiling diagnostics, see [Deep learning intuition: find the bottleneck](dl-intuition.md).

<details>
<summary>Jump to a concept</summary>

- [CNN detection: let many locations propose boxes](#dense-detection)

- [DETR: let queries ask for objects](#set-detection)

- [Where did the small truck disappear?](#trace-a-small-object)

</details>

<a name="dense-detection"></a>

## CNN detection: let many locations propose boxes

A dense head produces class scores and box coordinates at many positions. Anchor-based heads adjust reference boxes. Anchor-free heads might predict distances to four sides. A matching rule assigns positives. At inference, non-maximum suppression can discard lower-scoring boxes that overlap a stronger one too much.

On an 80 × 80 grid, three anchors per location give 19,200 candidates. A head that predicts four offsets, one objectness logit and C class scores per anchor has 3(5 + C) output channels in that design. Other heads omit explicit objectness. Inspect the actual decoder before multiplying scores.

An anchor-free location at (12, 10) predicting distances left 3, top 2, right 5 and bottom 6 gives corners (9, 8) and (17, 16) in matching units. If distances are in grid cells, apply the stride before evaluating overlap. Undo padding and scaling once.

<a name="set-detection"></a>

## DETR: let queries ask for objects

In DETR a fixed number of learned queries each proposes a class and box. During training, one-to-one matching chooses distinct predictions for the labelled objects using classification and geometric costs. Unmatched queries learn the no-object class. During inference there are no labels to match against.

Original DETR flattens a projected CNN feature map into spatial tokens with position information. Decoder queries read this memory and predict classes including no-object and normalized boxes. During training a global minimum-cost assignment compares class evidence, coordinate distance and generalized IoU. Generalized IoU adds a penalty for unused area in the smallest enclosing box, giving a signal even for disjoint boxes.

Take two objects and three candidate slots. Slot A costs 1 and 2 for the two objects, B costs 2 and 10, C costs 9 and 9. Greedily giving A to the first object costs at least 10 overall. Assigning B to the first and A to the second costs 4. C learns no-object. The assignment is recomputed from predictions during training.

[![A CNN feature map feeds a Transformer encoder and decoder. Colored object queries become class-and-box or no-object outputs.](assets/paper-figures/detr-fig2.webp)](assets/paper-figures/detr-fig2.webp)

Original figure from [Carion et al., End-to-End Object Detection with Transformers (2020), Fig. 2](https://arxiv.org/abs/2005.12872). Open the image for full size.

**Read the figure**

Choose one coloured query and follow it to the output. How can it describe an image it has never seen during training?

<details>
<summary>Show answer</summary>

The learned query starts as a reusable parameter. Cross-attention mixes in features from this particular image, extracted by the CNN and encoder. The final query state predicts a box and a class. During training an unused slot gets the no-object target.

</details>

### What changes across DETR variants?

| Family | How image features reach the queries | Why the change matters |
| --- | --- | --- |
| Original DETR | Full attention over flattened spatial CNN features | Introduces set prediction and learned query slots; fine grids are expensive |
| Deformable DETR | Samples a small set of learned offsets around reference points across feature levels | Makes multi-scale access practical and improves convergence and small-object performance in the paper |
| Detection DINO | Builds on deformable detection with box-related queries and refinement | Denoising training and improved query initialization strengthen the detector; this is a different model family from the self-supervised DINO encoder |

Try replacing the CNN with a ViT. For a dense head, recover the rows and columns of patches after removing special tokens. For a DETR decoder, supply spatial memory and positions. Either head may need a projection to its expected channel width. This lets you vary the backbone while keeping the prediction rule fixed.

<a name="trace-a-small-object"></a>

## Where did the small truck disappear?

Take one missed truck. Check its size after resizing, count its positive assignments, then inspect decoded boxes before the score cutoff and after suppression. A good box removed by suppression calls for a different fix from a truck that never received supervision.

Shrink a 2,048-pixel tile to 512 pixels. An eight-pixel truck now spans two pixels. Check the resized image before tracing the model. If a candidate still covers it, inspect class rank, confidence cutoff, top-K truncation and suppression in order. If none covers it, compare finer feature levels and the training assignments. Save the highest-overlap candidate at each step so the explanation is reproducible.

To isolate non-maximum suppression (NMS), find the higher-scoring box that eliminated the truck and display both over the original pixels. If the boxes belong to different objects, sweep the overlap threshold on validation data and count the duplicate detections introduced by the change.

### Self-check

Do you need a ViT backbone to use a DETR-style head? Where is the Transformer in the original DETR?

<details>
<summary>Show answer and explanation</summary>

Original DETR extracts image features with a CNN and then uses a Transformer encoder and decoder to process those features and produce object-slot representations. The class and box predictions are small heads on the slot vectors.

</details>

Primary sources: [DETR](https://arxiv.org/abs/2005.12872), [Deformable DETR](https://arxiv.org/abs/2010.04159) and [Detection DINO](https://arxiv.org/abs/2203.03605). See the [detection and segmentation survey](dl-detection.md) for the wider architecture families.

**Try it yourself**

A decoder emits one box per query and has 64 queries. What is the best possible recall on 80 objects in one pass?

<details>
<summary>Check my reasoning</summary>

At most 64/80 = 80%, assuming one-to-one evaluation and no extra predictions.

</details>

<!-- trainee-navigation -->
[← Previous — Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Next → — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md)
<!-- /trainee-navigation -->
