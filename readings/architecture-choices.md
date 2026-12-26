<!-- reading-navigation -->
[← Previous · Convolutional networks](cs231n-convolutional-networks.html) · [Contents](README.md) · [Next · MIT · Convolutional neural networks →](mit-cnn.html)
<!-- /reading-navigation -->

# Why build a network this way?

A photograph contains a dog and a cat. A classifier tells you both are present. Now draw a tight box around each animal. Which parts of the classifier would you keep? Where did it lose the positions of the ears and paws?

![The same photograph feeds two passes of the same CNN through separate crops of a dog and a cat.](media/3653fc2081785ea722afbe75.svg)

*Read from the centre out. Imagine a third box shifted slightly from the dog’s box. Which work would repeat? Figure from [Dive into Deep Learning](rcnn.md), Zhang, Lipton, Li and Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*

Before we design the detector, follow one number through the network. You'll need three ideas from [image convolutions](conv-layer.md). A **filter** slides the same set of weights across an image. Its responses form a **feature map**. Stack the responses of different filters at each position and you have **channels**. The **stride** says how far the filter moves between positions.

Here is one way to lose the ears. A classifier can average each channel across the entire grid before making its decision. Move a strong response from the top left to the bottom right and the average stays the same. A detector needs access to a grid before that global average.

[Run the examples](architecture/experiment.py) from the repository root with Python 3.10 or newer. The script uses toy inputs and arithmetic you can check by hand. No model downloads or training required.

```sh
python readings/architecture/experiment.py
```

## A pixel can be in reach yet barely affect the answer

Draw a black 5×5 square and make one pixel white. Black is 0, white is 1. Average all 25 values and you get 0.04 wherever you put the white pixel.

Now average each 3×3 window, moving one pixel at a time without padding. That gives a 3×3 map. Average that map once more. Before looking down, would moving the white pixel change this answer?

![The 5×5 average counts each pixel once. Two overlapping 3×3 averages count a corner once, an edge midpoint three times and the centre nine times.](architecture/paths.svg)

The top-left pixel enters only the first window. It contributes 1/9 there and 1/81 after the second average. The centre enters all nine windows. It contributes 9/81. Try the pixel immediately to its right. Three vertical choices times two horizontal choices give 6/81.

The **theoretical receptive field** is the region connected to this output. Both designs reach all 25 pixels. **Influence** asks how far the output moves when one input changes. The distribution of that sensitivity gives a picture of the effective receptive field. In a trained network, multiply the weights along each active path and sum those products. Negative terms can cancel. A rectified linear unit (ReLU) passes positive values and zeros negative ones, so the active paths can change with the photo. The bright centre in this diagram follows from our averages, not a universal rule.

<details>
<summary>Optional linear algebra · Can two learned filters copy any 5×5 filter?</summary>

 With one channel, no bias and no activation, a single 5×5 has 25 free coefficients. Two 3×3 filters have 18 weights. Double the first and halve the second. The output stays fixed, leaving at most 17 independent directions locally. Yet you can select any single pixel by choosing one tap in each layer. The linear span of all those choices covers all 25 coordinates. One pair cannot make every mixture. [See the proof and what changes with more channels](../docs/reading/dl-cnns.md#pixel-paths).

</details>

## ResNet asks what needs to change

Suppose an edge detector already gives an excellent response on a cat's ear. You add two layers to help elsewhere. To preserve this response, the new layers must learn to reproduce it. Even if they can do that in principle, the optimizer must find the right weights. The original ResNet experiments found deeper plain nets could make more errors even on the **training** set. Overfitting alone cannot explain that observation.

Give the input a second route. Let the new layers compute a correction F and add it to the unchanged input x. If the desired mapping is H, the branch's job becomes approximating H(x) − x. A zero correction now preserves the signal at the addition.

![With x equal to ten the identity carries ten and the learned branch subtracts two. The sum is eight.](architecture/residual.svg)

For this example F(x) = −0.2x. Change 10 to 11. The skip delivers one more unit, the correction subtracts another 0.2 and the sum rises by 0.8. This is also the multiplier the gradient encounters going backwards.

For a loss L and a vector of features, the chain rule gives

```math
y=x+F(x),\qquad \nabla_x L=(I+J_F(x))^T\nabla_y L.
```

For one number, the derivative of x is 1, so the multiplier is 1 plus the slope of the correction. For many numbers, I plays the role of 1. Each row of the Jacobian J records how one branch output responds to each input. The identity term passes a copy of the downstream gradient directly. Across ten scalar blocks with branch slope 0.1, a plain chain multiplies slopes to give 0.1¹⁰. Adding identity paths gives 1.1¹⁰, about 2.59. Try slope −1. The two routes cancel completely. Skips make signal preservation easier, with no guarantee that gradients stay well behaved.

### Why is there a projection at a stage boundary?

You can add two 32×32×64 tensors entry by entry. You cannot add one to a 16×16×128 tensor. At a single location a 1×1 filter takes a weighted sum across channels. Give each output channel its own weights and you can change the width of the map without looking at neighbouring pixels. A stride-two 1×1 convolution on the shortcut samples every other location and learns 128 mixtures of the 64 channels. The shapes now match. This shortcut costs weights and can discard information. Its derivative replaces I in the equation.

Look for the activation too. Original ResNet applies a ReLU after addition, which can clip the sum. A pre-activation block moves normalization and activation before the branch weights, leaving the sum a clearer route into the next block. The equation above describes the addition itself.

## Which computation should you make cheap?

A 3×3 convolution reading 64 channels uses 9 × 64 numbers to make **one** output channel. Repeat for 64 outputs and you spend 36,864 multiply-accumulates (MACs) at every position. A MAC multiplies a value by its weight and adds it to a running sum.

![Four designs with 64 input and output channels cost 36864, 4352, 4672 and 52608 MACs per location.](architecture/cost.svg)

*Stride one, equal spatial sizes. The blocks perform different functions. These are operation counts, not measured times.*

| Design | Work at one position | What can become a bottleneck? |
|---|---|---|
| ResNet bottleneck | 64×16 + 9×16² + 16×64 = 4,352 | The branch must choose 16 mixtures before looking around. The shortcut can carry the original 64 channels. |
| MobileNet v1 | 9×64 + 64² = 4,672 | A depthwise filter looks around within each channel separately. Only the following 1×1 mixes channels. |
| MobileNetV2 with expansion 6 | 64×384 + 9×384 + 384×64 = 52,608 | The wide temporary map holds six times as many values. On a narrow device, moving them can dominate. |

Why would a mobile design spend **more** than the dense layer? We held the endpoints fixed and compared a whole expanded block to one layer. MobileNetV2 keeps the features passed **between** blocks narrow. Inside, expansion gives nonlinear filters room to work. At the narrow exit it uses a linear projection. Think of encoding a signed difference in one number. A ReLU would make −1 and −8 indistinguishable. Two channels could store the positive and negative parts separately. The wider space makes that easier. The residual connects the narrow endpoints when their shapes match.

### Try explaining an unfamiliar architecture

Take [Inception](uva-inception-resnet-densenet.md). Cover the explanation and trace one block. Why use several filter sizes on the same input? Where would you put a 1×1 filter to save work? What has to match before the branches join?

<details>
<summary>Check your explanation against a concrete block</summary>

A short edge and a whole ear need different neighbourhoods. Parallel paths give the next layer both responses. A 5×5 path from 64 to 32 channels costs 51,200 MACs per position. Reducing to 16 channels first costs 64×16 + 25×16×32 = 13,824 in total. That first projection could also throw away a useful channel mixture. Concatenation keeps the paths separate. They need matching height and width, and their channel counts add. ResNet addition also needs matching channel counts and keeps the same width.

</details>

Now predict the cost of doubling the resolution in both axes. Every convolution visits about four times as many sites. Doubling both channel counts instead costs four times as much in a dense layer but only twice as much in a depthwise layer. Doubling depth repeats the work. This explains why EfficientNet studies scaling resolution, width and depth **together**. For dense layers the rough cost ratio is depth × width² × resolution², using multipliers relative to a baseline. Measure latency and peak memory on the target hardware before choosing.

## From two crops to one shared feature map

Return to the dog and cat. Suppose a proposal method suggests 200 rectangles, many almost identical. Why run an edge detector on the same ear 200 times?

![R-CNN repeats the CNN per box. Fast and Faster R-CNN pool regions from shared features. YOLO v1 and SSD predict on grids.](architecture/detectors.svg)

*Read this as a set of design choices. YOLO and Faster R-CNN developed in parallel. FPN and BiFPN below are feature-fusion designs that can serve different detectors.*

1. **R-CNN** uses an external algorithm such as Selective Search to group similar regions. It resizes each proposed crop and computes CNN features separately. A classifier scores the crop and a regressor adjusts the box. The crop gives every region a dedicated input grid. Overlapping crops repeat work.
2. **Fast R-CNN** computes the backbone, the shared feature extractor, once. Region of interest (RoI) pooling divides each proposed area on the map into bins and takes a maximum per bin per channel. Even differently sized regions now feed a fixed-size head, the part predicting classes and box offsets. A maximum preserves a strong response but loses its precise location inside the bin. External proposals can still be slow.
3. **Faster R-CNN** slides a small region proposal network over the same map. At each location it scores reference rectangles called **anchors** for objectness and predicts coordinate corrections. It keeps a shortlist for the second stage. If no candidate covers the cat, the second stage has little chance to recover it. Compare proposal recall before and after shortening the list.

**When does sharing pay?** Imagine each crop costs 4 units. The shared backbone costs 40 once and each pooled region costs 1. Ignore proposal generation for this comparison. With two regions the costs are 8 versus 42. With 200 they are 800 versus 240. Solve 4N > 40 + N. Sharing wins at 14 regions. Real costs depend on crop size, batching and hardware. The example explains why the number of regions matters.

## What if we predict boxes everywhere?

**Original YOLO** divides the image into a grid. The cell containing an object's centre takes responsibility. Each cell emits multiple boxes with confidence scores and a shared set of class probabilities. One pass sees the whole scene. Place two object centres in one cell and ask how it should describe two different classes. This is a limitation of that original output layout. Later YOLO versions changed it.

**SSD** puts predictors on several feature maps. At each site, default boxes of different aspect ratios provide starting shapes. Training matches them to labelled boxes by overlap and teaches the network the corrections. A fine map offers many possible centres. A coarse one supplies larger context. Earlier fine maps can still struggle to tell a pointed ear from a similarly shaped leaf.

An output stride of 8 means neighbouring predictions are centred eight input pixels apart. For a toy SSD-style detector, take a 512×512 image with output strides 8, 16 and 32. The map sides are 64, 32 and 16. At three boxes per site that gives 3 × (4,096 + 1,024 + 256) = **16,128 boxes** for two animals. The finest level accounts for 12,288. Most boxes see background. SSD uses hard negative mining to keep challenging background examples in training. At inference, [non-maximum suppression](object-detection-non-maximum-suppression.md) can remove duplicate high-scoring boxes, and can also suppress a nearby real object.

## FPN brings meaning back to the detailed grid

An early layer knows exactly where the slanted edge is. A deeper layer can use the eyes, nose and fur to recognize a cat. Can the detector use both at the same location?

![The backbone shrinks the grid from 64 to 16. FPN passes coarse information down to the fine grid. BiFPN also sends combined features back up.](architecture/fusion.svg)

*Follow the blue column from the bottom. Each row has the same spatial shape. Horizontal arrows carry features across. The diagram omits extra skip edges and repetitions.*

**FPN.** Start with the 16×16 map. Project its channels with a 1×1 convolution, then upsample to 32×32. Add the backbone's 32×32 features after projecting them to the same width. Repeat at 64×64. A 3×3 convolution at each output helps smooth upsampling artifacts. Upsampling alone would simply repeat a coarse answer. The lateral connection supplies detail that survived in the earlier layer. Prediction heads can now work at multiple scales.

**BiFPN.** Send fused features back towards the coarse grids too. Repeated bidirectional passes let scales exchange evidence. EfficientDet also removes single-input fusion nodes, adds same-level shortcuts and learns how strongly to weight inputs. For two aligned values 2 and 10, its fast normalized fusion with nonnegative weights 1 and 3 gives

```math
\frac{1\cdot 2+3\cdot 10}{1+3+0.0001}\approx 8.
```

Reverse the weights and the answer moves to about 4. These are learned edge weights shared across positions in this example. Each extra pass costs memory traffic and computation. If no path retained the outline, changing the weights cannot recreate the missing evidence.

## Can you diagnose a detector without naming a newer model?

Cover the page and explain the next three decisions to a teammate. For each, sketch the tensor shapes, point to the repeated work, and predict one measurement that would prove you wrong.

1. A deeper plain classifier has **higher training error**. What would you change while holding the training recipe fixed?
2. The proposal list contains both animals, but both boxes end at the wrong place. Would doubling the proposal count be your first experiment?
3. Your colleague says that a depthwise model must be faster. What would you time?

<details>
<summary>Compare your experiments</summary>

1. Try matched-width blocks with identity shortcuts. Compare training curves across seeds and inspect activation and gradient scales. If training error stays high, examine optimization and the data pipeline.
2. Measure overlap of the best proposals first. With good proposals, compare localization before and after the box head. Test finer features or less aggressive pooling while keeping the proposals fixed. If the boxes were already poor, revisit proposal quality.
3. Compare complete models at equal batch size, input resolution, device and precision. Warm up, synchronize device work, measure median latency and peak memory, then profile the slowest operations. Check accuracy too.

For a final teach-back, choose MobileNetV2 or Inception. Draw it from memory, remove one component and tell your teammate what should get cheaper, what might get worse and what you would measure.

</details>

### Original papers for further reading

The examples above run offline. These external references document the designs.

- [ResNet](https://arxiv.org/abs/1512.03385) · [Identity mappings](https://arxiv.org/abs/1603.05027) · [Inception](https://arxiv.org/abs/1409.4842) · [MobileNet](https://arxiv.org/abs/1704.04861) · [MobileNetV2](https://arxiv.org/abs/1801.04381) · [EfficientNet](https://arxiv.org/abs/1905.11946)
- [R-CNN](https://arxiv.org/abs/1311.2524) · [Fast R-CNN](https://arxiv.org/abs/1504.08083) · [Faster R-CNN](https://arxiv.org/abs/1506.01497) · [YOLO](https://arxiv.org/abs/1506.02640) · [SSD](https://arxiv.org/abs/1512.02325) · [FPN](https://arxiv.org/abs/1612.03144) · [EfficientDet](https://arxiv.org/abs/1911.09070)

<!-- reading-navigation -->
[← Previous · Convolutional networks](cs231n-convolutional-networks.html) · [Contents](README.md) · [Next · MIT · Convolutional neural networks →](mit-cnn.html)
<!-- /reading-navigation -->
