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

- [One 5×5 filter or two 3×3 filters?](#pixel-paths)

- [Fully connected and fully convolutional](#fully-connected-and-fully-convolutional)

- [Residual paths add features while bottlenecks reduce the cost of mixing them](#architecture-ideas-worth-retaining)

- [Dense outputs and multiscale features](#dense-outputs-and-multiscale-features)

- [What visual evidence establishes](#what-visual-evidence-establishes)

</details>

## Convolution as a learned local operator

What is a convolution? A convolutional neural network (CNN) learns small grids of weights called filters or kernels. At each location multiply the weights by the values underneath and add. Training changes the weights. Moving the filter leaves them alone.

### Slide the same question across the image

Take three neighboring grayscale values (20, 20, 80). A filter with weights (−1, 0, 1) multiplies corresponding entries and sums them. The result is 60. Apply the same weights to (20, 20, 20) and the result is zero. This filter responds where brightness changes along the row.

Try (20, 80, 20). Even with the bright middle pixel, the answer is zero. The two ends agree and the middle weight is zero. Being inside a window is no guarantee of influence.

One filter produces one grid of responses, called an output channel. A second filter could give the middle pixel a large weight. Later layers can combine these channels. Learning the same local rule for every position gives the model a built-in preference for patterns that repeat across an image.

### One edge detector applied across a row

Take the row `[1, 1, 4, 4]` and weights `[-1, 1]`. Apply them in the written order as common CNN layers do. Technically this is cross-correlation. Flipping the filter first would reverse the sign. Predict which pair will be skipped if you start at pixel zero and move two pixels at a time.

A step of one pixel (stride one) gives (0, 3, 0). At stride two the windows start at 0 and 2, leaving (0, 0). Start at 1 instead and the rise returns. We moved the sampling grid without changing a single weight.

### How many windows fit?

Along one axis, K weights spaced D pixels apart span 1 + D(K − 1) pixels. D is the dilation. Pad both ends of a row of length H with P extra entries each. Subtract the span from H + 2P to get the last legal start on the padded row. Divide by stride S, round down and count the start at zero too. For a filter that fits, the result is `floor((H+2P-D(K-1)-1)/S)+1`. Repeat independently for height and width.

<details>
<summary>Keep the four pixels and stride two. What changes with dilation two and no padding?</summary>

Two weights now span three pixels. Only start 0 fits. It reads pixels 0 and 2 and returns 4 − 1 = 3. Pixel 1 lies inside the span but contributes nothing.

</details>

For an ordinary 2D layer (groups=1), each output filter covers all input channels. A 3 × 3 RGB filter uses 27 weights. Eight such filters need 216 weights, plus eight optional biases. In general that’s K_h × K_w × C_in × C_out weights. A larger image reuses those weights but produces more activations to store and move.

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

The **receptive field** describes which input pixels can reach one output. The **jump** measures how far its neighbor moves in original pixels. Take a width-three first filter with stride two. Its first three windows cover pixels 0–2, 2–4 and 4–6. A second width-three filter combines those windows. The first gives three pixels and each additional window extends the right edge by two. Adding all three widths would count pixels 2 and 4 twice.

![Windows 0–2, 2–4 and 4–6 cover seven distinct pixels. Each window after the first extends the span by two.](assets/probe-cnns.svg)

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

Track the effective sampling jump j and receptive field r: start j=1,r=1, then update $`r_{\mathrm{new}}=r+(K-1)Dj`$ and $`j_{\mathrm{new}}=jS`$. Three stride-one 3-by-3 layers give a 7-by-7 theoretical receptive field. With equal channel counts, their convolution weights total 27C squared versus 49C squared for one 7-by-7 layer, plus more nonlinearities and intermediate activations. The theoretical field says which input could influence a feature, not how much each pixel actually influences it.

Try VGG-16. Its five blocks contain 2, 2, 3, 3 and 3 convolutions respectively. Each ends with max pooling, which keeps the maximum in each window. Include those windows too. With 3-by-3 stride-one padded convolutions and 2-by-2 stride-two pools, the spans after successive pools are 6, 16, 44, 100 and 212 pixels. The final jump is 32. Counting after conv5_3 gives 196 instead. State exactly which output is measured. For L identical stride-S, dilation-one convolutions, r is $`1+(K-1)\sum_{i=0}^{L-1}S^i`$; when S=1 this becomes 1+L(K-1).

<a name="start-with-a-case"></a>

## How three small convolutions see a larger region

Three stride-one 3×3 convolutions give a final output a theoretical 7×7 receptive field. The last layer reads nearby features, but those features already contain information from their own neighbours.

![Three small filters see one bigger patch. First layer: 3×3; Second: 5×5; Third: 7×7](assets/dl-cnns-toy.svg)

This matters for small objects. A deep feature may have access to a large input region while being sampled on a coarse grid. Access to the object does not guarantee that its detail survives resizing, downsampling or the learned computation.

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

<a name="pixel-paths"></a>

## One 5×5 filter or two 3×3 filters?

Light up one pixel in an otherwise dark 5×5 patch. Move it from the corner to the centre. Will the output change? Compare two networks with one channel throughout, stride one, no padding, no bias and no activation. Set every weight to one.

The large filter sums the patch once. Either pixel gives **1**. The first small filter produces a 3×3 map. Its nine overlapping windows all include the centre, but only one includes the top left corner. Summing the map gives **9** for the centre and **1** for the corner.

![Each entry gives the response to a unit pixel there. The large filter gives one everywhere. The stack gives one at the corners and nine at the centre.](assets/cnn-pixel-paths.svg)

Each square represents a separate experiment. The number counts routes from that pixel to the same output.

### What happens if each filter takes an average?

Both networks preserve a constant image. The direct filter gives every pixel weight **1/25**. Each route through the stack contributes (1/9) × (1/9) = 1/81. The centre gets **9/81** and a corner gets **1/81**. For the pixel immediately to the right of centre, three rows of windows and two columns cover it, giving 6/81.

```python
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

for pixel in [(0, 0), (2, 2), (2, 3)]:
    x = np.zeros((5, 5))
    x[pixel] = 1
    windows = sliding_window_view(x, (3, 3))
    hidden = windows.mean(axis=(-2, -1))
    print(pixel, x.mean(), round(hidden.mean(), 4))
# (0, 0) 0.04 0.0123
# (2, 2) 0.04 0.1111
# (2, 3) 0.04 0.0741
```

With learned filters, each route contributes the *product* of its two weights. Products can cancel or vanish. To measure local influence on a trained network, change one pixel slightly and measure the output change per unit perturbation. The receptive field tells you where to look. The weights and activations determine what you will find.

### Can the stack learn every 5×5 filter?

Without activations, the two layers collapse to one linear filter. A direct kernel lets you pick 25 coefficients independently. The stack uses 18 weights, but doubling the first filter and halving the second preserves every product. The resulting family has **17 independent dimensions** at a typical pair of filters.

<details>
<summary>Why exactly 17 dimensions if the linear span is 25?</summary>

For any nonzero result, divide the first filter by one of its nonzero taps and multiply the second by the same number. Fixing that tap to one leaves 8 + 9 free numbers. Each output coefficient is a polynomial in them, so the family has dimension at most 17.

To see that 17 directions are possible, give the first filter a single one at the top left and the second a single one at the bottom right. Varying the first filter alone changes the bottom right 3×3 block of the effective kernel. Varying the second alone changes the top left 3×3 block. They overlap only at the centre, giving 9 + 9 − 1 = 17 independent directions of small change.

Now choose any one pixel in the 5×5 patch. Pick a window that contains it and use one tap in each filter to select the pixel and then its window. Set those taps to one and all others to zero. This realizes each of the 25 single-pixel selectors, or delta kernels, separately. Their **linear span** contains every 5×5 kernel because we can add arbitrary weighted copies. One narrow stack cannot set all 25 coefficients independently.

</details>

### What do extra channels and activations buy?

With one input and one output, two hidden channels let the second layer add two independently filtered results. That costs 9 × 2 + 2 × 9 = **36 weights**, already above 25. Four hidden channels suffice to reproduce any 5×5 kernel. Use the second layer to select the four corner windows, one per channel. In the first layer assign each desired coefficient to one covering window and set duplicate entries to zero.

Insert a ReLU between the two layers and keep only the centre tap of each filter at one, with all other taps zero. The stack returns 0 for a centre value of −1 and 1 for +1. A linear filter would have to give opposite outputs. Now the input itself determines which routes carry a signal.

On a large image with equal width C throughout and padding that preserves resolution, two layers use 18C² multiply-adds per spatial location versus 25C² for the direct layer. The stack also produces an intermediate map. For the single unpadded patch above, it actually uses 9 × (9 + 1) = 90 multiply-adds versus 25. Check the map sizes and measure latency on the intended device before choosing.

## Fully connected and fully convolutional

A dense layer over flattened H-by-W-by-C features can be expressed as an H-by-W convolution with output channels matching the dense outputs, using a consistent weight reshape. A dense operation applied separately at each spatial position corresponds to a 1-by-1 convolution. These are different cases; converting every dense layer to 1-by-1 convolution is not generally correct. The conversion can slide the learned computation over larger inputs but does not guarantee unchanged semantics at different resolutions.

<a name="architecture-ideas-worth-retaining"></a>

## Residual paths add features while bottlenecks reduce the cost of mixing them

Suppose a 3 × 3 layer maps 64 channels to 64 at the same resolution. It needs 36,864 kernel weights. First squeeze 64 channels to 16 at each pixel with a 1 × 1 layer. Filter those 16 channels spatially and expand back to 64. Now the weights total 1,024 + 2,304 + 1,024 = 4,352. You’ve limited the number of features that can exchange information across pixels. Keeping the original 64-channel map alongside this branch lets you add the new features back at corresponding locations.

If the new branch produces zeros, what reaches the next block? ResNet adds the original map, so it passes through unchanged and gradients have a direct path back. If the shapes differ, a projection can align them first. DenseNet concatenates earlier features instead. Joining two 64-channel maps gives 128 channels to store and read. Inception uses parallel branches to collect evidence at different scales. LeNet and AlexNet illustrate learning a hierarchy of features at different training scales. VGG builds depth by repeating small filters.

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
