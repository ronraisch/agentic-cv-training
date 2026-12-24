# Detection, segmentation, OCR and the retained paper families

<!-- trainee-navigation -->
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## A car park with eight cars and three proposals. What’s the best possible score?

![Eight vehicles are parked in two rows. A first stage sends only three single-car regions to the classifier.](assets/openings/dl-detection.svg)

Assume each proposed box can return at most one car. The classifier is perfect. What fraction of the cars can it find?

<details>
<summary>Check your prediction</summary>

A perfect classifier still sees only three of eight cars. That caps recall at 37.5% in this one-box-per-region example. An afternoon improving the classifier could leave all five missing cars exactly where they were.

</details>

For a shape-by-shape walkthrough, see the chapters on [classification](dl-classification-head.md), [detection](dl-detection-head.md) and [segmentation heads](dl-segmentation-head.md).

<details>
<summary>Jump to a concept</summary>

- [Outputs determine the formulation](#outputs-determine-the-formulation)

- [From R-CNN to shared features](#from-r-cnn-to-shared-features)

- [Single-stage and multiscale detection](#single-stage-and-multiscale-detection)

- [Set prediction with DETR](#set-prediction-with-detr)

- [Dense masks and OCR](#dense-masks-and-ocr)

- [Faces and embeddings](#faces-and-embeddings)

- [Comparing detectors through the same scene](#comparing-detectors-through-the-same-scene)

- [Angular-margin detail](#angular-margin-detail)

- [Missing labels and fair paper comparisons](#missing-labels-and-fair-paper-comparisons)

</details>

## Outputs determine the formulation

Take the eight-car photograph. Put four questions underneath it. “Is there a car?” needs one label. “Where can I crop each car?” needs separate locations. “How much pavement do cars occupy?” can use their combined mask. “Which car owns this plate?” requires an association between two objects.

Now imagine a classifier that recognizes any car crop perfectly. We could slide it over the photograph, try many sizes and keep the strongest scores. Two problems appear immediately. Most windows contain background, and the same car wins in many nearby windows. The history of detectors makes more sense if you keep those two annoyances in sight.

<a name="start-with-a-case"></a>

## Finding the stage that lost an object

The opening system sends only three usable crops. At most three of eight cars can be found. In a second run improve the proposal stage until six have a good box. One gets the wrong label and a second is removed during filtering. Where did the four misses happen?

![Follow each annotated object down its column. Two disappear before classification, one at classification and one during filtering.](assets/worked/dl-detection-0.svg)

Follow each annotated object down its column. Two disappear before classification, one at classification and one during filtering.

Two never reached a good candidate. One reached a classifier that made the wrong decision. One was lost after the prediction. With fixed candidates and filtering, a better classifier alone can recover at most one of those four. Keep a row per object with best overlap, class rank and survival through each filter. A candidate touching two cars still gets only one match.

![The classifier never saw the missing truck. 8 visible objects; 3 usable proposals; Recall ceiling: 3/8](assets/dl-detection-toy.svg)

### Self-check

Eight labelled objects are visible, and only three have usable candidate boxes. A later classifier only assigns labels to those boxes. What is the best possible recall at that point?

- A. 1

- B. 8/3

- C. 5/8

- D. 3/8

<details>
<summary>Show answer and explanation</summary>

**D. 3/8**

The classifier can recover at most the three represented objects. The other five have no usable candidate to label.

</details>

## From R-CNN to shared features

R-CNN tried to spend its expensive network evaluations on likely regions. Crop each proposal and classify it. When two proposals overlap heavily, almost the same pixels go through the network twice. Fast R-CNN moves the expensive computation before the crop. Compute one image feature map and extract a fixed-size region for each proposal. Faster R-CNN learns where to propose regions on that same map.

Its region proposal network scores reference boxes for objectness and adjusts their coordinates. A second stage classifies and refines the selected regions. Inspect the proposals before touching the second stage. That’s where our missing five cars would first have become visible.

RoI pooling rounds boundaries into grid bins. On a stride-16 feature map a one-cell shift matters to a small car. RoIAlign samples fractional positions by bilinear interpolation. Mask R-CNN can then predict a local mask aligned to the selected region.

## Single-stage and multiscale detection

### How can one pass return a variable number of cars?

Give the network a fixed amount of paper to write on. Imagine a 64 × 64 image with four cells per side and a simple rule assigning an object to the cell containing its centre. Our car’s centre is (38, 22). Count from zero. It belongs to column two and row one. The cell starts at (32, 16), so both local offsets are 6/16.

![The centre belongs to the gold cell even though the box straddles its boundaries. Subtract the cell origin to get two offsets of six pixels.](assets/worked/dl-detection-1.svg)

The centre belongs to the gold cell even though the box straddles its boundaries. Subtract the cell origin to get two offsets of six pixels.

The cell can report where the centre sits inside it, the width and height of the object and how much it trusts this proposal. The box is free to cross the cell boundary. That distinction is the trick. We assign responsibility to a cell without trimming the car to fit it.

```python
x, y, size = 38, 22, 16
col, row = x//size, y//size
dx, dy = x/size-col, y/size-row
print(row, col, dx, dy)
print((col + dx)*size, (row + dy)*size)
```

```text
1 2 0.375 0.375
38.0 22.0
```

The original YOLO formulation used a fixed grid with B boxes per cell, five numbers per box and C class scores shared within the cell. That gives S × S × (5B + C) values. For S = 7, B = 2 and C = 20, the output has 1,470 entries. Its confidence combines object presence with localization quality. This is a historical example. Later YOLO implementations use different heads, assignments and score conventions.

### What happens to the spare boxes?

Suppose two same-class candidates score 0.91 and 0.72 and overlap at IoU 0.8. Greedy non-maximum suppression (NMS) at 0.5 keeps the first and removes the second. Repeat with two cars parked side by side. Suppression can now erase a real object. Inspect the two boxes and use the right overlap geometry for rotated vehicles.

SSD predicts from multiple feature resolutions with default boxes. A feature pyramid network combines fine spatial evidence with deeper context. EfficientDet fuses information in both directions. Tiling the image can increase the pixels available per object, but two neighbouring tiles can report the same truck. Include merging in your timing.

One-stage detectors also face a vast number of easy negatives. Focal loss scales negative log likelihood by (1 − p)ᵞ for correct-class probability p. With γ = 2 an easy case at 0.99 receives multiplier 0.0001. At 0.5 the multiplier is 0.25. This changes how much training effort the easy cases demand.

## Set prediction with DETR

DETR gives each output slot a query. Instead of reserving a particular street address for each prediction, let the queries read image features and assign credit jointly. If two slots both like car one, giving the more flexible slot car two may lower the total cost. Training pairs each labelled object with a distinct prediction. The remaining slots learn no-object. Inference reads the predicted set without labels.

Deformable DETR reads a small collection of learned sample locations around reference points at several scales. Detection DINO adds training mechanisms including denoising queries based on perturbed targets. Those extra teaching queries are absent at inference. The self-supervised encoder named DINO has a different job.

### Self-check

A training image has two objects and three candidate slots. Under a one-to-one assignment covering both objects, how many slots are unmatched?

- A. 1

- B. 0

- C. 3

- D. 2

<details>
<summary>Show answer and explanation</summary>

**A. 1**

Two distinct slots can match the two labels. The remaining slot receives the unmatched or no-object training treatment.

</details>

## Dense masks and OCR

A fully convolutional network returns spatial scores. U-Net uses finer encoder features to sharpen boundaries. A region-based instance model predicts inside each selected crop, so project the result back before comparing whole-image masks. A paired translation model such as Pix2pix can learn to clean up a plate. Verify any apparent improvement against the actual string.

A differentiable binarization text detector learns a probability and a local threshold. A steep sigmoid of their difference allows gradients during training. Rectify the resulting text region, check orientation and turn the strip into an ordered sequence of features.

A CTC reader sums probabilities across possible alignments. Merge consecutive repeats before removing blanks. Two identical letters need a blank between them. In a TRBA reader, Transformation rectifies the crop, a ResNet extracts features, a bidirectional LSTM reads both ways and Attention selects evidence for each character. Test on hand-cropped and predicted plates separately. One character can spoil an otherwise excellent plate.

## Faces and embeddings

Finding a face, aligning a crop and comparing identities are three decisions. RetinaFace supplies locations and landmarks. Alignment uses those landmarks to reduce differences in pose before embedding. To test verification, compare genuine pairs and impostor pairs. Lowering a similarity cutoff can admit more of both. Choose a false acceptance rate the application can tolerate and measure true acceptance there.

## Comparing detectors through the same scene

Replay a small isolated car and a crowded row through every candidate. For two-stage systems save proposal recall. For dense heads count positive assignments and inspect suppression. For query models compare the count with the slot budget. Match resolution and evaluation rules, or show operating curves where a threshold cannot be shared. Include preprocessing and decoding in latency if the caller waits for them.

<a name="angular-margin-detail"></a>

## Recognizing an identity

ArcFace trains a representation so images of the same identity tend to point in similar directions. At deployment you can compare normalized embeddings by their dot product. A detector can localize both faces perfectly and still pass a poor crop to the encoder. Test a controlled pair of aligned crops before blaming the embedding. In an open gallery the person may have no match at all.

## Missing labels and fair paper comparisons

A confident response on an unlabelled truck can be punished as background in training and scored as a false alarm at evaluation. Audit randomly chosen image regions as well as model disagreements. Background Recalibration Loss and positive-unlabelled approaches change how uncertain negatives contribute under particular assumptions. Check those assumptions against the annotation process.

When a paper reports better performance, put its pretraining, backbone, sampling, test split and matching rules beside yours. Change one at a time where you can. Then revisit the opening car park. Did the new system actually recover one of the missing five, or did it just score the same three more confidently?

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://arxiv.org/abs/1411.4038](https://arxiv.org/abs/1411.4038)

- [https://arxiv.org/abs/2002.04672](https://arxiv.org/abs/2002.04672)

- [https://arxiv.org/pdf/2002.05274.pdf](https://arxiv.org/pdf/2002.05274.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_9.pdf](https://cs231n.stanford.edu/slides/2025/lecture_9.pdf)

- [https://medium.com/analytics-vidhya/image-classification-vs-object-detection-vs-image-segmentation-f36db85fe81](https://medium.com/analytics-vidhya/image-classification-vs-object-detection-vs-image-segmentation-f36db85fe81)

</details>

**Try it yourself**

A plate reader succeeds on 90% of correctly cropped plates. The crop stage succeeds on 80%. What fraction pass both?

<details>
<summary>Check my reasoning</summary>

0.8 × 0.9 = 72%. The second probability is conditional on a good crop.

</details>

<!-- trainee-navigation -->
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md)
<!-- /trainee-navigation -->
