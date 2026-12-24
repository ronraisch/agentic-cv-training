# CNNs, receptive fields and efficient architecture families

<!-- trainee-navigation -->
[← Previous — Neural networks, backpropagation, optimization and reliable training](dl-training.md) · [Next → — Feature maps: what the backbone keeps](dl-feature-maps.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Two filters each read three pixels. How many input pixels can influence the top cell?

![One output reads three hidden cells. Their three overlapping input windows include repeated pixels.](assets/openings/dl-cnns.svg)

Trace every path down from the orange dot. Count each input pixel only once.

<details>
<summary>Check your prediction</summary>

Nine connections reach the input row, but only five different pixels do. Mark the leftmost and rightmost pixel and count once across. That is the trick behind the receptive-field formula.

</details>

Follow one image through a filter, a spatial grid and a task head in [Feature maps: what the backbone keeps](dl-feature-maps.md).

For a shape-by-shape walkthrough, see the chapters on [classification](dl-classification-head.md), [detection](dl-detection-head.md) and [segmentation heads](dl-segmentation-head.md).

<details>
<summary>Jump to a concept</summary>

- [Convolution as a learned local operator](#convolution-as-a-learned-local-operator)

- [Receptive field](#receptive-field)

- [Fully connected and fully convolutional](#fully-connected-and-fully-convolutional)

- [Architecture ideas worth retaining](#architecture-ideas-worth-retaining)

- [Dense outputs and multiscale features](#dense-outputs-and-multiscale-features)

- [What visual evidence establishes](#what-visual-evidence-establishes)

</details>

## Convolution as a learned local operator

Mark a pixel on a long row. You’re going to trace one output backwards through a convolutional neural network, or CNN. Ignore the ends of the row so padding never enters the calculation.

What is a convolution? Slide a small grid of weights over the input and add the weighted values at each location. In a CNN the model learns those weights.

A learned filter uses the same weights at every position. With three taps it reads a left neighbour, a centre and a right neighbour. In an image, a 3 × 3 filter reads a square and combines contributions across input channels.

Slide [−1, 0, 1] across [1, 1, 4, 4]. The two valid windows each give 3. For a horizontal RGB filter, each spatial weight becomes three weights, one per channel. Sum over space and channels and add a bias. A bank of 32 filters of size 3 × 3 on RGB therefore has 32 × (27 + 1) = 896 parameters with biases, regardless of image size.

For an input width W, symmetric padding P, kernel K, dilation D and stride S, the filter spans D(K − 1) + 1 positions. Count the valid starting points to get floor((W + 2P − D(K − 1) − 1)/S) + 1 outputs. A stride-one filter shifts with the input away from borders. Strided sampling can change its response after a one-pixel shift.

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

## Receptive field

Call the receptive field width r and the distance between neighbouring centres in original pixels j. Start with r = j = 1. A kernel of width k spans k − 1 gaps between centres. Add those gaps to the previous width. Then multiply the spacing by stride s. Thus r′ = r + (k − 1)j and j′ = sj for unit dilation.

### Derive the recurrence

Suppose one previous output covers r pixels and consecutive centres are j pixels apart. A dilated filter reads centres jD apart. The first contributes its full width. The remaining K − 1 centres extend the far edge by jD each. Hence $r_{\mathrm{new}}=r+(K-1)Dj$. The next output moves S old positions, so $j_{\mathrm{new}}=jS$. Update the width using the old spacing before changing it.

At layer ℓ the incoming spacing is the product of all earlier strides. Add (Kℓ − 1)Dℓ times that product for each layer to the initial width one. For repeated identical undilated filters this gives $1+(K-1)\sum_{i=0}^{L-1}S^i$. With S greater than one the sum becomes (Sᴸ − 1)/(S − 1). With S = 1 each of L terms equals one. Dilation can leave gaps inside the bounding span.

### Count the pooling layers too

Check VGG-16 by grouping its convolutions into blocks of 2, 2, 3, 3 and 3. Each 3 × 3 convolution adds 2j. Each 2 × 2 pool adds j and doubles j. Widths from pool1 through pool5 are 6, 16, 44, 100 and 212. The last convolution ends at 196 because the final pool contributes another 16.

<a name="start-with-a-case"></a>

## How three small convolutions see a larger region

At stride one, each width-three layer adds two. The widths go 1, 3, 5, 7. A width-five layer adds four each time. At stride two the gaps double after each layer, so three width-three layers give 3, 7, 15. The last step adds two gaps of four.

![Follow the highlighted output down to the input. Three layers reach seven pixels at stride one and fifteen at stride two.](assets/field.gif)

Follow the highlighted output down to the input. Three layers reach seven pixels at stride one and fifteen at stride two.

Compare three stride-one 3 × 3 layers with one 7 × 7 layer at constant channel width C. Both can see a seven-pixel square. Ignoring biases, the stack costs 27C² weights and the single filter costs 49C². Intervening activations let the stack represent nonlinear relationships. Its extra intermediate maps also consume memory. Equal receptive field tells you neither the learned response nor the runtime.

![Three small filters see one bigger patch. First layer: 3×3; Second: 5×5; Third: 7×7](assets/dl-cnns-toy.svg)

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

Flattening a fixed grid into one vector lets a fully connected layer assign a different weight to every position. A fully convolutional network keeps the grid and applies shared calculations across it. A 1 × 1 filter can classify each cell using all its channels.

A linear layer reading a 7 × 7 × C tensor has one weight for each position and channel per output. Reshape those weights into 7 × 7 filters and the same calculation produces one spatial result on that input. Apply the filters to a 9 × 9 map without padding and you obtain a 3 × 3 grid of overlapping predictions. Later linear layers on the output vector can become 1 × 1 convolutions.

## Architecture ideas worth retaining

A residual block adds a learned correction to its input, giving gradients a direct path. A depthwise separable block first filters channels independently and then mixes them with a 1 × 1 convolution. These choices solve different problems.

LeNet and AlexNet illustrate how learned local filters build increasingly complex patterns. VGG repeats small kernels. Inception processes several scales in parallel, often using 1 × 1 projections to reduce cost. ResNet adds a shortcut, projecting when shapes differ. DenseNet concatenates earlier features so later layers can reuse them, increasing the number of stored channels.

For C input and M output channels, a conventional 3 × 3 filter bank costs 9CM weights. MobileNet’s depthwise step costs 9C and its pointwise mixer costs CM. The ratio is 1/M + 1/9. Actual speed depends on memory access and available kernels. An inverted residual block expands channels, filters them separately and projects them back to a narrow representation.

EfficientNet scales depth, width and resolution together. Doubling width in a conventional interior convolution roughly quadruples arithmetic because both channel counts grow. Doubling both spatial dimensions adds another factor of four. EfficientDet also scales its detector and feature fusion. Time the entire model before attributing a speedup to its backbone.

## Dense outputs and multiscale features

A feature pyramid combines fine grids that preserve location with coarse grids that see more context. For a five-pixel vehicle, compare the finest available grid with the last grid before deciding where to attach a detector.

A fully convolutional network (FCN) for segmentation can enlarge coarse class scores to image size. U-Net also passes fine encoder features directly to corresponding decoder levels. In a feature pyramid network (FPN), a lateral projection adjusts the backbone channel count and an upsampled deeper map brings context. Add them at compatible spatial sizes and refine the result with a convolution.

Follow one boundary through the pyramid. A shallow feature can preserve a narrow edge but confuse it with a road marking. A deeper feature may identify a truck but localize its edge poorly. Compare scores with and without the fine connection at the same input scale.

[![Feature Pyramid Network diagrams showing top-down connections and predictions from multiple pyramid levels.](assets/paper-figures/fpn-fig2.webp)](assets/paper-figures/fpn-fig2.webp)

Original figure from [Lin et al., Feature Pyramid Networks for Object Detection (2017), Fig. 2](https://arxiv.org/abs/1612.03144). Open the image for full size.

**Read the figure**

Cover the horizontal arrows in the upper panel. Which information would the right-hand maps now have to recover from a coarser grid?

<details>
<summary>Show answer</summary>

The lateral arrows supply features at the resolution of each level. The top-down path upsamples a coarser representation. Without the lateral input the decoder loses direct access to fine features such as a narrow roof edge. The lower drawing shows three places where a prediction is made.

</details>

## What visual evidence establishes

The calculation gives the largest possible span. To see which pixels actually influenced a score on one example, perturb small regions and measure the score change. Repeat across several images.

An activation map describes what responded. A gradient describes local sensitivity of a chosen score. An occlusion experiment measures how that score changes after replacing a region. The three can disagree because a feature may be redundant or saturated. Repeat the occlusion with different replacement values and include an equally sized background patch. A black square can introduce an artificial edge of its own.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.github.io/assignments2025/assignment2/](https://cs231n.github.io/assignments2025/assignment2/)

- [https://cs231n.github.io/convolutional-networks/](https://cs231n.github.io/convolutional-networks/)

- [https://cs231n.stanford.edu/slides/2025/lecture_5.pdf](https://cs231n.stanford.edu/slides/2025/lecture_5.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_6.pdf](https://cs231n.stanford.edu/slides/2025/lecture_6.pdf)

- [https://distill.pub/2019/computing-receptive-fields/](https://distill.pub/2019/computing-receptive-fields/)

</details>

**Try it yourself**

Use a width-five layer at stride two followed by width three at stride one. What are the final width and spacing?

<details>
<summary>Check my reasoning</summary>

The first layer gives r = 5 and j = 2. The second adds two gaps of two. Final width is 9 and spacing is 2.

</details>

<!-- trainee-navigation -->
[← Previous — Neural networks, backpropagation, optimization and reliable training](dl-training.md) · [Next → — Feature maps: what the backbone keeps](dl-feature-maps.md)
<!-- /trainee-navigation -->
