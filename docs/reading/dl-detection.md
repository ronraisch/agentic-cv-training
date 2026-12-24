# Detection, segmentation, OCR and the retained paper families

<!-- trainee-navigation -->
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## How many cars are in the car park?

The same image can have one class label, twelve boxes, eleven visible licence plates and thousands of vehicle pixels. Choose which answer you’ll evaluate before choosing an architecture.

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

Classification answers what is present. Detection adds locations. Semantic masks describe occupied pixels. Instance masks tell touching cars apart. Recognition can then read the text inside a detected plate.

Two adjacent cars can produce the same image-level label as one car. A semantic mask may also merge their touching silhouettes. For a count, require separate instances. For a road-occupancy estimate the union of their masks may suffice. For a plate string you need a readable region and a sequence prediction. Sketch the smallest output that lets the consumer distinguish two scenes requiring different actions.

<a name="start-with-a-case"></a>

## Finding the stage that lost an object

Save the candidates before and after every filter. If the best overlap with a labelled car starts at 0.8 and ends at zero, inspect the score and suppression decisions before changing the backbone.

The figure shows a proposal limit of three out of eight. Now try a second run with eight labelled vehicles. Six have a candidate with sufficient overlap. One of those six gets the wrong class and another disappears during suppression. The final recall is four eighths. A perfect replacement classifier alone could recover at most one of the four misses if the candidates and suppression decisions stay fixed.

Build a table with one row per label. Record the best overlap before scoring, class rank, survival through filtering and final match. Keep a separate list of duplicates. A single candidate overlapping two adjacent objects cannot claim both under one-to-one matching.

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

R-CNN ran a network on each proposed region. Fast R-CNN shared the image feature map and extracted a fixed-size representation per region. Faster R-CNN learned a region proposal network on shared features. Sharing matters when many proposals overlap.

R-CNN cropped each proposed region and ran the feature extractor again. Fast R-CNN computes one image map and pools a fixed grid per proposal. Faster R-CNN learns the proposals as well. Its region proposal network predicts objectness and adjustments to reference boxes. The second stage classifies and refines the selected regions.

RoI pooling rounds region boundaries and bins to feature coordinates. A one-cell rounding error on a stride-16 map can move a boundary by many input pixels. RoIAlign samples at fractional coordinates using bilinear interpolation. Mask R-CNN uses that alignment to predict a separate mask in each selected region.

## Single-stage and multiscale detection

Single-stage detectors such as SSD and YOLO predict directly from grids. Multiple resolutions let small cars use fine features and buses use coarser ones. RetinaNet’s focal loss reduces the influence of easy examples among the many background locations.

SSD attaches predictions to several feature levels using default boxes. YOLO implementations differ in their matching rules and whether they use anchors. Trace the installed version from output tensor to decoded boxes. A pyramid helps small objects reach a finer prediction grid, but the labels still need positive assignments there.

For a correct-class probability p, focal loss scales the ordinary negative log likelihood by (1 − p)ᵞ. At γ = 2 a case with p = 0.99 gets a multiplier of 0.0001. At p = 0.5 the multiplier is 0.25. This stops a huge population of easy background examples from dominating the total.

Non-maximum suppression takes the highest-scoring remaining box and removes sufficiently overlapping competitors under the chosen class policy. In a crowded lot, inspect which real neighbours it removes. Rotated and horizontal overlap can yield very different decisions for parked trucks.

A feature pyramid network (FPN) carries context toward higher resolutions. EfficientDet uses weighted bidirectional fusion so information can also travel from finer maps back toward coarse ones. When you increase resolution by tiling, include the time to merge detections. Non-maximum suppression (NMS) at tile borders can lose one of two genuine neighbours or retain two clipped views of one object.

## Set prediction with DETR

DETR treats the answer as an unordered set. It pairs predictions with labels by minimizing a joint assignment cost. If two queries claim the same car, only one can match that label. This gives training a way to discourage duplicates.

Two predictions both prefer the first car. If one also fits the second car well, assigning it to the second can lower the total cost. The Hungarian algorithm solves this joint assignment. Classification gives gradients to matched and unmatched slots, while box losses normally apply only to matched slots. Matching uses the annotations during training. Inference reads the predicted set directly.

Deformable DETR samples a small number of locations around reference points at multiple scales, reducing the cost of reading dense feature grids. Detection DINO adds training mechanisms including denoising queries built from perturbed targets. Those teaching queries are absent at inference. Keep this detector distinct from the self-supervised encoder with the same name.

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

For optical character recognition, detect the plate, rectify it and decode a sequence. Test the recognizer on hand-cropped plates and predicted crops separately. Their gap tells you how much the upstream stages matter.

A semantic head can predict a class distribution at each pixel. A region-based instance head predicts a mask in the selected box’s coordinate frame. Project it back before comparing it with a full-image label. U-Net uses fine encoder features during upsampling to recover boundaries.

For a plate, turn a rectified strip into ordered features across its width. A CTC recognizer sums probabilities over alignments that decode to the target text. Collapse repeated adjacent symbols and then remove blanks. For a doubled letter, the blank between identical symbols is essential. Compare character edit distance and exact-string accuracy because one wrong character can invalidate an entire plate.

A differentiable binarization (DB) text detector learns a text probability map and a local threshold map. During training a steep sigmoid of their difference approximates the hard foreground decision while passing gradients. A connected text region then supplies a crop. Check orientation and the character vocabulary before blaming recognition.

TRBA names four recognition steps. Transformation rectifies the crop. A ResNet extracts visual features. A bidirectional LSTM (BiLSTM) uses context from both ends of the strip. Attention selects context for each predicted character. Compare this recognizer on original and rectified crops using identical text normalization. A fully convolutional network (FCN) or a paired translation model such as Pix2pix may help preprocessing, but a sharpened stroke can change the decoded string.

## Faces and embeddings

A face detector gives a crop. An embedding model maps it to a vector for comparison. Two crops can have excellent boxes and incompatible embeddings if one crop is badly aligned. Evaluate localization and similarity decisions separately.

RetinaFace localizes faces and landmarks. A recognition encoder can use the landmarks to align a crop before embedding it. Evaluate verification with genuine and impostor pairs. Lowering the similarity threshold generally accepts more of both. Report the true acceptance rate at the false acceptance rate the application can tolerate. For identification, ask whether the correct identity appears in the gallery and whether an unknown subject can be rejected.

## Comparing detectors through the same scene

Replay the same car park through each model. Match resolution, class definitions and evaluation rules. Include preprocessing and filtering in timing if the user waits for both.

Place a tiny isolated car and a row of touching trucks in your test set. For a two-stage detector inspect proposal recall. For a dense detector inspect positive assignments and suppression. For a set predictor compare count with query capacity and examine unmatched labels. Match preprocessing and score policies or draw full operating curves. Record latency from input decoding to the final coordinate conversion.

## Angular-margin detail

For unit vectors the dot product equals the cosine of their angle. An angular-margin loss makes the target class meet a stricter angular condition during training, encouraging separation between identities.

Normalize the embedding and classifier weights. Their dot product becomes cos θ. SphereFace multiplies the target angle, CosFace subtracts a margin from its cosine and ArcFace uses cos(θ + m). For θ = 60° and an illustrative 10° ArcFace margin, the target score falls from 0.5 to about 0.342 before scaling. Training must move the example closer to its class direction to compensate. At verification time compare embeddings directly and select a threshold on separate pairs.

## Missing labels and fair paper comparisons

A correct prediction on an unlabelled car can count as a false positive. Audit a sample of disagreements under the same policy for every model. Keep the original benchmark result visible alongside any corrected evaluation.

An unlabelled truck can be assigned to background. A confident prediction then produces a strong gradient discouraging the very response you want. Background Recalibration Loss and positive-unlabelled methods change how such examples contribute under different assumptions. Measure what is missing by auditing a random sample including regions without predictions.

When comparing papers, hold the backbone, pretraining, sampling strategy, test split and evaluation rules fixed where possible. A Metric Learning Reality Check is a useful reminder that a stronger training recipe can masquerade as a better objective. Label uncontrolled differences in a comparison table.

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
