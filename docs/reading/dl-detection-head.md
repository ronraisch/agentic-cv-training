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

- [A CNN proposes boxes at many locations and suppresses duplicates](#dense-detection)

- [DETR matches each target to one query and trains spare queries on no object](#set-detection)

- [Resizing a tile can shrink an eight-pixel truck to two pixels](#trace-a-small-object)

</details>

<a name="dense-detection"></a>

## A CNN proposes boxes at many locations and suppresses duplicates

Draw a 64 × 64 tile. The truck covers x from 20 to 52 and y from 8 to 32. Your head can read a feature every 16 pixels. What could one of those features possibly output that would let us draw the truck again?

Take the location (40, 24). From there the left side is 20 pixels away, the top 16, the right 12 and the bottom 8. Store those four distances alongside a truck score. Subtract the first two and add the last two to recover the corners.

![Measure each side from the same sample point. The four distances recover a box 32 pixels wide and 24 high.](assets/worked/dl-detection-head-0.svg)

Measure each side from the same sample point. The four distances recover a box 32 pixels wide and 24 high.

```python
def decode(x, y, distances):
    left, top, right, bottom = distances
    return x-left, y-top, x+right, y+bottom

print(decode(40, 24, [20, 16, 12, 8]))
print(decode(24, 24, [4, 16, 28, 8]))
```

```text
(20, 8, 52, 32)
(20, 8, 52, 32)
```

This is one anchor-free encoding. Another cell can see the same truck. A training rule might select locations inside a central region. At inference you might receive several high-scoring copies. Non-maximum suppression (NMS) keeps a strong candidate and removes lower-scoring competitors above an overlap threshold. Check whether a discarded box covered a different truck.

An anchor-based head starts with reference boxes and predicts corrections to them. On an 80 × 80 grid with three anchors you have 19,200 candidates. If each emits four offsets, an objectness logit and C class scores, that particular design needs 3(5 + C) channels. Check whether your implementation actually predicts separate objectness and which units its offsets use.

<a name="set-detection"></a>

## DETR matches each target to one query and trains spare queries on no object

The Detection Transformer (DETR) treats an image as a collection of objects to find. A query is a learned vector that gathers information for one potential object. Revisit the crowded car park. What if predictions weren’t assigned to fixed cells at all? Original DETR projects a CNN map to a sequence of spatial vectors, keeps their positions and lets learned queries read from them. Each query eventually supplies a class and a normalized box. There can be far more slots than objects. How do you decide which prediction should learn which truck?

![Choose a different slot for each truck. The green pair costs four. Starting with the cheapest single entry would cost at least ten in total.](assets/worked/dl-detection-head-1.svg)

Choose a different slot for each truck. The green pair costs four. Starting with the cheapest single entry would cost at least ten in total.

Read each entry as the cost of a pairing. A costs one for the first truck and two for the second. Giving it the first leaves B or C to cover the second at a cost of at least nine. Instead give B the first and A the second. The total drops to four. The Hungarian algorithm finds such a minimum-cost assignment jointly. C gets the no-object class.

Class evidence, coordinate distance and generalized IoU can all contribute to matching. Generalized IoU penalizes empty space inside the smallest enclosing rectangle, providing a distinction even between disjoint boxes. Matched slots receive box supervision. At inference there is no answer key to match against.

In the figure follow the queries to the heads, then look at the table to compare ways of reading image features. A ViT can supply the memory too. Remove summary tokens, retain positions and project to the width the decoder expects. The same patch grid could feed a dense head.

[![A CNN feature map feeds a Transformer encoder and decoder. Colored object queries become class-and-box or no-object outputs.](assets/paper-figures/detr-fig2.webp)](assets/paper-figures/detr-fig2.webp)

Original figure from [Carion et al., End-to-End Object Detection with Transformers (2020), Fig. 2](https://arxiv.org/abs/2005.12872). Open the image for full size.

**Read the figure**

Choose one coloured query and follow it to the output. How can it describe an image it has never seen during training?

<details>
<summary>Show answer</summary>

The learned query starts as a reusable parameter. Cross-attention mixes in features from this particular image, extracted by the CNN and encoder. The final query state predicts a box and a class. During training an unused slot gets the no-object target.

</details>

| Family | How image features reach the queries | Why the change matters |
| --- | --- | --- |
| Original DETR | Full attention over flattened spatial CNN features | Introduces set prediction and learned query slots; fine grids are expensive |
| Deformable DETR | Samples a small set of learned offsets around reference points across feature levels | Makes multi-scale access practical and improves convergence and small-object performance in the paper |
| Detection DINO | Builds on deformable detection with box-related queries and refinement | Denoising training and improved query initialization strengthen the detector; this is a different model family from the self-supervised DINO encoder |

### Unmatched queries learn to predict no object

Deformable DETR samples a few locations around reference points across scales. Detection DINO adds training examples made from perturbed labels and boxes. Those extra queries disappear at inference. Don’t confuse this detector with the DINO image encoder in the self-supervision chapter.

The matching step happens during training. At inference there’s no labelled answer to pair with a slot. Read its class and box directly. One-to-one supervision encourages the other slots to leave this truck alone. Original DETR can therefore return a set without the usual suppression step. A crowded image can still run out of slots.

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

<a name="trace-a-small-object"></a>

## Resizing a tile can shrink an eight-pixel truck to two pixels

A truck eight pixels wide in a 2,048-pixel tile becomes two pixels wide at 512. Open the resized image. If you can barely see it there, try a larger crop before changing the head. If it survives, find the candidate with the highest overlap before filtering.

![The same truck spans eight native pixels and two resized pixels. Both grids use one square per pixel.](assets/atlas/24-2.svg)

Follow that candidate through decoding, the score cutoff, the top-K cap and suppression. A good box lost at the end needs a different experiment from a label that never produced a positive location. Overlay the surviving and rejected boxes. One truck on a line and two trucks in adjacent lanes can look dangerously similar in a list of scores.

### Self-check

Do you need a ViT backbone to use a DETR-style head? Where is the Transformer in the original DETR?

<details>
<summary>Show answer and explanation</summary>

Original DETR extracts image features with a CNN and then uses a Transformer encoder and decoder to process those features and produce object-slot representations. The class and box predictions are small heads on the slot vectors.

</details>

[DETR](https://arxiv.org/abs/2005.12872) · [Deformable DETR](https://arxiv.org/abs/2010.04159) · [Detection DINO](https://arxiv.org/abs/2203.03605) · [detection and segmentation survey](dl-detection.md)

**Try it yourself**

A decoder emits one box per query and has 64 queries. What is the best possible recall on 80 objects in one pass?

<details>
<summary>Check my reasoning</summary>

At most 64/80 = 80%, assuming one-to-one evaluation and no extra predictions.

</details>

<!-- trainee-navigation -->
[← Previous — Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Next → — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md)
<!-- /trainee-navigation -->
