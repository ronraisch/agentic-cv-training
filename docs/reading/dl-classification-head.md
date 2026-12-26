# Classification heads on CNN and Transformer embeddings

<!-- trainee-navigation -->
[← Previous — Vision Transformers: from image patches to features](dl-vit.md) · [Next → — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Would a crop change class if its embedding doubled?** Draw a two-dimensional embedding with one coordinate for each learned feature. Scale it away from the origin. A classifier with a bias can cross a decision boundary even when the direction stays fixed.

A model sees a crop and returns a vector. Your job is to decide whether the crop shows a car, a truck or background. The **backbone** computes the representation. The **head** is the task-specific part that turns that representation into an answer. Start by identifying what one training label refers to. Here it refers to the whole crop.

For the distinction between a spatial embedding and a pooled vector, see [Feature maps: what the backbone keeps](dl-feature-maps.md).

<details>
<summary>Jump to a concept</summary>

- [One row of weights scores each candidate class](#one-vector-one-decision)

- [How unequal biases shift a decision boundary](#worked-dl-classification-head)

- [Reduce CNN grids or select Transformer tokens before scoring](#cnn-and-transformer)

- [What a frozen linear probe tells you](#linear-probe)

</details>

<a name="one-vector-one-decision"></a>

## One row of weights scores each candidate class

For the moment hold the backbone fixed. Suppose two crops produce exactly the same vector. Every deterministic head will give them the same scores, however many layers it has. The first diagnostic for a confused pair is therefore to inspect the two input crops and their vectors. Later we’ll use a linear head to ask whether a simple boundary can already separate them.

Suppose an encoder produces one 768-dimensional vector per crop. A linear head learns one row of 768 weights and a bias for each of the three classes. Each row produces one score, or logit. For a crop embedding *x*, a weight matrix *W* and bias vector *b*, the whole head is

```math
z=Wx+b
```

The scores can be negative and their sum need not be one. With mutually exclusive labels, cross-entropy trains the three logits together. At inference, softmax gives a distribution across the classes and the largest logit chooses the class.

If an image can contain both a truck and a car, one label no longer excludes the other. A multi-label head can have one independent logit per category, trained with a binary loss for each known label. Apply a sigmoid and decide a threshold for each category. A missing label can mean either “absent” or “unknown” depending on your dataset. That distinction changes which loss terms you can trust.

<a name="worked-dl-classification-head"></a>

## How unequal biases shift a decision boundary

Keep just car and background. For the graph change only the first coordinate. Take x = (t, 1). Give the car row weights (2, 0) and bias −1. Give background weights (0, 1) and zero bias. The scores are 2t − 1 and 1, so they tie at t = 1. A softmax changes their scale but preserves the winner.

![Car logit · Background logit — t = 0 → -1, 1 / t = 0.5 → 0, 1 / t = 1 → 1, 1 / t = 1.5 → 2, 1 / t = 2 → 3, 1](assets/probe-classification-head.svg)

The background score stays at 1 along this line. To test the opening question, start at (0.8, 1) and double both coordinates. Predict the new background score before running the code.

```python
def scores(t, u):
    return (2*t - 1, u)
rows = [scores(t, 1) for t in (0, .5, 1, 1.5, 2)]
assert scores(.8, 1)[0] < 1
assert scores(1.6, 2)[0] > 2
print(rows)
```

Doubling (0.8, 1) gives (1.6, 2). The scores change from 0.6 versus 1 to 2.2 versus 2, so car wins. The bias stays fixed while the feature contributions double.

<details>
<summary>What if both biases were −1?</summary>

The scores would start at 0.6 versus 0 and end at 2.2 versus 1. Car wins both times. Equal biases cancel when comparing the two scores.

</details>

Remove both biases. Positive rescaling now multiplies every score by the same factor. The winning class stays fixed but the softmax probabilities usually change. A head trained on normalized embeddings needs that same normalization at serving time.

<a name="cnn-and-transformer"></a>

## Reduce CNN grids or select Transformer tokens before scoring

| Backbone output | How the head gets a vector | What it throws away |
| --- | --- | --- |
| CNN feature map, B × D × H × W | Global average pooling over H and W gives B × D | The explicit coordinates of activations |
| Original ViT output, B × (N+1) × D | Read the contextualized class token | The explicit patch-by-patch output |
| Spatial ViT tokens, B × N × D | Mean-pool the valid patches if that matches your head design | Which patch supplied a feature |

A crop head can reuse a detector's proposals. First obtain a representation per region, from a crop encoder or by pooling a region of a shared map. Then classify each proposal independently. Changing that classifier can recover misclassified proposals, but a missed proposal never reaches the classifier.

<a name="linear-probe"></a>

## What a frozen linear probe tells you

Freeze the backbone, train only the head and compare on held-out scenes. If a linear head separates pickups from vans, the pretrained representation already exposes a useful direction. If it fails, inspect nearest neighbors and examples before trying a larger head. A poor crop, an image resolution mismatch and a frozen feature that ignores the distinguishing detail can produce similar scores. A nonlinear head can learn more complex boundaries if you have enough labeled examples. Fine-tuning also changes the embedding itself, so it answers a different question.

### A linear probe changes only the classifier while the encoder stays fixed

Try two pretrained encoders. Cache features for the same crops with both in evaluation mode. Fit a fresh linear head on each training set with the same budget. Then uncover the labels on ten new scenes.

![On ten unseen scenes, changing just the frozen representation and refitting a linear head changes the correct count from six to nine.](assets/probe-transfer.svg)

These illustrative results favor B for a linear classifier on this split. They say little about which encoder would win after full fine-tuning.

Could you plug B into a service that still has A’s trained weights? Even swapping two coordinates would break the example above. The car head turns (1.5, 1) into a win, but (1, 1.5) loses to background. The same linear layer can receive vectors from either family. The difference is how you reduce the backbone's output.

```python
import torch
from torch import nn

torch.manual_seed(4)
cnn_map = torch.randn(2, 768, 7, 7)
vit_tokens = torch.randn(2, 197, 768)
head = nn.Linear(768, 3)
cnn_logits = head(cnn_map.mean(dim=(-2, -1)))  # [2, 3]
vit_logits = head(vit_tokens[:, 0])  # CLS first
assert cnn_logits.shape == vit_logits.shape == (2, 3)
```

The shared layer here only illustrates the shape contract. Train or validate a head separately for each backbone. Matching dimensions do not mean the two representations use the same coordinates.

### Self-check

A classifier distinguishes trucks and cars on cropped proposals, but misses every truck in one camera view. What do you inspect first?

<details>
<summary>Show answer and explanation</summary>

Check whether the proposal stage produced usable truck crops in that view. If it did, inspect those crops and their classifier logits. If it did not, retraining the crop classifier cannot fix those misses.

</details>

<!-- trainee-navigation -->
[← Previous — Vision Transformers: from image patches to features](dl-vit.md) · [Next → — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md)
<!-- /trainee-navigation -->
