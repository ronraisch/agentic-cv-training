# Segmentation heads: feature grids, skip connections and mask queries

<!-- trainee-navigation -->
[← Previous — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Next → — Deep learning intuition: find the bottleneck](dl-intuition.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**How much can a one-pixel shift cost?** A narrow cloud filament and a broad cloud bank have the same boundary error. The overlap scores tell very different stories. Before changing the loss, measure how wide the missed structures are.

A cloud mask should follow the boundary of a cloud. A scene-level embedding can say clouds are present. To draw the boundary, the head needs a feature grid that preserves which parts of the image contributed the evidence. Segmentation architectures differ in how they recover spatial detail and in what they predict at each location.

For the distinction between grid stride and receptive field, see [Feature maps: what the backbone keeps](dl-feature-maps.md).

<details>
<summary>Jump to a concept</summary>

- [Decide what a mask means](#choose-the-output)

- [One lost column matters most on thin masks](#worked-dl-segmentation-head)

- [CNN skip connections bring fine detail back to the prediction grid](#cnn-segmentation)

- [ViT: keep the patch grid](#vit-segmentation)

- [One mask query scores every pixel by a dot product](#query-segmentation)

</details>

<a name="choose-the-output"></a>

## Decide what a mask means

How does semantic segmentation differ from instance segmentation? Two touching cars can share one semantic region. An instance model gives each car its own mask.

For clouds, start by asking whether the consumer needs the outline of each cloud or just a cloudy/clear decision per pixel. A semantic mask can answer the second question with one category per pixel. A panoptic map assigns categories throughout the image and also keeps identities for countable objects.

<a name="worked-dl-segmentation-head"></a>

## One lost column matters most on thin masks

Shift a solid strip of width w right by one pixel. The common width is w − 1 and the union spans w + 1. Both areas contain the same height factor, so intersection over union simplifies to (w − 1)/(w + 1).

![Mask IoU (%) — 1 px → 0 / 2 px → 33.33 / 4 px → 60 / 9 px → 80 / 19 px → 90](assets/probe-segmentation-head.svg)

A one-pixel-wide filament has zero overlap after the shift. A 19-pixel strip retains 90%. Both predictions moved exactly one pixel.

Keep the shift fixed and widen the strip. Count the unmatched columns.

```python
rows = []
for w in [1, 2, 4, 9, 19]:
    truth = set(range(w))
    pred = set(range(1, w+1))
    iou = len(truth & pred) / len(truth | pred)
    assert iou == (w-1)/(w+1)
    rows.append((100*iou,))
print(rows)
```

Overlay predictions on the original pixel grid. If every boundary moves in the same direction, check the resize convention and crop origin. If only narrow structures disappear, inspect the spatial resolution feeding the head.

<a name="cnn-segmentation"></a>

## CNN skip connections bring fine detail back to the prediction grid

A CNN encoder trades spatial resolution for increasingly contextual features. A 256 × 256 image can produce a 16 × 16 deep map. The map might tell you which broad area is cloudy, but upsampling its predictions alone makes a smooth boundary from coarse evidence. A U-Net-style decoder upsamples the deep map and combines it with earlier, finer encoder features at matching resolutions. These skip connections let high-level context decide what to look for while finer features help locate edges.

A final 1 × 1 convolution can produce one raw class score (logit) per class at each decoded location. For mutually exclusive labels, train with pixelwise cross-entropy on valid pixels and read the strongest class at each pixel. For a binary cloud mask, train one logit per pixel with binary cross-entropy. A probability threshold of 0.5 corresponds to a raw logit of zero.

Imagine the label IDs are 0 for clear, 1 for cloud and 2 for shadow. Resize across a clear–shadow boundary.

<details>
<summary>What goes wrong if you average the two IDs halfway across?</summary>

You invent a cloud. Nearest-neighbor sampling preserves class IDs, though it can still lose thin regions. For model output you can interpolate the continuous score for each class first and choose the winner on the destination grid.

</details>

[![U-Net with a contracting path, expansive path and horizontal skip connections.](assets/paper-figures/unet-fig1.webp)](assets/paper-figures/unet-fig1.webp)

Original figure from [Ronneberger et al., U-Net (2015), Fig. 1](https://arxiv.org/abs/1505.04597). Open the image for full size.

<details>
<summary>Read the figure</summary>

Follow a long gray arrow and then follow the route through the bottom of the U. What does the gray route let the decoder recover?

<details>
<summary>Show answer</summary>

The horizontal skip brings finer spatial features to the decoder. The long route contributes the deeper representation. This original U-Net crops the skip feature maps to align them with the decoder maps.

</details>

</details>

<a name="vit-segmentation"></a>

## ViT: keep the patch grid

A ViT-B/16 at 256 × 256 returns 256 patch vectors, plus any model-specific special tokens. Strip the special tokens, then reshape the remaining vectors to a 16 × 16 feature grid in patch order. A simple semantic head predicts class logits for each patch and upsamples them. More capable heads fuse features across layers or scales and decode at finer resolution. If all you cached was the class token, reshaping it cannot recover a patch map. If your map is too coarse, inspect whether finer features survive earlier in the model or in an additional image branch.

<a name="query-segmentation"></a>

## One mask query scores every pixel by a dot product

Pick a region vector (2, −1). A pixel with features (1, 0) scores 2. Its neighbor (0, 1) scores −1. Passing these logits through the sigmoid, 1 / (1 + exp(−score)), gives roughly 0.88 and 0.27. At a threshold of 0.5 the mask includes only the first pixel. A second query with reversed signs would swap their membership without changing either pixel feature.

![Changing the pixel from (1, 0) to (0, 1) changes its logit from 2 to minus 1 while the mask vector stays fixed.](assets/mask-products.svg)

Raise the threshold to 0.9. Both pixels drop out even though the ordering and the features stay the same.

In a Mask2Former-style design, a pixel decoder makes a feature vector at each spatial location. A Transformer decoder produces a vector for each candidate region. A projection maps the region vector to a mask embedding. Compare it with each pixel feature using a dot product to obtain a mask logit at each location. A separate class head says what the mask represents. With mask embedding *q* and pixel embedding *p* at location (i, j), the logit is

```math
\ell_{ij}=q^\top p_{ij}
```

For example, a mask embedding (2, −1) gives a logit of 1.8 against a pixel feature (1, 0.2) and −0.8 against (0.1, 1). The two locations receive different mask scores from the same query. Real models use more dimensions and many queries. During training, predictions are matched to labeled regions. Mask2Former also uses the current mask prediction to restrict where a query can read image features in later masked cross-attention. The class and mask predictions can be assembled differently for semantic, instance and panoptic output.

The masks are spatial even though the query is one vector, because the calculation still has a different pixel embedding at every location. As with DETR, a CNN backbone and a Transformer decoder can belong to the same model.

[![Mask2Former overview with pixel decoder, query decoder, class and mask predictions and a masked-attention block.](assets/paper-figures/mask2former-fig2.webp)](assets/paper-figures/mask2former-fig2.webp)

Original figure from [Cheng et al., Masked-attention Mask Transformer (2022), Fig. 2](https://arxiv.org/abs/2112.01527). Open the image for full size.

<details>
<summary>Read the figure</summary>

Find the class and mask branches at left. Now find the mask feeding back into masked attention at right. What does the feedback control?

<details>
<summary>Show answer</summary>

A predicted foreground mask restricts which image positions the query can read in a subsequent cross-attention operation. The pixel decoder still supplies spatial features used to build the masks.

</details>

</details>

### Self-check

Why can a single mask-query embedding produce a detailed boundary, while the class token alone gives a poor basis for a dense mask?

<details>
<summary>Show answer and explanation</summary>

The mask query is compared with a spatial grid of distinct pixel features. Its scores can change at each location. A class token alone has no explicit spatial feature grid to compare against.

</details>

Primary sources: [U-Net](https://arxiv.org/abs/1505.04597) and [Mask2Former](https://arxiv.org/abs/2112.01527).

<!-- trainee-navigation -->
[← Previous — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Next → — Deep learning intuition: find the bottleneck](dl-intuition.md)
<!-- /trainee-navigation -->
