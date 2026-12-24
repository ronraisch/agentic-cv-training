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

- [Semantic masks name pixels. Instance masks separate objects](#choose-the-output)

- [Skip connections bring edges back to a coarse prediction](#cnn-segmentation)

- [Keep the ViT patch tokens to recover a spatial grid](#vit-segmentation)

- [Each mask query scores every pixel against one candidate object](#query-segmentation)

</details>

<a name="choose-the-output"></a>

## Semantic masks name pixels. Instance masks separate objects

The weather analyst asks what fraction of the tile is cloudy. The tracker asks whether the smaller cloud moved east. Start by writing the smallest possible answers on a row of touching pixels.

![A class mask hides the boundary between two touching clouds. Different instance IDs keep the split visible.](assets/worked/dl-segmentation-head-0.svg)

A class mask hides the boundary between two touching clouds. Different instance IDs keep the split visible.

Semantic segmentation assigns a class per pixel. Instance segmentation keeps different objects separate. Panoptic segmentation gives one consistent assignment to countable instances and broad regions such as sky. An all-cloud prediction across the touching region can be perfect for the analyst while leaving the tracker short one cloud.

Count only observed pixels in the weather calculation. Give missing imagery a distinct value. What happens if every pixel is missing?

```python
def coverage(mask):
    known = [v for v in mask if v is not None]
    return sum(known)/len(known) if known else None

print(coverage([1, 1, 0, 0, None]))
print(coverage([None, None]))
```

```text
0.5
None
```

An empty denominator means the scene could not be measured. Calling it clear would send the next system a remarkably optimistic weather report.

<a name="cnn-segmentation"></a>

## Skip connections bring edges back to a coarse prediction

Suppose a CNN reduces 256 × 256 pixels to a 16 × 16 grid of 128-number vectors. Apply a 1 × 1 layer with five filters. You now have five class scores at each of 256 positions. The customer expects a label at each of 65,536 positions. Where can the extra detail come from?

Interpolation gives you a smooth estimate between scores. Upsample the score maps before choosing the strongest class. Averaging integer IDs instead could put class three halfway between classes two and four. An existing categorical target usually needs nearest-neighbour resizing or a defined label aggregation rule.

U-Net gives the decoder a second source of information. A fine encoder feature still knows about a sharp edge. A coarse feature can place that edge in a cloud. Find the horizontal skip in the diagram and trace where the two meet. On odd image sizes, verify the alignment. Cropping a row to make shapes agree can shift the boundary.

[![U-Net with a contracting path, expansive path and horizontal skip connections.](assets/paper-figures/unet-fig1.webp)](assets/paper-figures/unet-fig1.webp)

Original figure from [Ronneberger et al., U-Net (2015), Fig. 1](https://arxiv.org/abs/1505.04597). Open the image for full size.

**Read the figure**

Start at the output and trace one gray connection back to the encoder. Which route crosses fewer pooling operations?

<details>
<summary>Show answer</summary>

The skip carries fine features from before additional pooling. The route through the bottom sees more context. Combining them lets the decoder use a sharp edge and evidence about which side belongs to the object.

</details>

<a name="vit-segmentation"></a>

## Keep the ViT patch tokens to recover a spatial grid

A ViT with 16-pixel patches reads the same tile as 16 by 16 patches. With width 768, remove any special tokens and keep a 256 × 768 matrix. Transpose the feature axis forward and put the 256 positions back into their original order. You now have 768 × 16 × 16, a perfectly good input to a spatial decoder.

![Drop the summary token and rearrange the patch rows in their original order. Four by four example.](assets/atlas/25-2.svg)

Try a 128 × 512 tile. It has the same 256 patch vectors but the grid is 8 × 32. A square-root trick gives you a plausible square and a completely scrambled coastline. Pass both grid dimensions. A decoder can predict several positions within a patch only to the extent that the features preserved the distinction.

<a name="query-segmentation"></a>

## Each mask query scores every pixel against one candidate object

Instead of asking each pixel “what are you?”, let a candidate cloud ask each pixel “are you part of me?” Project a query q and each pixel p into the same feature space. Their dot product is a membership logit.

$$
\ell_{ij}=q^\top p_{ij}
$$

Take q = [2, −1]. A pixel [1, 0.2] gets 1.8. A second pixel [0.1, 1] gets −0.8. Applying a sigmoid gives roughly 86% and 31% under this illustrative model. One shared query produces different values because each location supplies a different vector.

Stack Q queries into a Q × D matrix. Put H × W pixel vectors into D × HW columns. The product gives Q masks at once. Train by matching candidates to annotated regions using class and mask agreement. Mask2Former also uses the current mask to restrict the next cross-attention step. Inspect the return path in the figure. For the analyst you can combine query evidence by class. For the tracker keep candidate identities and deal with duplicates.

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

[U-Net](https://arxiv.org/abs/1505.04597) · [Mask2Former](https://arxiv.org/abs/2112.01527)

**Try it yourself**

A tile contains 100 pixels, 20 missing and 16 cloudy among the observed pixels. What is the observed cloud fraction?

<details>
<summary>Check my reasoning</summary>

16/80 = 20%. Dividing by 100 silently treats missing observations as clear sky.

</details>

<!-- trainee-navigation -->
[← Previous — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Next → — Deep learning intuition: find the bottleneck](dl-intuition.md)
<!-- /trainee-navigation -->
