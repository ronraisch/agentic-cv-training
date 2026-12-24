# Classification heads on CNN and Transformer embeddings

<!-- trainee-navigation -->
[← Previous — Vision Transformers: from image patches to features](dl-vit.md) · [Next → — Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## How does a vector turn into a label?

Suppose a network describes a crop with two features, brightness and texture. For one crop the vector is [2, 1]. A classification head turns this description into one score per possible answer.

For the distinction between a spatial embedding and a pooled vector, see [Feature maps: what the backbone keeps](dl-feature-maps.md).

<details>
<summary>Jump to a concept</summary>

- [One vector, one decision](#one-vector-one-decision)

- [CNN and Transformer inputs](#cnn-and-transformer)

- [What a frozen linear probe tells you](#linear-probe)

</details>

## One vector, one decision

Give the car class weights [1, −1] and the road class [0, 2], with zero biases. The scores are 1 and 2. Softmax gives the road about 73% of the probability under this two-class model. Independent labels such as wet and dark would instead need separate decisions.

<details>
<summary>See the calculation</summary>

Suppose an encoder produces one 768-dimensional vector per crop. A linear head learns one row of 768 weights and a bias for each of the three classes. Each row produces one score, or logit. For a crop embedding *x*, a weight matrix *W* and bias vector *b*, the whole head is

$$
z=Wx+b
$$

The scores can be negative and their sum need not be one. With mutually exclusive labels, cross-entropy trains the three logits together. At inference, softmax gives a distribution across the classes and the largest logit chooses the class.

If an image can contain both a truck and a car, one label no longer excludes the other. A multi-label head can have one independent logit per category, trained with a binary loss for each known label. Apply a sigmoid and decide a threshold for each category. A missing label can mean either “absent” or “unknown” depending on your dataset. That distinction changes which loss terms you can trust.

</details>

<a name="cnn-and-transformer"></a>

## CNN and Transformer inputs

For a CNN you can average each channel across the grid. A Transformer may provide a summary token or use an average of patch vectors. In each case a D-dimensional input and C classes need C × D weights and C biases.

<details>
<summary>Read the full explanation</summary>

| Backbone output | How the head gets a vector | What it throws away |
| --- | --- | --- |
| CNN feature map, B × D × H × W | Global average pooling over H and W gives B × D | The explicit coordinates of activations |
| Original ViT output, B × (N+1) × D | Read the contextualized class token | The explicit patch-by-patch output |
| Spatial ViT tokens, B × N × D | Mean-pool the valid patches if that matches your head design | Which patch supplied a feature |

A crop head can reuse a detector's proposals. First obtain a representation per region, from a crop encoder or by pooling a region of a shared map. Then classify each proposal independently. Changing that classifier can recover misclassified proposals, but a missed proposal never reaches the classifier.

</details>

<a name="linear-probe"></a>

## What a frozen linear probe tells you

Freeze the feature extractor and train only this linear head. Good held-out results show that the classes can be separated with a simple rule in this representation. Poor results might come from pooling away a small object. Compare a crop and a full tile before retraining everything.

<details>
<summary>Work through the code</summary>

Freeze the backbone, train only the head and compare on held-out scenes. If a linear head separates pickups from vans, the pretrained representation already exposes a useful direction. If it fails, inspect nearest neighbors and examples before trying a larger head. A poor crop, an image resolution mismatch and a frozen feature that ignores the distinguishing detail can produce similar scores. A nonlinear head can learn more complex boundaries if you have enough labeled examples. Fine-tuning also changes the embedding itself, so it answers a different question.

The same linear layer can receive vectors from either family. The difference is how you reduce the backbone's output.

```python
from torch import nn

head = nn.Linear(768, 3)
cnn_logits = head(cnn_map.mean(dim=(-2, -1)))  # [B, 768, H, W]
vit_logits = head(vit_tokens[:, 0])            # [B, N + 1, 768], CLS first
```

The shared layer here only illustrates the shape contract. Train or validate a head separately for each backbone. Matching dimensions do not mean the two representations use the same coordinates.

</details>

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
