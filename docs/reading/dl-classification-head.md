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

- [One vector, one decision](#one-vector-one-decision)

- [CNN and Transformer inputs](#cnn-and-transformer)

- [What a frozen linear probe tells you](#linear-probe)

</details>

## One vector, one decision

Suppose a network describes a crop with two features, brightness and texture. For one crop the vector is [2, 1]. A classification head turns this description into one score per possible answer.

Give the car class weights [1, −1] and the road class [0, 2], with zero biases. The scores are 1 and 2. Softmax gives the road about 73% of the probability under this two-class model. Independent labels such as wet and dark would instead need separate decisions.

Take a batch of eight vectors of width 768 and three exclusive classes. Store the class vectors as the rows of a 3 × 768 matrix W. For one column vector x the expression below gives three raw scores. For a row-major batch compute XWᵀ and broadcast the bias over rows. The result has shape 8 × 3.

A logit can be negative. Subtracting the same number from all three changes no softmax probability. With two independent tags such as night and rain, one high logit should leave the other free to rise too. Use independent binary targets and tune their thresholds separately.

$$
z=Wx+b
$$

<a name="cnn-and-transformer"></a>

## CNN and Transformer inputs

For a CNN you can average each channel across the grid. A Transformer may provide a summary token or use an average of patch vectors. In each case a D-dimensional input and C classes need C × D weights and C biases.

A CNN map of shape B × 768 × 7 × 7 becomes B × 768 when you average the two spatial axes. A Transformer can expose a summary token of the same width. Equal width makes the same layer shape legal. The meaning of coordinate 42 can differ completely, so train and evaluate each head on its own representation. For an object crop extracted from a shared detector map, verify that the pooled region actually covers the intended object.

| Backbone output | How the head gets a vector | What it throws away |
| --- | --- | --- |
| CNN feature map, B × D × H × W | Global average pooling over H and W gives B × D | The explicit coordinates of activations |
| Original ViT output, B × (N+1) × D | Read the contextualized class token | The explicit patch-by-patch output |
| Spatial ViT tokens, B × N × D | Mean-pool the valid patches if that matches your head design | Which patch supplied a feature |

<a name="linear-probe"></a>

## What a frozen linear probe tells you

Freeze the feature extractor and train only this linear head. Good held-out results show that the classes can be separated with a simple rule in this representation. Poor results might come from pooling away a small object. Compare a crop and a full tile before retraining everything.

Freeze the backbone, set its inference behaviour explicitly and train the linear weights on the labelled training split. Keep a validation split for regularization. Verify that running statistics stayed fixed if you intend a strictly frozen comparison. Repeat across several labelled subsets. A linear probe tests what a linear boundary can recover with the given data. A nonlinear head or a better crop may recover information that the probe missed.

The example reuses a layer to demonstrate compatible shapes. Sharing trained weights across independently learned feature spaces would need a separate alignment argument.

```python
from torch import nn

head = nn.Linear(768, 3)
cnn_logits = head(cnn_map.mean(dim=(-2, -1)))  # [B, 768, H, W]
vit_logits = head(vit_tokens[:, 0])            # [B, N + 1, 768], CLS first
```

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
