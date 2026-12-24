# Detection, segmentation, OCR and the retained paper families

<!-- trainee-navigation -->
[← Previous — Feature maps: what the backbone keeps](dl-feature-maps.md) · [Next → — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## A car park with eight cars and three proposals. What’s the best possible score?

![Eight vehicles are parked in two rows. A first stage sends only three single-car regions to the classifier.](assets/openings/dl-detection.svg)

Assume each proposed box can return at most one car. The classifier is perfect. What fraction of the cars can it find?

<details>
<summary>Check your prediction</summary>

A perfect classifier still sees only three of eight cars. That caps recall at 37.5% in this one-box-per-region example. An afternoon improving the classifier could leave all five missing cars exactly where they were.

</details>

Keep the car park handy. After attention and image patches, we’ll revisit it in the chapters on [classification](dl-classification-head.md), [detection](dl-detection-head.md) and [segmentation heads](dl-segmentation-head.md).

<details>
<summary>Jump to a concept</summary>

- [Classification names a car. Detection needs a box for every car](#outputs-determine-the-formulation)

- [A missed car can vanish before the classifier sees it](#start-with-a-case)

- [Fast R-CNN shares the expensive convolution across proposals](#from-r-cnn-to-shared-features)

- [Assignment chooses training positives. NMS removes duplicates at inference](#assign-boxes)

- [Small objects need predictions on a fine grid](#single-stage-and-multiscale-detection)

- [Semantic masks merge touching cars into one class. Instance masks keep them separate](#dense-masks-and-ocr)

- [RetinaFace locates faces and landmarks before recognition](#faces-and-embeddings)

- [Trace the same crowded row through each detector](#comparing-detectors-through-the-same-scene)

- [ArcFace trains identity vectors to separate by angle](#angular-margin-detail)

- [A missing annotation can turn a correct box into a false positive](#missing-labels-and-fair-paper-comparisons)

</details>

<a name="outputs-determine-the-formulation"></a>

## Classification names a car. Detection needs a box for every car

Object detection answers two questions for every object in a picture. What is it, and where is it? A detector can reuse a single grid of features to propose many boxes. A proposal is a candidate crop. The model can still reject it or adjust its edges.

| Two cars | Output |
| --- | --- |
| Classification | car present |
| Counting | 2 |
| Detection | box A and box B |

Take the eight-car photograph. Put four questions underneath it. “Is there a car?” needs one label. “Where can I crop each car?” needs separate locations. “How much pavement do cars occupy?” can use their combined mask. “Which car owns this plate?” requires an association between two objects.

Now imagine a classifier that recognizes any car crop perfectly. We could slide it over the photograph, try many sizes and keep the strongest scores. Two problems appear immediately. Most windows contain background, and the same car wins in many nearby windows. The history of detectors makes more sense if you keep those two annoyances in sight.

<a name="start-with-a-case"></a>

## A missed car can vanish before the classifier sees it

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

<a name="from-r-cnn-to-shared-features"></a>

## Fast R-CNN shares the expensive convolution across proposals

A region-based convolutional neural network (R-CNN) tried to spend its expensive network evaluations on likely regions. Crop each proposal and classify it. When two proposals overlap heavily, almost the same pixels go through the network twice. Fast R-CNN moves the expensive computation before the crop. Compute one image feature map and extract a fixed-size region for each proposal. Faster R-CNN learns where to propose regions on that same map.

| 100 regions | Convolution passes |
| --- | --- |
| R-CNN | 100 crops |
| Fast R-CNN | 1 shared image |

<a name="assign-boxes"></a>

## Assignment chooses training positives. NMS removes duplicates at inference

Stamp a few reference rectangles at each grid location. Each rectangle is an anchor. Imagine a truck eight pixels wide and 24 long. One anchor fits exactly. Slide another of the same size four pixels sideways. Would you teach both to say “truck”?

![Two eight by twenty-four boxes overlap by a four-pixel strip. The shared area is 96 and the union is 288.](assets/worked/dl-intuition-0.svg)

Only a third of the combined area belongs to both boxes. A four-pixel slip matters on a small vehicle.

Assignment chooses the training targets. Try a rule with positives at IoU ≥ 0.5, negatives below 0.3 and everything else ignored. The perfect anchor gets a truck target. The shifted one at ⅓ gets no class loss. Move it another pixel and the overlap is 3 × 24. The union is 312. With IoU ≈ 0.23, it becomes a negative under this rule.

For a positive anchor, encode the correction. If its width is 8 and its centre lies one pixel left of the target, the normalized horizontal shift is (target centre − anchor centre) / anchor width = ⅛. A common size target is log(target width / anchor width). Decode by multiplying the anchor width by the exponential of the predicted size change. A zero size change leaves it alone.

Check how the actual implementation handles the best available anchor. Some rules force a match even when all overlaps are small. Count positive assignments by object size before tuning the loss. An anchor-free detector can instead select pixels near the centre and predict distances to the four sides. It still needs a rule for who learns.

The Faster R-CNN region proposal network scores reference boxes for objectness and adjusts their coordinates. A second stage classifies and refines the selected regions. Inspect the proposals before touching the second stage. That’s where our missing five cars would first have become visible.

RoI pooling rounds boundaries into grid bins. On a stride-16 feature map a one-cell shift matters to a small car. RoIAlign samples fractional positions by bilinear interpolation. Mask R-CNN can then predict a local mask aligned to the selected region.

<a name="single-stage-and-multiscale-detection"></a>

## Small objects need predictions on a fine grid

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

The original You Only Look Once (YOLO) formulation used a fixed grid with B boxes per cell, five numbers per box and C class scores shared within the cell. That gives S × S × (5B + C) values. For S = 7, B = 2 and C = 20, the output has 1,470 entries. Its confidence combines object presence with localization quality. This is a historical example. Later YOLO implementations use different heads, assignments and score conventions.

### Unmatched predictions need a background target

Training assigns labels to candidates. At inference we have no labels. How can we avoid reporting the same truck twice? Sort candidates by score, keep the highest and remove lower-scoring same-class neighbours whose intersection over union exceeds the chosen threshold. Repeat with the survivors.

Suppose two same-class candidates score 0.91 and 0.72 and overlap at IoU 0.8. Greedy non-maximum suppression (NMS) at 0.5 keeps the first and removes the second. Repeat with two cars parked side by side. Suppression can now erase a real object. Inspect the two boxes and use the right overlap geometry for rotated vehicles.

```python
# Same-height boxes in one row, sorted by decreasing score.
boxes = [(0, 9), (1, 10), (7, 16)]
def overlap(a, b):
    shared = max(0, min(a[1], b[1]) - max(a[0], b[0]))
    return shared / (a[1]-a[0] + b[1]-b[0] - shared)
kept = []
for box in boxes:
    if all(overlap(box, prev) <= 0.5 for prev in kept):
        kept.append(box)
print(kept)
```

```text
[(0, 9), (7, 16)]
```

The first two share eight of ten columns. The third shares just two of sixteen with the first. For rotated boxes compute the area of the polygon intersection in the original image frame. Axis-aligned envelopes can overlap even when two tilted vehicles barely touch.

A single shot detector (SSD) predicts from multiple feature resolutions with default boxes. A feature pyramid network combines fine spatial evidence with deeper context. EfficientDet fuses information in both directions. Tiling the image can increase the pixels available per object, but two neighbouring tiles can report the same truck. Include merging in your timing.

One-stage detectors also face a vast number of easy negatives. Focal loss scales negative log likelihood by (1 − p)ᵞ for correct-class probability p. With γ = 2 an easy case at 0.99 receives multiplier 0.0001. At 0.5 the multiplier is 0.25. This changes how much training effort the easy cases demand.

<a name="dense-masks-and-ocr"></a>

## Semantic masks merge touching cars into one class. Instance masks keep them separate

Suppose two cars touch. Semantic segmentation labels each pixel by class. Both cars can form one continuous patch of “car”. Instance segmentation assigns separate masks so you can ask which pixels belong to car 2. Draw the line you would need between the cars before choosing a training target.

![The same foreground pixels form one semantic class and two instance IDs.](assets/atlas/19-5.svg)

A fully convolutional network returns spatial scores. U-Net uses finer encoder features to sharpen boundaries. A region-based instance model predicts inside each selected crop, so project the result back before comparing whole-image masks. A paired translation model such as Pix2pix can learn to clean up a plate. Verify any apparent improvement against the actual string.

Optical character recognition (OCR) turns a picture of writing into text. First locate the strip with the letters. A text detector can learn which pixels look like ink and how high the local cutoff should be. Straighten that strip, check its orientation and read the features from left to right.

What if the first letter occupies three columns? A reader trained with connectionist temporal classification (CTC) can learn from the whole string without a box for each letter. At decoding time, one simple rule merges repeated neighbours before dropping blanks. B B blank B becomes BB. Test hand-cropped and predicted plates separately to tell reading failures from crop failures.

<a name="faces-and-embeddings"></a>

## RetinaFace locates faces and landmarks before recognition

Finding a face, aligning a crop and comparing identities are three decisions. RetinaFace supplies locations and landmarks. Alignment uses those landmarks to reduce differences in pose before embedding. To test verification, compare genuine pairs and impostor pairs. Lowering a similarity cutoff can admit more of both. Choose a false acceptance rate the application can tolerate and measure true acceptance there.

| Stage | Result |
| --- | --- |
| Locate | face box |
| Align | eyes level |
| Compare | identity score |

<a name="comparing-detectors-through-the-same-scene"></a>

## Trace the same crowded row through each detector

Replay a small isolated car and a crowded row through every candidate. For two-stage systems save proposal recall. For dense heads count positive assignments and inspect suppression. Match resolution and evaluation rules, or show operating curves where a threshold cannot be shared. Include preprocessing and decoding in latency if the caller waits for them.

| Candidate recall | Isolated | Crowded |
| --- | --- | --- |
| Before NMS | 1 / 1 | 5 / 5 |
| After NMS | 1 / 1 | 3 / 5 |

<a name="angular-margin-detail"></a>

## ArcFace trains identity vectors to separate by angle

ArcFace trains a representation so images of the same identity tend to point in similar directions. At deployment you can compare normalized embeddings by their dot product. A detector can localize both faces perfectly and still pass a poor crop to the encoder. Test a controlled pair of aligned crops before blaming the embedding. In an open gallery the person may have no match at all.

![Two pictures of one person point in similar directions. A third identity is farther away in angle.](assets/atlas/19-8.svg)

<a name="missing-labels-and-fair-paper-comparisons"></a>

## A missing annotation can turn a correct box into a false positive

A confident response on an unlabelled truck can be punished as background in training and scored as a false alarm at evaluation. Audit randomly chosen image regions as well as model disagreements. Background Recalibration Loss and positive-unlabelled approaches change how uncertain negatives contribute under particular assumptions. Check those assumptions against the annotation process.

| Same prediction | Annotation | Scored as |
| --- | --- | --- |
| Review A | missing | false alarm |
| Review B | present | true match |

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
[← Previous — Feature maps: what the backbone keeps](dl-feature-maps.md) · [Next → — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md)
<!-- /trainee-navigation -->
