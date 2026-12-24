# Segmentation heads: feature grids, skip connections and mask queries

<!-- trainee-navigation -->
[← Previous — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Next → — Deep learning intuition: find the bottleneck](dl-intuition.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Is that one cloud or two?

![Two overlapping cloud silhouettes are shown as one continuous foreground and as two separate coloured instances.](assets/openings/dl-segmentation-head.svg)

A weather analyst and a cloud tracker asked for the same image. Which map would you send to each?

<details>
<summary>Check your prediction</summary>

A weather analyst can use either map to count covered pixels. A tracker needs to know where one cloud ends and its neighbour begins. The annotation you choose determines whether the model ever gets to learn that distinction.

</details>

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

Two clouds touch in the middle of a tile. A weather analyst wants the fraction obscured. A tracking system wants to know where each cloud went. Would you draw the same target for both?

How does semantic segmentation differ from instance segmentation? Two touching cars can share one semantic region. An instance model gives each car its own mask.

Semantic segmentation assigns a class to each pixel. Instance segmentation separates individual objects even when their classes match. For cloud coverage, divide cloud pixels by valid observed pixels. Exclude missing data from both counts.

Give every foreground pixel a class ID for semantic segmentation. For instances, assign each car a separate mask and class. Panoptic segmentation combines countable instances with broad regions such as road or sky into a consistent pixel assignment. At a touching boundary a semantic prediction may be perfect even when an instance model has merged two cars. Evaluate the representation your consumer actually needs.

<a name="cnn-segmentation"></a>

## CNNs: bring fine detail back to the prediction grid

A fully convolutional head can score every grid cell with a shared 1 × 1 filter. Upsampling brings those scores to image size. A skip connection supplies an earlier, finer map so the decoder can use local edges while deciding where the cloud ends.

Suppose a 256 × 256 image becomes a 16 × 16 map with 128 channels. A 1 × 1 layer with five filters produces five scores at each of 256 positions. Interpolate the score maps to 256 × 256 before taking the class maximum. Interpolating integer class IDs instead can create nonexistent labels.

A U-Net decoder upsamples the coarse features and combines them with earlier features of matching resolution. Verify their coordinate alignment on odd image sizes. A one-pixel crop introduced to make tensor dimensions match can systematically shift a predicted boundary.

[![U-Net with a contracting path, expansive path and horizontal skip connections.](assets/paper-figures/unet-fig1.webp)](assets/paper-figures/unet-fig1.webp)

Original figure from [Ronneberger et al., U-Net (2015), Fig. 1](https://arxiv.org/abs/1505.04597). Open the image for full size.

**Read the figure**

Start at the output and trace one gray connection back to the encoder. Which route crosses fewer pooling operations?

<details>
<summary>Show answer</summary>

The skip carries fine features from before additional pooling. The route through the bottom sees more context. Combining them lets the decoder use a sharp edge and evidence about which side belongs to the object.

</details>

<a name="vit-segmentation"></a>

## ViT: keep the patch grid

With a Vision Transformer, remove any summary tokens and put the remaining vectors back in their original patch order. A 224 × 224 image split into 16-pixel squares yields a 14 × 14 grid. The decoder still needs a strategy for boundaries within a square.

For a 256-pixel square and 16-pixel patches, a ViT-B/16 can provide 256 patch vectors of width 768. Remove the model’s extra tokens, transpose channels and reshape to 768 × 16 × 16. For rectangular inputs retain both original grid dimensions. Taking a square root of the token count can silently produce a plausible but wrong layout. A decoder can learn several subpatch scores per token if the representation retained that detail.

<a name="query-segmentation"></a>

## Mask queries: one vector per candidate mask

A mask query is a vector representing one candidate region. Take its dot product with the feature vector at each pixel to build a score map. Different queries can separate adjacent instances. Inspect the class score as well as the mask before counting objects.

A mask head projects each query and pixel into the same D-dimensional space. A query (2, −1) paired with a pixel (1, 0.2) yields 1.8. At (0.1, 1) it yields −0.8. Apply a sigmoid to each score for mask membership. Flatten H × W pixels into columns and multiply Q query rows by that matrix to produce Q masks at once.

During training, match candidate masks to annotated regions using class and mask costs. Mask2Former uses a current mask estimate to restrict where a query attends in later updates. Semantic inference can combine many query contributions by class. Instance inference retains separate candidates and resolves duplicate predictions.

$$
\ell_{ij}=q^\top p_{ij}
$$

[![Mask2Former overview with pixel decoder, query decoder, class and mask predictions and a masked-attention block.](assets/paper-figures/mask2former-fig2.webp)](assets/paper-figures/mask2former-fig2.webp)

Original figure from [Cheng et al., Masked-attention Mask Transformer (2022), Fig. 2](https://arxiv.org/abs/2112.01527). Open the image for full size.

**Read the figure**

Follow the mask from one prediction into the next attention layer. What changes for a pixel outside that mask?

<details>
<summary>Show answer</summary>

Masked cross-attention restricts the image features a query can read on its next update. A pixel outside the allowed area contributes no value in that operation. The class branch still decides what the proposed region represents.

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
