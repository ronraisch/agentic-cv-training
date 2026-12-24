# Classification heads on CNN and Transformer embeddings

<!-- trainee-navigation -->
[← Previous — Vision Transformers: from image patches to features](dl-vit.md) · [Next → — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Can a crop be wet and dark at the same time?

![One street scene at night in the rain is scored twice. A forced choice assigns 60% to wet and 40% to dark. Independent tags give 90% and 85%.](assets/openings/dl-classification-head.svg)

You’re labelling road conditions. Can your choice of output force the model to get a perfectly clear example wrong?

<details>
<summary>Check your prediction</summary>

A two-way softmax spends one shared probability budget. Independent sigmoid outputs let both tags score highly. If you force the two descriptions to compete, the model has to pretend rain and night take turns.

</details>

For the distinction between a spatial embedding and a pooled vector, see [Feature maps: what the backbone keeps](dl-feature-maps.md).

<details>
<summary>Jump to a concept</summary>

- [A linear head turns one feature vector into class scores](#one-vector-one-decision)

- [A CNN can pool its grid. A Transformer can supply a summary token](#cnn-and-transformer)

- [A frozen probe tests what a linear layer can read from the features](#linear-probe)

</details>

<a name="one-vector-one-decision"></a>

## A linear head turns one feature vector into class scores

The night scene was both dark and wet. Before we let it have two labels, build the smallest classifier that forces a choice. Give one crop a vector x = [2, 1]. For now call the two coordinates brightness and texture. Real embeddings rarely explain themselves so conveniently.

A car detector-in-miniature might score the crop by taking brightness minus texture. A road score might use twice the texture. Put the two rules in separate rows of W, and allow each an offset in b.

![Use the same two feature values in both rows. The second rule ignores brightness entirely.](assets/worked/dl-classification-head-0.svg)

Use the same two feature values in both rows. The second rule ignores brightness entirely.

The two scores are 1 and 2. A raw score is called a logit. It may be negative and the scores needn’t add to one. The matrix expression below performs one dot product per row and adds its bias.

$$
z=Wx+b
$$

For exclusive classes, exponentiate and normalize. The road gets e²/(e + e²), about 73%. Cross-entropy rewards probability on the correct class. Now add the same constant to both scores and compare with applying a sigmoid separately.

```python
from math import exp
for shift in [0, 3]:
    a, b = 1 + shift, 2 + shift
    print("road", round(exp(b)/(exp(a)+exp(b)), 3))
    print("tags", [round(1/(1+exp(-z)), 3) for z in [a,b]])
```

```text
road 0.731
tags [0.731, 0.881]
road 0.731
tags [0.982, 0.993]
```

Softmax ignores the shared increase because the factor cancels. The independent probabilities both rise. That is exactly what the night scene needs if both wet and dark have strong evidence. Use a binary target per tag, distinguish unknown from false and select thresholds on validation data.

<a name="cnn-and-transformer"></a>

## A CNN can pool its grid. A Transformer can supply a summary token

Where does x come from? For eight crops, a CNN might produce a tensor shaped 8 × 768 × 7 × 7. Average each of the 768 maps over its 49 locations. You have eight rows of 768 numbers. A Transformer might supply a summary token with the same width, or a set of valid patch tokens to average.

![Averaging each CNN channel or keeping the first token of a ViT yields one vector per image.](assets/atlas/23-1.svg)

To get three class logits use a 3 × 768 weight matrix and three biases. That’s 2,307 trainable numbers. Multiply the row-major batch by Wᵀ and broadcast b. Check that the output is 8 × 3. Equal shape is a convenient interface. There is no reason feature 42 in two independently trained backbones means the same thing.

| Backbone output | How the head gets a vector | What it throws away |
| --- | --- | --- |
| CNN feature map, B × D × H × W | Global average pooling over H and W gives B × D | The explicit coordinates of activations |
| Original ViT output, B × (N+1) × D | Read the contextualized class token | The explicit patch-by-patch output |
| Spatial ViT tokens, B × N × D | Mean-pool the valid patches if that matches your head design | Which patch supplied a feature |

<a name="linear-probe"></a>

## A frozen probe tests what a linear layer can read from the features

Keep the backbone fixed and train only that last linear map. This experiment is a linear probe. If it works on held-out cameras, you’ve learned something specific. A simple boundary can recover the class from the selected representation with your available labels. If it fails, check whether averaging drowned out a small object before buying a larger backbone.

| Test | Encoder | Head |
| --- | --- | --- |
| Linear probe | frozen | train |
| Fine-tune | train | train |

The PyTorch fragment assumes cnn_map and vit_tokens are backbone outputs with compatible widths. It reuses a layer to show the shape calculation. Fit separate weights when comparing unrelated representations.

```python
import torch
from torch import nn

# Two tiny inputs for a shape check. Replace with actual features to train.
cnn_map = torch.zeros(2, 768, 7, 7)
vit_tokens = torch.zeros(2, 197, 768)
head = nn.Linear(768, 3)
cnn_logits = head(cnn_map.mean(dim=(-2, -1)))  # [B, 768, H, W]
vit_logits = head(vit_tokens[:, 0])            # [B, N + 1, 768], CLS first
assert cnn_logits.shape == vit_logits.shape == (2, 3)
```

Check that the backbone’s weights and running statistics stayed fixed. Repeat with several labelled subsets and compare tight proposals with full tiles. Finally, open a failed crop. A beautifully trained head has little chance of recognizing a truck that was cut off upstream.

### Self-check

A classifier distinguishes trucks and cars on cropped proposals, but misses every truck in one camera view. What do you inspect first?

<details>
<summary>Show answer and explanation</summary>

Check whether the proposal stage produced usable truck crops in that view. If it did, inspect those crops and their classifier logits. If it did not, retraining the crop classifier cannot fix those misses.

</details>

**Try it yourself**

How many parameters connect a 384-dimensional vector to five classes including biases?

<details>
<summary>Check my reasoning</summary>

5 × 384 + 5 = 1,925. Freezing the backbone leaves just these parameters trainable.

</details>

<!-- trainee-navigation -->
[← Previous — Vision Transformers: from image patches to features](dl-vit.md) · [Next → — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md)
<!-- /trainee-navigation -->
