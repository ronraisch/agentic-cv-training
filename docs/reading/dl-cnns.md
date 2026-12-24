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

- [Convolution slides the same learned filter across the image](#convolution-as-a-learned-local-operator)

- [Stride sets the distance between receptive field centres](#receptive-field)

- [Three 3 × 3 layers at stride one can see 7 × 7 pixels](#start-with-a-case)

- [A fully convolutional classifier scores a grid in one pass](#fully-connected-and-fully-convolutional)

- [Residual connections give features a shortcut through a block](#architecture-ideas-worth-retaining)

- [A feature pyramid combines fine locations with coarse context](#dense-outputs-and-multiscale-features)

- [A receptive field shows possible influence. Cover pixels to test actual influence](#what-visual-evidence-establishes)

</details>

<a name="convolution-as-a-learned-local-operator"></a>

## Convolution slides the same learned filter across the image

A convolution applies the same small pattern of weights at many positions. Multiply the numbers under the window by their weights, add the products and record the answer at that position. The resulting grid is a feature map. Sharing the test lets one filter notice an edge anywhere in the image.

![The filter subtracts left from right in both windows. Both responses are three.](assets/atlas/17-0.svg)

Suppose you found a useful test for a bright edge. You subtract the left neighbour from the right one. Would you really want to learn a different subtraction for every possible column?

Slide [−1, 0, 1] across [1, 1, 4, 4]. The first window gives 4 − 1 = 3. The second does too. This reuse of weights is the central economy of convolution. A CNN learns the numbers in the test from data. In common deep-learning implementations the operation uses the kernel as written, technically cross-correlation.

A three-by-three filter on RGB reads 27 values. A bank of 32 filters with one bias each has 32 × 28 = 896 parameters. Double the image width and you double much of the work, while those same 896 parameters still suffice.

Stride tells you how far to move the window each time. Padding extends the boundary. Dilation spaces out the taps inside a window. A width-three kernel with dilation two reads positions 1, 3 and 5. It needs room for five pixels even though it reads only three.

For width W, symmetric padding P, stride S and dilation D, a kernel of width K spans D(K − 1) + 1 positions. Count the legal starting positions. You get floor((W + 2P − D(K − 1) − 1)/S) + 1 outputs. At stride one a shift usually moves the response along with the input away from borders. Strided sampling can give a different answer after a one-pixel shift.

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

<a name="receptive-field"></a>

## Stride sets the distance between receptive field centres

Trace the orange output in the opening down one level. Its three inputs see windows [1, 2, 3], [2, 3, 4] and [3, 4, 5]. Their union contains five positions. When would the same three windows reach seven?

![Each row covers three original pixels. The first and last windows spread apart when the stride doubles.](assets/worked/dl-cnns-0.svg)

Each row covers three original pixels. The first and last windows spread apart when the stride doubles.

### Each kernel step spans the product of earlier strides

Call the current width r and the spacing of its centres in original pixels j. Both start at one. The first input contributes a full width r. Each of the remaining K − 1 inputs moves the right edge by Dj. This gives $r_{\mathrm{new}}=r+(K-1)Dj$. To find the next output centre move S old positions, so $j_{\mathrm{new}}=jS$. Update width before changing the spacing.

At layer ℓ the incoming spacing equals the product of all earlier strides. Add (Kℓ − 1)Dℓ times that product to r. For identical filters without dilation, the answer after L layers is $1+(K-1)\sum_{i=0}^{L-1}S^i$. At stride one the sum is L. For a larger stride it is (Sᴸ − 1)/(S − 1). Dilation can leave holes inside this span.

```python
def spans(layers):
    width = jump = 1
    for kernel, stride, dilation in layers:
        width += (kernel-1) * dilation * jump
        jump *= stride
        yield width

for stride in [1, 2]:
    print(list(spans([(3, stride, 1)] * 3)))
print(list(spans([(5, 2, 1), (3, 1, 1)])))
```

```text
[3, 5, 7]
[3, 7, 15]
[5, 9]
```

### Include the pooling layers when counting VGG-16’s receptive field

Group the convolutions into blocks of 2, 2, 3, 3 and 3. Each width-three convolution adds 2j. Each width-two, stride-two pool adds j and doubles j. Widths after successive pools are 6, 16, 44, 100 and 212. Stop at conv5_3 and you get 196. Both answers have a perfectly good layer attached to them.

<a name="start-with-a-case"></a>

## Three 3 × 3 layers at stride one can see 7 × 7 pixels

Watch the bottom row. At stride one each new layer brings in two more input pixels. At stride two the gaps double, so the widths run through 3, 7 and 15.

![Follow the highlighted output down to the input. Three layers reach seven pixels at stride one and fifteen at stride two.](assets/field.gif)

Follow the highlighted output down to the input. Three layers reach seven pixels at stride one and fifteen at stride two.

At constant channel width C, three 3 × 3 convolutions cost 27C² weights. A single 7 × 7 layer costs 49C². Both span seven pixels at stride one. The stack can add nonlinear decisions between filters, though it also creates intermediate maps. Time both on the shapes you’ll actually use.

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

<a name="fully-connected-and-fully-convolutional"></a>

## A fully convolutional classifier scores a grid in one pass

A fully convolutional network (FCN) can report a grid of answers. A classifier that flattens a fixed grid into a single list expects exactly that many entries. Could we reuse its learned weights on a larger photograph without cutting the photograph into hundreds of overlapping crops?

Take a classifier whose last feature grid is 7 × 7 × C. A dense unit has one weight per position and channel. Arrange those same numbers as a 7 × 7 filter. It gives the same one number on the original map. On a 9 × 9 map it fits at three positions along each axis. You just turned a classifier into a sliding predictor with nine answers.

![Slide a seven-by-seven classifier across a nine-by-nine feature map. The nine possible top-left corners give nine scores.](assets/worked/dl-cnns-1.svg)

Slide a seven-by-seven classifier across a nine-by-nine feature map. The nine possible top-left corners give nine scores.

Subsequent dense operations that act only on the vector at each location can become 1 × 1 convolutions. A fully convolutional network keeps this spatial layout. Each output knows which neighbourhood it came from, an excellent property when someone asks where the vehicle is.

<a name="architecture-ideas-worth-retaining"></a>

## Residual connections give features a shortcut through a block

Read model diagrams by asking which expense each design tries to avoid. LeNet and AlexNet build recognition through repeated local filters. VGG stacks small kernels. Inception asks several scales in parallel and often squeezes the channel count with a 1 × 1 projection first.

| Channel | Input | Correction | Residual sum |
| --- | --- | --- | --- |
| Channel A | 4 | −1 | 3 |
| Channel B | 2 | 0 | 2 |

A ResNet block learns a correction and adds its input back, using a projection when shapes differ. A gradient can travel along the shortcut. DenseNet concatenates earlier features so a later layer can reuse them. Addition keeps width fixed when the inputs match. Concatenation makes the next layer wider.

For C inputs and M outputs, ordinary 3 × 3 convolution uses 9CM weights. MobileNet can filter each channel independently and then mix channels for 9C + CM. That ratio is 1/M + 1/9. An inverted residual block expands width, filters and projects back. Actual speed depends on kernels and memory traffic.

EfficientNet coordinates depth, width and resolution. Double both channel counts inside a conventional block and arithmetic grows about fourfold. Double both spatial dimensions too and it grows another fourfold. EfficientDet also changes feature fusion and the detector. Check the whole system before crediting the backbone.

<a name="dense-outputs-and-multiscale-features"></a>

## A feature pyramid combines fine locations with coarse context

An early feature can mark the edge of a truck with exquisite precision and equal enthusiasm for a painted parking line. A deep feature may recognize the truck but place it only approximately. How do we give the classifier both clues?

A feature pyramid network (FPN) projects a fine backbone map to a compatible width and adds an upsampled deeper map. Locate the lateral connection in the paper figure. U-Net also passes fine features into a decoder, often concatenating them. An FCN can upsample a grid of class scores to produce an image-sized answer. The source of fine detail matters more than the final dimensions.

[![Feature Pyramid Network diagrams showing top-down connections and predictions from multiple pyramid levels.](assets/paper-figures/fpn-fig2.webp)](assets/paper-figures/fpn-fig2.webp)

Original figure from [Lin et al., Feature Pyramid Networks for Object Detection (2017), Fig. 2](https://arxiv.org/abs/1612.03144). Open the image for full size.

**Read the figure**

Cover the horizontal arrows in the upper panel. Which information would the right-hand maps now have to recover from a coarser grid?

<details>
<summary>Show answer</summary>

The lateral arrows supply features at the resolution of each level. The top-down path upsamples a coarser representation. Without the lateral input the decoder loses direct access to fine features such as a narrow roof edge. The lower drawing shows three places where a prediction is made.

</details>

<a name="what-visual-evidence-establishes"></a>

## A receptive field shows possible influence. Cover pixels to test actual influence

The calculation above says which pixels could matter. To learn which ones mattered for this particular car, compare a channel map, a gradient of its class score and a set of occlusion tests. A bright feature may have redundant neighbours or a saturated downstream activation.

| Same classifier | Score |
| --- | --- |
| Full crop | 0.91 |
| Truck hidden | 0.89 |
| Road hidden | 0.18 |

Cover the car, then an equal patch of road. Repeat with different replacement values. A black square adds an edge of its own. When you report the result, name the measured layer and distinguish the theoretical span from the change you actually saw.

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
