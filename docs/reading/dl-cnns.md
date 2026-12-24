# CNNs, receptive fields and efficient architecture families

<!-- trainee-navigation -->
[← Previous — Neural networks, backpropagation, optimization and reliable training](dl-training.md) · [Next → — Feature maps: what the backbone keeps](dl-feature-maps.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Can a filter see a sharp edge and still report a perfectly flat image?** Move a two-pixel difference filter along a row. The result depends on the starting position as soon as you skip every other comparison. Keep this distinction between coverage and spacing in mind when stacking layers.

An image is a grid of numbers. A useful pattern, such as a bright edge or a wheel-shaped region, can occur at many positions in that grid. A convolution applies the same learned local calculation at different positions. Stacking those calculations changes how far each output can see and how densely outputs are sampled.

Follow one image through a filter, a spatial grid and a task head in [Feature maps: what the backbone keeps](dl-feature-maps.md).

For a shape-by-shape walkthrough, see the chapters on [classification](dl-classification-head.md), [detection](dl-detection-head.md) and [segmentation heads](dl-segmentation-head.md).

<details>
<summary>Jump to a concept</summary>

- [Convolution as a learned local operator](#convolution-as-a-learned-local-operator)

- [Three adjacent features can cover seven original pixels](#worked-dl-cnns)

- [Receptive field grows by the distance between taps](#receptive-field)

- [Fully connected and fully convolutional](#fully-connected-and-fully-convolutional)

- [Residual paths add features while bottlenecks reduce the cost of mixing them](#architecture-ideas-worth-retaining)

- [Dense outputs and multiscale features](#dense-outputs-and-multiscale-features)

- [What visual evidence establishes](#what-visual-evidence-establishes)

</details>

## Convolution as a learned local operator

What is a convolution? Slide a small grid of weights over the input and add the weighted values at each location. In a CNN the model learns those weights.

### Slide the same question across the image

Take three neighboring grayscale values (20, 20, 80). A filter with weights (−1, 0, 1) multiplies corresponding entries and sums them. The result is 60. Apply the same weights to (20, 20, 20) and the result is zero. This filter responds where brightness changes along the row.

Move that filter one pixel and ask the same question again. Reusing weights across locations lets a feature respond to a transition wherever it appears in the image, subject to boundary and sampling effects. A two-dimensional filter uses a small grid of weights. With color inputs it can look at local patterns across channels as well.

A CNN learns these weights from the task's loss. One output channel can respond to one kind of local pattern and another channel to a different one. Later layers combine nearby responses. If several layers sample more sparsely, details smaller than that spacing can become hard to recover. This is one reason to inspect small objects at each resolution rather than only the final image-level result.

A convolutional layer shares local weights across positions, giving an inductive preference for local, translation-related patterns. Many software layers compute cross-correlation under the name convolution. With input height H, padding P, dilation D, kernel K and stride S, output height is `floor((H+2P-D(K-1)-1)/S)+1`. Compute width similarly. For groups=1, the parameter count is K_h K_w C_in C_out plus optional biases. Activation storage and memory traffic can dominate cost even when parameter count is modest.

### One edge detector applied across a row

Take the row `[1, 1, 4, 4]` and a two-position filter with weights `[-1, 1]`, applied in the order commonly used by neural network layers. With stride one and no padding, it computes differences on the three adjacent pairs. The outputs are 0, 3 and 0. The same weights detect a rise wherever it occurs, which is the basic idea behind sharing a filter across positions.

In two dimensions, the local calculation covers a patch of rows and columns and can combine information across channels. A learned filter can respond to a pattern more complicated than a simple difference. The output remains a grid. Padding changes which values the filter sees at the border, and stride changes how far the filter moves between outputs. With stride two, the toy row would use the first and third adjacent pairs and skip the rise between the middle two values.

At stride one the output is (0, 3, 0). At stride two the sampled indices are 0 and 2, leaving (0, 0). Shift the sampling origin by one pixel and the rise returns. Stacking layers extends the set of input positions that can influence a final output. It also changes how often those outputs are sampled, especially when a layer increases stride. These are the two quantities tracked in the receptive-field calculation.

### Self-check

Apply the filter [−1, 1] in the stated order with stride 1 and no padding to [1, 1, 4, 4]. What are the outputs?

- A. [0, 3, 0]

- B. [0, −3, 0]

- C. [2, 5, 8]

- D. [1, 4, 4]

<details>
<summary>Show answer and explanation</summary>

**A. [0, 3, 0]**

The adjacent differences are 1 − 1, 4 − 1 and 4 − 4. Their values are 0, 3 and 0.

</details>

<a name="worked-dl-cnns"></a>

## Three adjacent features can cover seven original pixels

Take a width-three first filter with stride two. Its first three windows cover pixels 0–2, 2–4 and 4–6. A second width-three filter combines those windows. The first gives three pixels and each additional window extends the right edge by two. Adding all three widths would count pixels 2 and 4 twice.

![Input span (px) · Output jump (px) — layer 1 → 3, 2 / layer 2 → 7, 4 / layer 3 → 15, 4](assets/probe-cnns.svg)

Let the second layer also take stride two. The jump doubles after each stride-two layer. The third layer inherits a jump of four and adds eight pixels of span, even if its own stride is one.

Move the windows apart. Count the distinct input positions covered by all three together.

```python
rows = []
span = jump = 1
for kernel, stride in [(3, 2), (3, 2), (3, 1)]:
    span += (kernel - 1) * jump
    jump *= stride
    rows.append((span, jump))
assert rows == [(3, 2), (7, 4), (15, 4)]
print(rows)
```

Change only the final stride to two. The last jump becomes eight, yet a single final unit still spans fifteen pixels. Stride changes the spacing for the *next* layer. With dilation, adjacent taps are farther apart. Multiply the inherited jump by the dilation when extending the span. Gaps inside that span can remain.

<a name="receptive-field"></a>

## Receptive field grows by the distance between taps

Track the effective sampling jump j and receptive field r: start j=1,r=1, then update $r_{\mathrm{new}}=r+(K-1)Dj$ and $j_{\mathrm{new}}=jS$. Three stride-one 3-by-3 layers give a 7-by-7 theoretical receptive field. With equal channel counts, their convolution weights total 27C squared versus 49C squared for one 7-by-7 layer, plus more nonlinearities and intermediate activations. The theoretical field says which input could influence a feature, not how much each pixel actually influences it.

For VGG-16, apply the recurrence separately to every convolution and pool, rather than assuming pooling adds no receptive field. With 3-by-3 stride-one padded convolutions and 2-by-2 stride-two pools, the receptive field after pool5 is 212 pixels with a jump of 32. Counting after conv5_3 gives 196 instead. State exactly which output is measured. For L identical stride-S, dilation-one convolutions, r is $1+(K-1)\sum_{i=0}^{L-1}S^i$; when S=1 this becomes 1+L(K-1).

<a name="start-with-a-case"></a>

## How three small convolutions see a larger region

Three stride-one 3×3 convolutions give a final output a theoretical 7×7 receptive field. The last layer reads nearby features, but those features already contain information from their own neighbours.

![Three small filters see one bigger patch. First layer: 3×3; Second: 5×5; Third: 7×7](assets/dl-cnns-toy.svg)

This matters for small objects. A deep feature may have access to a large input region while being sampled on a coarse grid. Access to the object does not guarantee that its detail survives resizing, downsampling or the learned computation.

Kernel size, stride and feature scale describe different aspects of this process. Keeping them separate helps explain both localization behaviour and compute cost.

### Self-check

How wide is the theoretical receptive field after three 3-wide layers with stride 1 and no dilation?

- A. 7

- B. 9

- C. 3

- D. 5

<details>
<summary>Show answer and explanation</summary>

**A. 7**

The receptive field starts at 1. Each layer adds two input positions at stride 1, so the total is 1 + 3 × 2 = 7.

</details>

## Fully connected and fully convolutional

A dense layer over flattened H-by-W-by-C features can be expressed as an H-by-W convolution with output channels matching the dense outputs, using a consistent weight reshape. A dense operation applied separately at each spatial position corresponds to a 1-by-1 convolution. These are different cases; converting every dense layer to 1-by-1 convolution is not generally correct. The conversion can slide the learned computation over larger inputs but does not guarantee unchanged semantics at different resolutions.

<a name="architecture-ideas-worth-retaining"></a>

## Residual paths add features while bottlenecks reduce the cost of mixing them

Suppose a 3 × 3 layer maps 64 channels to 64 at the same resolution. It needs 36,864 kernel weights. First squeeze 64 channels to 16 at each pixel with a 1 × 1 layer. Filter those 16 channels spatially and expand back to 64. Now the weights total 1,024 + 2,304 + 1,024 = 4,352. You’ve limited the number of features that can exchange information across pixels. Keeping the original 64-channel map alongside this branch lets you add the new features back at corresponding locations.

LeNet/AlexNet illustrate learned hierarchical features and larger-scale training. VGG organizes depth with small filters. Inception combines branches at multiple effective scales. ResNet adds residual paths, easing optimization of deep networks; residual addition requires compatible shapes and may use a projection. DenseNet concatenates features from earlier blocks, changing channel growth and memory. These are design choices about information and gradients, not just year-by-year names.

MobileNet uses depthwise spatial filtering followed by pointwise channel mixing to reduce arithmetic. An ordinary K-by-K layer costs roughly K squared C_in C_out per location, while a depthwise/pointwise pair costs K squared C_in plus C_in C_out. Actual latency depends on kernels, tensor sizes and hardware. EfficientNet coordinates depth, width and resolution scaling instead of independently increasing one dimension. EfficientDet adds a multiscale feature-fusion/detection design; backbone efficiency does not alone determine detection performance.

## Dense outputs and multiscale features

A **fully convolutional network (FCN)** keeps predictions on a spatial grid and can enlarge that grid by upsampling. U-Net combines a downsampling path with an upsampling path and skip features taken directly from earlier layers. A **feature pyramid network (FPN)** combines deeper features with finer-resolution backbone maps. A **lateral connection** carries a backbone map sideways into the pyramid at the same grid resolution. Interpolation creates a denser grid but does not restore measurements already discarded by a coarse feature extractor. For tiny objects, examine input resolution, stride, receptive field, feature fusion and target assignment together.

[![Feature Pyramid Network diagrams showing top-down connections and predictions from multiple pyramid levels.](assets/paper-figures/fpn-fig2.webp)](assets/paper-figures/fpn-fig2.webp)

Original figure from [Lin et al., Feature Pyramid Networks for Object Detection (2017), Fig. 2](https://arxiv.org/abs/1612.03144). Open the image for full size.

<details>
<summary>Read the figure</summary>

In the upper diagram, follow one horizontal arrow and one downward arrow into the right-hand stack. What does each path bring? Then count the prediction arrows in the lower panel.

<details>
<summary>Show answer</summary>

A horizontal lateral connection brings a same-resolution map from the backbone. The downward path brings coarser information after upsampling. The lower panel has three prediction levels in this illustration.

</details>

</details>

## What visual evidence establishes

Activation maps show where a model responds; saliency/gradient maps show sensitivity under a chosen calculation. Neither is automatically a causal explanation. Compare changed inputs, occluded regions and known failure cases. In the cloud-segmentation proposal, specify spectral bands, cloud/shadow definitions and cross-scene evaluation. A pretty mask on a handpicked scene is useful for understanding, while held-out measurements establish generalization.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.github.io/assignments2025/assignment2/](https://cs231n.github.io/assignments2025/assignment2/)

- [https://cs231n.github.io/convolutional-networks/](https://cs231n.github.io/convolutional-networks/)

- [https://cs231n.stanford.edu/slides/2025/lecture_5.pdf](https://cs231n.stanford.edu/slides/2025/lecture_5.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_6.pdf](https://cs231n.stanford.edu/slides/2025/lecture_6.pdf)

- [https://distill.pub/2019/computing-receptive-fields/](https://distill.pub/2019/computing-receptive-fields/)

</details>

<!-- trainee-navigation -->
[← Previous — Neural networks, backpropagation, optimization and reliable training](dl-training.md) · [Next → — Feature maps: what the backbone keeps](dl-feature-maps.md)
<!-- /trainee-navigation -->
