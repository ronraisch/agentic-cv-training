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

- [Each image patch becomes one token](#from-pixels-to-tokens)

- [A learned projection replaces the vocabulary lookup](#what-changed-from-translation)

- [Halve the patch width and attention compares sixteen times as many pairs](#why-patches)

- [Convolution starts locally. ViT can relate distant patches in its first layer](#what-the-paper-tested)

</details>

<a name="from-pixels-to-tokens"></a>

## Each image patch becomes one token

A Vision Transformer (ViT) treats small squares of an image like words in a sentence. Each square starts with a description of its pixels and location. Attention lets the squares exchange evidence. A fragment of a wheel can now draw on the windscreen several patches away.

Keep the 224 × 224 image from the opening. Cut the top left 16 × 16 square from all three colour channels. Lay its samples end to end. That makes 768 numbers. We’re going to turn this square into the first row of a sentence.

Multiply by a learned 768 × D matrix and add a bias. Use the same projection on all 196 squares. A convolution with kernel and stride 16 and D output channels can implement that very operation with the weights in the corresponding order.

![The first patch on row two has index 14. A class token inserted at the front shifts it to sequence position 15, counting from zero.](assets/worked/dl-vit-0.svg)

The first patch on row two has index 14. A class token inserted at the front shifts it to sequence position 15, counting from zero.

Follow the first square of the second row. Fourteen squares came before it, so its zero-based index is 14. Prepend one learned summary token and the same patch sits at 15. An off-by-one error here can make an attention map wrap around the edge of the image. Use the shape table to track which row the classifier reads.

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

<a name="what-changed-from-translation"></a>

## A learned projection replaces the vocabulary lookup

The last chapter started with a token ID pointing at a vocabulary entry. A patch instead supplies its actual pixels. In both cases the result is a vector of width D. Position information lets the model distinguish the top left of a roof from the bottom right.

| One token | Source | Width |
| --- | --- | --- |
| Text | table row | 768 |
| Image | 16 × 16 × 3 | 768 |

The summary token, often called CLS, starts with the same learned values on every image. It can receive patch evidence through attention. After several layers it can describe this image in particular. Check whether the checkpoint was trained to use CLS, a mean over patches or another readout. A tensor having a first row doesn’t automatically make that row a good summary.

<a name="why-patches"></a>

## Halve the patch width and attention compares sixteen times as many pairs

One token per pixel would give 50,176 positions and over 2.5 billion pair scores in a single head. Grouping pixels into 16 × 16 patches brings that down to 196 positions. Now compare two ways to make the grid finer.

```python
for side, patch in [(224,16), (448,16), (224,8)]:
    n = (side//patch)**2
    print(side, patch, n, n*n)
```

```text
224 16 196 38416
448 16 784 614656
224 8 784 614656
```

Doubling image width and height while keeping patches fixed gives the same token count as halving the patch width on the smaller input. The first route can preserve additional native detail if it exists. The second changes how pixels are grouped and usually requires a compatible projection. Both quadruple the number of patch tokens.

![Count the patch pairs as the grid gets finer. A 28 × 28 grid produces 614,656 scores per head before adding a class token.](assets/patches.gif)

Count the patch pairs as the grid gets finer. A 28 × 28 grid produces 614,656 scores per head before adding a class token.

A summary token changes the pair counts to 197² and 785². Memory-efficient attention can avoid storing every score at once. The comparisons still cost work. Measure the entire model before turning a sixteenfold score count into a runtime estimate.

<a name="what-the-paper-tested"></a>

## Convolution starts locally. ViT can relate distant patches in its first layer

Convolution builds locality into the filters. ViT gives distant patches a chance to interact immediately. The original experiments asked how that trade changed with pretraining scale. When you read a comparison, keep the data, resolution and fine-tuning recipe beside the architecture name.

![One layer can read a local neighbourhood in a 3 × 3 convolution or the full grid in global attention.](assets/atlas/22-3.svg)

Take a five-pixel car. Shift the patch grid by a few pixels, preserving the car. Compare a pooled label, a box read from patch features and a boundary decoded with finer features. A good image label and a lost car can coexist. Follow the three heads below to see where their information needs diverge.

[image or crop classification](dl-classification-head.md) · [detection](dl-detection-head.md) · [segmentation](dl-segmentation-head.md)

### Self-check

You run a ViT-B/16 classifier at 448 × 448 instead of 224 × 224. What changes before the encoder?

<details>
<summary>Show answer and explanation</summary>

The grid changes from 14 × 14 to 28 × 28, so there are 784 patch tokens plus the class token. The patch projection still reads 16 × 16 × 3 numbers per patch and the model width stays the same. A learned positional grid needs to be adapted to the new size.

</details>

[Dosovitskiy et al., An Image is Worth 16×16 Words](https://arxiv.org/abs/2010.11929) · [the original Transformer walkthrough](dl-attention.md#original-transformer)

**Try it yourself**

For a 256 × 256 tile and 16 × 16 patches, how long is the sequence with one class token?

<details>
<summary>Check my reasoning</summary>

16 × 16 = 256 patches, plus one summary token gives 257.

</details>

<!-- trainee-navigation -->
[← Previous — The Transformer: from translation to self-attention](dl-attention.md) · [Next → — Classification heads on CNN and Transformer embeddings](dl-classification-head.md)
<!-- /trainee-navigation -->
