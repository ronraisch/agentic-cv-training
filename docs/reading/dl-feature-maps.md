# Feature maps: what the backbone keeps

<!-- trainee-navigation -->
[← Previous — CNNs, receptive fields and efficient architecture families](dl-cnns.md) · [Next → — Detection, segmentation, OCR and the retained paper families](dl-detection.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The car moved. Which number noticed?

![Two four-by-four maps each have one bright cell of value 12 at different positions. Both average to 0.75.](assets/openings/dl-feature-maps.svg)

Only one cell responds to the car. Imagine passing just the mean to the part of the network that draws boxes.

<details>
<summary>Check your prediction</summary>

The number 0.75 is correct in both images, yet the car crossed the entire tile. A detector needs access to the grid before that information disappears.

</details>

<details>
<summary>Jump to a concept</summary>

- [One feature map records where a learned pattern fires](#read-a-feature-map)

- [Each filter turns a neighbourhood into one number](#how-the-map-is-made)

- [Stride 16 puts neighbouring cells 16 input pixels apart](#stride-and-receptive-field)

- [Global averaging can dilute a tiny truck’s strongest response](#maps-in-network-design)

- [Transfer learning starts by choosing which grid to borrow](#transfer-learning)

- [Remove the vehicle to see whether the embedding recognises the road](#inspect-before-interpreting)

- [Trace a backbone backwards to the last grid with enough detail](#sources)

</details>

<a name="read-a-feature-map"></a>

## One feature map records where a learned pattern fires

Go back to the two grids in the opening. We know the bright spot moved. The average insists nothing happened. What else could we have saved?

A feature map is a grid of responses to a learned test. The backbone is the part of the network that produces these grids. A head reads them to answer a particular question, such as “where are the cars?”

Suppose a backbone turns a 256 × 256 tile into 64 grids of 32 × 32 numbers. In PyTorch a batch of one might read (1, 64, 32, 32). Freeze the second index and you get a picture of where one response is strong. Freeze the last two indices instead and you get a 64-number description of one neighbourhood. People call both the stack and its individual slices feature maps. Check the shape when you hear the term.

![Read across a single sheet for a spatial response. Read through the stack at the gold square for one vector.](assets/worked/dl-feature-maps-0.svg)

Read across a single sheet for a spatial response. Read through the stack at the gold square for one vector.

A location has a vector. A channel has a spatial pattern. Neither comes with a human name. To discover what a channel responds to, inspect it across very different scenes.

| Read along | Example in a 64 × 32 × 32 map | Question it can help answer |
| --- | --- | --- |
| One channel across all positions | 32 × 32 numbers | Where does this particular learned response light up? |
| All channels at one position | 64 numbers | What evidence does the network store around here? |
| All channels and all positions | 64 × 32 × 32 numbers | What spatial evidence is available to the next layer? |
| Average each channel over the grid | 64 numbers | What evidence is present overall? |

<a name="how-the-map-is-made"></a>

## Each filter turns a neighbourhood into one number

Let’s manufacture two channels so we actually know their names. Put the row [10, 10, 40, 40] under a two-pixel window. At each step compute the difference between neighbours and their sum. One answers “did brightness change?” The other answers “how bright is the pair?”

```python
import numpy as np

row = np.array([10, 10, 40, 40])
windows = np.lib.stride_tricks.sliding_window_view(row, 2)
filters = np.array([[-1, 1], [1, 1]])
print(filters @ windows.T)  # channels × positions
```

The first row of the result is [0, 30, 0]. The second is [20, 50, 80]. Read the middle column vertically. The next layer receives [30, 50], evidence of an edge at a particular brightness. A 1 × 1 convolution could mix those two numbers at each location. A wider filter could also compare that edge to its neighbours.

![An input row 10, 10, 40, 40 yields a difference channel 0, 30, 0 and a sum channel 20, 50, 80.](assets/dl-feature-map-edge.svg)

<a name="stride-and-receptive-field"></a>

## Stride 16 puts neighbouring cells 16 input pixels apart

Take a deeper layer with stride 16. Its adjacent centres are 16 original pixels apart even if their receptive fields overlap by a hundred. Shift an eight-pixel car by eight pixels and it can land halfway between the old centres. It may affect several responses and still be difficult to separate from a second car.

![Grid centres are 16 pixels apart even when their 31-pixel receptive fields overlap.](assets/atlas/18-2.svg)

To trace exact positions, track the first centre as well as the spacing. A filter of effective width k and left padding p shifts the first centre by ((k − 1)/2 − p) times the old spacing. Even widths can move it half a step. Draw those centres over the original crop before assuming a heatmap aligns.

<a name="maps-in-network-design"></a>

## Global averaging can dilute a tiny truck’s strongest response

Imagine one channel reads 12 on the car and zero on every other cell of a 32 × 32 grid. Mean pooling gives less than 0.012. Max pooling keeps the full 12. Try the following with one and two cars.

![One active cell in 1,024 dominates max pooling but contributes only 12 divided by 1,024 to the mean.](assets/atlas/18-3.svg)

```python
for cars in [1, 2]:
    grid = [12] * cars + [0] * (1024 - cars)
    print(cars, sum(grid)/len(grid), max(grid))
```

```text
1 0.01171875 12
2 0.0234375 12
```

The maximum can survive a second identical car without changing. The mean notices extra activity but can’t locate it. A box head can preserve the full grid, and a boundary decoder can borrow finer features. For retrieval, pool inside a candidate if the surrounding scene would otherwise dominate.

| Task | What to keep | What the head does |
| --- | --- | --- |
| Classify a crop | One pooled vector | Produce scores per class |
| Detect objects | Spatial features, often several grid strides | Predict boxes at grid cells |
| Segment a boundary | Spatial features and a route back to fine detail | Decode class scores per location |
| Search by a proposed object | One vector per crop or pooled region | Rank by similarity and inspect what the chosen crop contains |

<a name="transfer-learning"></a>

## Transfer learning starts by choosing which grid to borrow

Transfer learning lets us borrow these grids. Freeze the encoder, fit the same small classifier on different layers and keep the support examples fixed. An earlier layer might preserve a narrow roof edge. A later one might recognize the surrounding depot. Compare both on new locations.

| Input shape | Stride | Grid |
| --- | --- | --- |
| 512 × 512 | 8 | 64 × 64 |
| 512 × 512 | 32 | 16 × 16 |

If you cache the vectors, save which checkpoint, layer, normalization, crop, pooling and dtype produced them. Changing crop margins changes the representation. Unfreezing the encoder makes the old cache stale. In PyTorch, freezing gradients leaves BatchNorm running statistics free to change in training mode. Check the same crop alone and in a batch.

- **Start with a frozen probe.** Train a small head on a fixed representation. Compare pooled vectors for classification, or compare a dense head on a fine versus coarse map for localization. Use the same split, crop size and evaluation rule. A good result shows that the head can read useful information from the fixed representation.

- **Change one input to the head.** If background dominates truck retrieval, compare tighter crops with the same encoder. If the mask boundary disappears on the final grid, compare an intermediate map or a skip connection. Look at the same hard cases on both variants.

- **Adapt the backbone when you need to change the representation.** Compare a frozen backbone with partial fine-tuning or adapters. A gain suggests the new training signal helps adapt the representation or its interaction with the head. Keep a separate validation scene set and measure the cost of training and inference.

<a name="inspect-before-interpreting"></a>

## Remove the vehicle to see whether the embedding recognises the road

Compare a tight vehicle crop, a wider crop with the same vehicle and the empty road next door. Retrieve neighbours from different acquisitions using the same normalization. If the last two queries agree, cover the road and repeat. Plot retrieval success against native vehicle width and against shifts of a few pixels. These controls help separate a background shortcut from sensitivity to the sampling grid.

| Example search | Top match |
| --- | --- |
| Vehicle on road | road A |
| Vehicle alone | truck B |
| Road alone | road A |

### Self-check

You have a 32 × 32 feature grid and a global mean of that grid. Which output can you still use to check whether the car was on the left or the right? Would bilinear upsampling of the global vector recover that evidence?

<details>
<summary>Show answer and explanation</summary>

Use the 32 × 32 grid. It has separate spatial entries. The global mean mixes the positions and does not preserve an explicit grid, so upsampling cannot reconstruct it.

</details>

<a name="sources"></a>

## Trace a backbone backwards to the last grid with enough detail

Read a backbone diagram from the task end. Circle the last place you could recover a feature’s row and column. If the product asks you to draw a box and your exported file contains only the mean, you now know exactly which earlier tensor to request.

| Need | Last usable output |
| --- | --- |
| Where? | spatial grid |
| Present? | pooled vector |

- [Dive into Deep Learning: input and output channels](https://d2l.ai/chapter_convolutional-neural-networks/channels.html)

- [Distill: computing receptive fields](https://distill.pub/2019/computing-receptive-fields/)

- [Distill: feature visualization](https://distill.pub/2017/feature-visualization/) and [the building blocks of interpretability](https://distill.pub/2018/building-blocks/)

- [CS231n: transfer learning](https://cs231n.github.io/transfer-learning/) and [visualizing CNN activations](https://cs231n.github.io/understanding-cnn/)

- [Yosinski et al.: how transferable are features?](https://yosinski.com/transfer) and [Keras: transfer learning and fine-tuning](https://keras.io/guides/transfer_learning/)

**Try it yourself**

Can a global average distinguish two maps that differ only by a permutation of positions?

<details>
<summary>Check my reasoning</summary>

No. Every channel sum stays the same, so the pooled vectors coincide.

</details>

<!-- trainee-navigation -->
[← Previous — CNNs, receptive fields and efficient architecture families](dl-cnns.md) · [Next → — Detection, segmentation, OCR and the retained paper families](dl-detection.md)
<!-- /trainee-navigation -->
