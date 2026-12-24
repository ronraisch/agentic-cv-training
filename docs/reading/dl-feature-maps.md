# Feature maps: what the backbone keeps

<!-- trainee-navigation -->
[← Previous — CNNs, receptive fields and efficient architecture families](dl-cnns.md) · [Next → — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md)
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

- [What one entry means](#read-a-feature-map)

- [Make a map by sliding one filter](#how-the-map-is-made)

- [Where is a cell looking?](#stride-and-receptive-field)

- [Design backward from the answer you need](#maps-in-network-design)

- [Transfer learning: borrow the representation that fits the job](#transfer-learning)

- [Look at what the representation keeps](#inspect-before-interpreting)

- [Further reading](#sources)

</details>

<a name="read-a-feature-map"></a>

## What one entry means

A 5 × 8 car sits inside a 256 × 256 tile. The network turns the tile into a 16 × 16 grid with 384 numbers at each location. Could one of those numbers still tell you a car was there?

A feature map stores responses indexed by location and channel. At one grid position, read all 384 channels together as a description of a neighbourhood. Reading one channel across positions shows where that response is strong.

Read a tensor shaped (1, 64, 32, 32) as one image represented by 64 grids. Hold the channel fixed and scan the 1,024 positions to see where a response occurs. Hold a position fixed and read its 64 values to get the vector a local classifier receives. A single bright channel may participate in several concepts. Check multiple images before naming it after a particular object.

| Read along | Example in a 64 × 32 × 32 map | Question it can help answer |
| --- | --- | --- |
| One channel across all positions | 32 × 32 numbers | Where does this particular learned response light up? |
| All channels at one position | 64 numbers | What evidence does the network store around here? |
| All channels and all positions | 64 × 32 × 32 numbers | What spatial evidence is available to the next layer? |
| Average each channel over the grid | 64 numbers | What evidence is present overall? |

<a name="how-the-map-is-made"></a>

## Make a map by sliding one filter

Slide [−1, 0, 1] over [2, 2, 8, 8]. The first window gives 8 − 2 = 6 and the second also gives 6. A constant region gives zero. Even this simple filter exchanges exact brightness for information about change.

The code forms three overlapping windows from four samples. Their pairs are (10, 10), (10, 40) and (40, 40). The difference filter returns [0, 30, 0]. The sum filter returns [20, 50, 80]. Together the two channels describe both local contrast and brightness. Each column of the result corresponds to one position, so the middle column is [30, 50]. A later 1 × 1 layer can mix those two features without reading a new neighbour.

![An input row 10, 10, 40, 40 yields a difference channel 0, 30, 0 and a sum channel 20, 50, 80.](assets/dl-feature-map-edge.svg)

```python
import numpy as np

row = np.array([10, 10, 40, 40])
windows = np.lib.stride_tricks.sliding_window_view(row, 2)
filters = np.array([[-1, 1], [1, 1]])
print(filters @ windows.T)  # channels × positions
```

<a name="stride-and-receptive-field"></a>

## Where is a cell looking?

Here the grid spacing is 16 input pixels for regular stride-16 sampling. The receptive field can be much wider. A car smaller than the spacing may influence several values, yet two adjacent cars can be hard to separate.

For a stride-16 grid, translating an image by eight pixels changes the sampling phase by half a cell. A car near a cell centre can move to a boundary. To map cells back precisely, track the centre offset as well as stride. For a kernel of effective width k with left padding p, the first centre shifts by ((k − 1)/2 − p) times the old spacing. Even kernels can introduce half-pixel shifts.

<a name="maps-in-network-design"></a>

## Design backward from the answer you need

For a yes-or-no tile label, averaging over positions may work. For a box, keep the grid. For a boundary, combine it with a finer map. Enlarging a coarse map by interpolation creates more samples of the same evidence.

Assume one channel responds with 12 at a single cell and zero at the other 1,023 cells. Global average pooling returns about 0.012. Max pooling returns 12 but loses the location and the number of responses. A detector can retain all 1,024 positions and regress offsets from them. For a ViT, preserve the patch rows and exclude any special tokens before rebuilding the grid.

| Task | What to keep | What the head does |
| --- | --- | --- |
| Classify a crop | One pooled or class-token vector | Produce scores per class |
| Detect objects | Spatial features, often several grid strides | Predict boxes at cells or let object queries read the grid |
| Segment a boundary | Spatial features and a route back to fine detail | Decode class scores per location or generate a mask per region query |
| Search by a proposed object | One vector per crop or pooled region | Rank by similarity and inspect what the chosen crop contains |

<a name="transfer-learning"></a>

## Transfer learning: borrow the representation that fits the job

Transfer learning reuses a network trained on another task. Freeze its weights and fit the same small classifier to several layers. Earlier features may preserve detail that the final image representation learned to ignore.

Cache a frozen representation only after specifying the encoder revision, preprocessing, crop coordinates, layer, pooling rule and dtype. A new crop policy invalidates the old cache even if the weights stay fixed. If you unfreeze the encoder, stale vectors bypass the very computation you intended to train. Compare a fresh forward pass against a stored vector before trusting a large cache.

In PyTorch, setting requires_grad to false freezes weight gradients. A BatchNorm layer left in training mode can still update its running statistics. For stable cached features, use the intended evaluation mode and compare one crop alone and in a mixed batch.

- **Start with a frozen probe.** Train a small head on a fixed representation. Compare pooled vectors for classification, or compare a dense head on a fine versus coarse map for localization. Use the same split, crop size and evaluation rule. A good result shows that the head can read useful information from the fixed representation.

- **Change one input to the head.** If background dominates truck retrieval, compare tighter crops with the same encoder. If the mask boundary disappears on the final grid, compare an intermediate map or a skip connection. Look at the same hard cases on both variants.

- **Adapt the backbone when you need to change the representation.** Compare a frozen backbone with partial fine-tuning or adapters. A gain suggests the new training signal helps adapt the representation or its interaction with the head. Keep a separate validation scene set and measure the cost of training and inference.

<a name="inspect-before-interpreting"></a>

## Look at what the representation keeps

Move the crop by a few pixels and compare responses at corresponding locations. Mask the vehicle and repeat with a similar patch of background. A large response to both hints that the road may explain the score.

Make a three-way comparison using a vehicle crop, a wider crop with the same vehicle and a nearby empty road. Normalize features consistently and compare neighbours from other acquisitions. If the wide crop retrieves roads, inspect the tight crop before blaming the encoder. Repeat across object sizes and plot retrieval success against native pixel width. A single heatmap cannot establish that the effect generalizes.

### Self-check

You have a 32 × 32 feature grid and a global mean of that grid. Which output can you still use to check whether the car was on the left or the right? Would bilinear upsampling of the global vector recover that evidence?

<details>
<summary>Show answer and explanation</summary>

Use the 32 × 32 grid. It has separate spatial entries. The global mean mixes the positions and does not preserve an explicit grid, so upsampling cannot reconstruct it.

</details>

<a name="sources"></a>

## Further reading

When reading a model diagram, write the height, width and number of channels beside every grid. Mark the first operation that removes position. That’s the point to revisit if a later task needs coordinates.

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
[← Previous — CNNs, receptive fields and efficient architecture families](dl-cnns.md) · [Next → — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md)
<!-- /trainee-navigation -->
