# Segmentation heads: feature grids, skip connections and mask queries

<!-- trainee-navigation -->
[← Previous — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Next → — Deep learning intuition: find the bottleneck](dl-intuition.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Draw the shoreline one pixel at a time

Two clouds touch in the middle of a tile. A weather analyst wants the fraction obscured. A tracking system wants to know where each cloud went. Would you draw the same target for both?

For the distinction between grid stride and receptive field, see [Feature maps: what the backbone keeps](dl-feature-maps.md).

<details>
<summary>Jump to a concept</summary>

- [Decide what a mask means](#choose-the-output)

- [CNNs: bring fine detail back to the prediction grid](#cnn-segmentation)

- [ViT: keep the patch grid](#vit-segmentation)

- [Mask queries: one vector per candidate mask](#query-segmentation)

</details>

<a name="choose-the-output"></a>

## Decide what a mask means

Semantic segmentation assigns a class to each pixel. Instance segmentation separates individual objects even when their classes match. For cloud coverage, divide cloud pixels by valid observed pixels. Exclude missing data from both counts.

<details>
<summary>Read the full explanation</summary>

In semantic segmentation, every pixel gets a category such as cloud, road or vehicle. Two adjacent vehicles can share one category region. In instance segmentation, the output must also separate those vehicles into two masks. Panoptic segmentation combines an image-wide semantic partition with separate identities for countable objects.

</details>

<a name="cnn-segmentation"></a>

## CNNs: bring fine detail back to the prediction grid

A fully convolutional head can score every grid cell with a shared 1 × 1 filter. Upsampling brings those scores to image size. A skip connection supplies an earlier, finer map so the decoder can use local edges while deciding where the cloud ends.

<details>
<summary>Read the full explanation</summary>

A CNN encoder trades spatial resolution for increasingly contextual features. A 256 × 256 image can produce a 16 × 16 deep map. The map might tell you which broad area is cloudy, but upsampling its predictions alone makes a smooth boundary from coarse evidence. A U-Net-style decoder upsamples the deep map and combines it with earlier, finer encoder features at matching resolutions. These skip connections let high-level context decide what to look for while finer features help locate edges.

A final 1 × 1 convolution can produce one raw class score (logit) per class at each decoded location. For mutually exclusive labels, train with pixelwise cross-entropy on valid pixels and read the strongest class at each pixel. For a binary cloud mask, a single logit per pixel can be trained with binary cross-entropy and then thresholded. When mask labels are resized, use an operation that preserves class IDs. Interpolation is appropriate for continuous logits, while interpolating integer class IDs can invent labels.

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

With a Vision Transformer, remove any summary tokens and put the remaining vectors back in their original patch order. A 224 × 224 image split into 16-pixel squares yields a 14 × 14 grid. The decoder still needs a strategy for boundaries within a square.

<details>
<summary>Read the full explanation</summary>

A ViT-B/16 at 256 × 256 returns 256 patch vectors, plus any model-specific special tokens. Strip the special tokens, then reshape the remaining vectors to a 16 × 16 feature grid in patch order. A simple semantic head predicts class logits for each patch and upsamples them. More capable heads fuse features across layers or scales and decode at finer resolution. If all you cached was the class token, reshaping it cannot recover a patch map. If your map is too coarse, inspect whether finer features survive earlier in the model or in an additional image branch.

</details>

<a name="query-segmentation"></a>

## Mask queries: one vector per candidate mask

A mask query is a vector representing one candidate region. Take its dot product with the feature vector at each pixel to build a score map. Different queries can separate adjacent instances. Inspect the class score as well as the mask before counting objects.

<details>
<summary>See the calculation</summary>

In a Mask2Former-style design, a pixel decoder makes a feature vector at each spatial location. A Transformer decoder produces a vector for each candidate region. A projection maps the region vector to a mask embedding. Compare it with each pixel feature using a dot product to obtain a mask logit at each location. A separate class head says what the mask represents. With mask embedding *q* and pixel embedding *p* at location (i, j), the logit is

$$
\ell_{ij}=q^\top p_{ij}
$$

For example, a mask embedding (2, −1) gives a logit of 1.8 against a pixel feature (1, 0.2) and −0.8 against (0.1, 1). The two locations receive different mask scores from the same query. Real models use more dimensions and many queries. During training, predictions are matched to labeled regions. Mask2Former also uses the current mask prediction to restrict where a query can read image features in later masked cross-attention. The class and mask predictions can be assembled differently for semantic, instance and panoptic output.

The masks are spatial even though the query is one vector, because the calculation still has a different pixel embedding at every location. As with DETR, a CNN backbone and a Transformer decoder can belong to the same model.

</details>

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

**Try it yourself**

A tile contains 100 pixels, 20 missing and 16 cloudy among the observed pixels. What is the observed cloud fraction?

<details>
<summary>Check my reasoning</summary>

16/80 = 20%. Dividing by 100 silently treats missing observations as clear sky.

</details>

<!-- trainee-navigation -->
[← Previous — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Next → — Deep learning intuition: find the bottleneck](dl-intuition.md)
<!-- /trainee-navigation -->
