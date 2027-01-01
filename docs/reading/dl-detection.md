# Detection, segmentation, OCR and the retained paper families

<!-- trainee-navigation -->
[← Previous — Feature maps: what the backbone keeps](dl-feature-maps.md) · [Next → — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**When are two correct boxes one mistake?** Two high scores sit over the same truck. Keeping both costs a false positive. Suppressing the second could also erase a neighboring truck. Work out what the suppression rule can actually see.

A classifier can report that an image contains a car. A detector also reports where individual cars are. That extra requirement introduces candidate locations, box coordinates, training assignments and decisions about repeated predictions. Following one image through those stages makes it possible to compare architectures and diagnose misses.

For a shape-by-shape walkthrough, see the chapters on [classification](dl-classification-head.md), [detection](dl-detection-head.md) and [segmentation heads](dl-segmentation-head.md).

<details>
<summary>Jump to a concept</summary>

- [Outputs determine the formulation](#outputs-determine-the-formulation)

- [Finding the stage that lost an object](#start-with-a-case)

- [Suppression compares predictions with each other](#worked-dl-detection)

- [R-CNN repeats crop computation and Faster R-CNN shares a feature map](#from-r-cnn-to-shared-features)

- [Single-stage and multiscale detection](#single-stage-and-multiscale-detection)

- [Comparing detectors through the same scene](#comparing-detectors-through-the-same-scene)

- [Dense masks and OCR](#dense-masks-and-ocr)

- [Faces and embeddings](#faces-and-embeddings)

- [Recognizing an identity](#angular-margin-detail)

- [Missing labels and fair paper comparisons](#missing-labels-and-fair-paper-comparisons)

</details>

## Outputs determine the formulation

Suppose a teammate wants to count two touching cars. Which outputs below would let them do it without guessing where one car ends?

### Follow two neighbouring cars through the output

An image-level classifier might answer that cars are present. A semantic segmentation model could mark car pixels, including pixels belonging to both cars. An instance segmentation model would also distinguish which pixels belong to each car. A bounding-box detector represents the cars by separate boxes, which can be enough for counting or for cropping candidates for another model.

Panoptic segmentation adds a category across the whole scene while keeping separate identities for countable objects. Before relying on a detector, check which classes it knows, how it stores coordinates and how many boxes it can return.

Now suppose one car is partly occluded and two predicted boxes overlap its neighbour. The task needs a definition of what counts as one instance, a geometry for representing it and a rule for matching predictions to labels. These choices affect both training and evaluation. For remote-sensing scenes, an oriented box may describe a tilted long vehicle more tightly than an axis-aligned box. The overlap calculation and labels should use the geometry the evaluation declares.

When a detector misses one car, inspect the earliest stage at which its evidence disappears. A model can have enough capacity to classify a crop accurately and still never propose a usable crop in a dense scene.

<a name="start-with-a-case"></a>

## Finding the stage that lost an object

A proposal is a candidate region to inspect more closely. Eight objects are visible in an image, but only three usable proposals reach the classifier. Even a perfect classifier at that point can recover at most three of the eight objects in this toy example.

![The classifier never saw the missing truck. 8 visible objects; 3 usable proposals; Recall ceiling: 3/8](assets/dl-detection-toy.svg)

The missed detections need to be traced through the pipeline: resizing may erase detail, proposal generation may miss the object, classification may reject it, or postprocessing may suppress it. These causes call for different changes. Increasing classifier capacity addresses only some of them.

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

<a name="worked-dl-detection"></a>

## Suppression compares predictions with each other

Consider same-class squares of width ten at the same height. Slide the lower-scoring one horizontally by d pixels. Until they separate, the overlap width is 10 − d and the union width is 10 + d. Multiply both widths by the same height of ten. The height cancels when we divide intersection area by union area to get IoU. Hard non-maximum suppression (NMS) keeps the highest score and discards its neighbors above a chosen overlap threshold. Repeat with the highest remaining score until none remain.

![Box-to-box IoU — 0 px → 1 / 2 px → 0.6667 / 3 px → 0.5385 / 4 px → 0.4286 / 8 px → 0.1111](assets/probe-detection.svg)

With a strict 0.5 cutoff the second box survives at four pixels of offset. Geometry alone cannot tell whether the two boxes describe different trucks.

Green marks the intersection. Find the first integer offset at which both candidates survive.

```python
offsets = [0, 2, 3, 4, 8]
rows = [((10-d)/(10+d),) for d in offsets]
assert [d for d,(v,) in zip(offsets,rows) if v > .5] == [0,2,3]
print(rows)
```

Predict what happens with three boxes of decreasing score starting at x = 0, 3 and 6. Use the same widths and cutoff.

<details>
<summary>Does the middle box get to suppress the last one?</summary>

No. The first removes the middle one. The last overlaps the first by only 4/16 = 0.25, so it survives. If the middle score were highest, it would suppress both neighbors.

</details>

Match boxes to annotations before and after suppression. A drop in distinct matched objects implicates filtering. The annotation overlap used for evaluation and the prediction overlap used by NMS are separate decisions, even if both thresholds happen to be 0.5.

<a name="from-r-cnn-to-shared-features"></a>

## R-CNN repeats crop computation and Faster R-CNN shares a feature map

Imagine 100 overlapping proposals. R-CNN runs a CNN on each crop, processing much of the road repeatedly. Fast R-CNN computes the image map once and pools each region into a fixed grid to classify it and refine the box coordinates (box regression). Faster R-CNN also learns where to propose regions with a region-proposal network on that map. Count how many distinct cars reach the second stage before blaming the classifier.

A car edge lands at column 2.4 on the feature map. Region of interest (ROI) pooling rounds region boundaries to grid positions. ROIAlign samples at fractional locations using interpolation. For a sample at 2.4 on a fixed row it mixes 60% of column 2 and 40% of column 3. That difference can matter for a car only a few cells wide.

## Single-stage and multiscale detection

Could each cell propose a finished detection directly? SSD predicts classes and corrections to preset boxes at several feature scales. YOLO families also make dense predictions across the grid. Check which locations get positive targets, how offsets are encoded, how classification and box losses are weighted and which filters run afterward. Those details vary by version.

FPN combines information across feature resolutions. EfficientDet passes features both ways between coarse and fine grids. Finer maps give a tiny car more prediction sites at a memory cost. Splitting a large scene into overlapping tiles can also keep cars large but creates duplicate boxes to merge at tile boundaries. Check whether a score cutoff or maximum count removes candidates before NMS. Class-wise NMS compares boxes within a class. Class-agnostic NMS can suppress a car in favor of a truck.

## Comparing detectors through the same scene

Return to the eight objects. Detector A proposes three distinct cars and retains all three. Detector B proposes all eight but suppresses five neighbors. Equal recall hides opposite problems. Try improving proposal coverage for A and replaying B’s stored candidates with different suppression thresholds. Count extra false positives and measure runtime for each change.

<a name="set-prediction-with-detr"></a>

### Can training teach two boxes to claim different cars?

Keep those two cars in mind. After learning how attention works, return to them in [the joint assignment example](dl-detection-head.md#set-prediction-with-detr). You’ll decide which prediction should learn from which car.

## Dense masks and OCR

A sign reads 80. Your optical character recognition (OCR) system returns 8. Inspect the crop. If the zero was cut off, work on text detection first. DB learns a threshold map and uses a smooth approximation to binarization during training to separate text regions. A fully convolutional network (FCN) predicts on a grid. A U-Net decoder can recover finer edges through skip connections. Check the predicted boundary even when confidence is high.

If the whole sign survived, inspect recognition. TRBA straightens the crop (Transformation), extracts visual features (ResNet), reads the sequence both ways (BiLSTM) and selects evidence for each character (Attention). Check orientation, resizing and the character dictionary. The next chapters open up those sequence operations.

A different task asks for a new image, such as a clean rendering of the sign. Pix2pix often uses a U-Net to generate it. One training term compares paired pixels and another rewards fooling a learned judge (the adversarial objective). A plausible rendering still needs its digits checked.

## Faces and embeddings

A face detector such as RetinaFace locates faces and landmarks such as the eyes. Use them to align a crop. An identity encoder turns the crop into a vector, or embedding. To verify a proposed match, compare that vector with a reference. Two well-aligned crops can still belong to different people.

<a name="angular-margin-detail"></a>

## Recognizing an identity

What does ArcFace do? During training, give each identity a direction. A face points 20° from its correct direction and 25° from a rival. ArcFace adds an angular margin to the correct angle for scoring. With an illustrative 10° penalty, 30° loses to 25° because cosine decreases over this range. The model has to separate the directions more. SphereFace uses a multiplicative angular margin. At evaluation compare same-person and different-person pairs on independent identities and cameras. The training margin supplies no universal verification threshold.

## Missing labels and fair paper comparisons

A real truck left out of the annotations can be sampled as background. A correct detection then earns a training penalty. Inspect apparent false positives before adding more negative samples. Background Recalibration Loss and positive-unlabeled detection investigate training when unannotated objects would otherwise be treated as negatives. Their motivation is to reduce harmful background supervision; applying either requires its stated assumptions and implementation. A Metric Learning Reality Check highlights how training/evaluation protocol differences can distort comparisons. When comparing losses, control backbone, preprocessing, split, tuning budget and retrieval convention before attributing a gain to the loss.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://arxiv.org/abs/1411.4038](https://arxiv.org/abs/1411.4038)

- [https://arxiv.org/abs/2002.04672](https://arxiv.org/abs/2002.04672)

- [https://arxiv.org/pdf/2002.05274.pdf](https://arxiv.org/pdf/2002.05274.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_9.pdf](https://cs231n.stanford.edu/slides/2025/lecture_9.pdf)

- [https://medium.com/analytics-vidhya/image-classification-vs-object-detection-vs-image-segmentation-f36db85fe81](https://medium.com/analytics-vidhya/image-classification-vs-object-detection-vs-image-segmentation-f36db85fe81)

</details>

<!-- trainee-navigation -->
[← Previous — Feature maps: what the backbone keeps](dl-feature-maps.md) · [Next → — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md)
<!-- /trainee-navigation -->
