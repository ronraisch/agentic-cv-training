# Vision Transformers: from image patches to features

<!-- trainee-navigation -->
[← Previous — The Transformer: from translation to self-attention](dl-attention.md) · [Next → — Classification heads on CNN and Transformer embeddings](dl-classification-head.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Half the patch width. Twice the work?

![A 224-pixel square is shown with 14 and 28 patches per side. Each patch can compare itself to every other patch.](assets/openings/dl-vit.svg)

Count how many comparisons you need if every patch gets to look at every patch, including itself.

<details>
<summary>Check your prediction</summary>

There are four times as many patches and each has four times as many partners. That gives sixteen times as many pair scores per head. The extra detail could rescue a small car, so the question is whether you need it everywhere.

</details>

Compare patch tokens with CNN grids in [Feature maps: what the backbone keeps](dl-feature-maps.md).

<details>
<summary>Jump to a concept</summary>

- [From pixels to a sequence](#from-pixels-to-tokens)

- [What changed from translation?](#what-changed-from-translation)

- [Why not use a token for every pixel?](#why-patches)

- [What the paper tested](#what-the-paper-tested)

</details>

<a name="from-pixels-to-tokens"></a>

## From pixels to a sequence

A 224-pixel square image contains 50,176 pixels. Imagine giving every pixel a chance to compare itself with every other pixel. One attention head would have over 2.5 billion pair scores.

Cut the image into 16 × 16 squares. Fourteen fit in each direction, giving 196 patches. Flatten each RGB patch to 768 values and apply the same learned projection to each. Add position information so the model can use their layout.

A patch of 16 × 16 RGB samples has 768 input values. Choose an embedding width D and multiply each flattened patch by the same 768 × D matrix, then add a bias. A convolution with kernel and stride 16 and D output channels performs the same projection with compatible weight ordering. An image of width 224 yields fourteen output columns.

The first patch of the second row has zero-based index 14 before adding special tokens. Prepending a class token moves that index to 15. Forgetting the offset shifts every visualized token and can create an artificial seam at each row boundary.

The summary token is often called CLS. It starts with the same learned vector for each image and becomes image-specific through attention. If a checkpoint was trained with mean pooling, verify which output the authors used before substituting CLS.

| Step | Shape for one example | What a row means |
| --- | --- | --- |
| Flatten patch pixels | 196 × 768 | RGB values from one patch |
| Project and add position | 196 × D | Learned patch representation with location information |
| Prepend class token and encode | 197 × D | One image summary and 196 contextualized patch vectors |
| Read class token with the classification head | K | One raw score (logit) per class in the output vector |

[![ViT patch projection, position embeddings, class token and Transformer encoder block.](assets/paper-figures/vit-fig1.webp)](assets/paper-figures/vit-fig1.webp)

Original figure from [Dosovitskiy et al., An Image Is Worth 16×16 Words (2021), Fig. 1](https://arxiv.org/abs/2010.11929). Open the image for full size.

**Read the figure**

Trace patch 4 through the encoder. How can it affect the classifier if the classifier reads token 0?

<details>
<summary>Show answer</summary>

Patch 4 provides a key and a value. The learned summary token at position 0 can gather information from it through attention. Later layers can also relay the information through other patches. The head reads the updated summary vector.

</details>

## What changed from translation?

In translation, a token ID selects a vector. Here the pixel values determine the vector through the projection. Both yield a sequence. A learned class token can gather a whole-image summary while the patch tokens retain spatial addresses.

Language tokenization selects predefined vocabulary entries. Patch projection learns a continuous map from pixel values. A one-pixel translation can change many patch vectors because it changes which pixels share a patch. Global attention can combine evidence across boundaries, but it can use only the projected information. Test the same small object at several offsets relative to the patch grid.

<a name="why-patches"></a>

## Why not use a token for every pixel?

At patch size eight the grid becomes 28 × 28. Four times as many patches create sixteen times as many patch pairs. This is a score-count calculation. End-to-end runtime also includes projections, other layers and memory traffic.

![Count the patch pairs as the grid gets finer. A 28 × 28 grid produces 614,656 scores per head before adding a class token.](assets/patches.gif)

Count the patch pairs as the grid gets finer. A 28 × 28 grid produces 614,656 scores per head before adding a class token.

At 224 × 224 with patch width 16 there are 196 image tokens, so one head compares 38,416 ordered patch pairs. At 448 × 448 there are 784 tokens and 614,656 pairs. Doubling both sides quadruples token-wise work and multiplies pair comparisons by sixteen. Including one summary token changes those counts to 197² and 785². Memory-efficient attention can avoid materializing every score simultaneously while still computing the interactions.

## What the paper tested

To interpret a comparison between a ViT and a CNN, check the training data, resolution and pretraining budget. Then test a frozen representation on small objects. A patch projection can encode subpatch detail even when the output grid is coarse.

The original ViT study compared recognition after pretraining at different data scales. Convolutions impose locality and weight sharing directly. A Transformer can learn broad spatial relationships but may need more data or stronger training choices to learn useful image structure. Separate the architecture, pretraining corpus, input resolution and fine-tuning recipe when interpreting results.

For a new dataset, test three readouts on held-out scenes. Compare a pooled vector for classification, spatial tokens for detection and a decoder with finer features for boundaries. A strong image-level result alone leaves both localization tasks unresolved.

[image or crop classification](dl-classification-head.md) · [detection](dl-detection-head.md) · [segmentation](dl-segmentation-head.md)

### Self-check

You run a ViT-B/16 classifier at 448 × 448 instead of 224 × 224. What changes before the encoder?

<details>
<summary>Show answer and explanation</summary>

The grid changes from 14 × 14 to 28 × 28, so there are 784 patch tokens plus the class token. The patch projection still reads 16 × 16 × 3 numbers per patch and the model width stays the same. A learned positional grid needs to be adapted to the new size.

</details>

Primary source: [Dosovitskiy et al., An Image is Worth 16×16 Words](https://arxiv.org/abs/2010.11929), especially sections 3.1–3.2 and the pretraining-scale experiments. For the text architecture it adapts, see [the original Transformer walkthrough](dl-attention.md#original-transformer).

**Try it yourself**

For a 256 × 256 tile and 16 × 16 patches, how long is the sequence with one class token?

<details>
<summary>Check my reasoning</summary>

16 × 16 = 256 patches, plus one summary token gives 257.

</details>

<!-- trainee-navigation -->
[← Previous — The Transformer: from translation to self-attention](dl-attention.md) · [Next → — Classification heads on CNN and Transformer embeddings](dl-classification-head.md)
<!-- /trainee-navigation -->
