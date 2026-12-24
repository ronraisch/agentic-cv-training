# Self-supervision, contrastive learning, DINO and transferable embeddings

<!-- trainee-navigation -->
[← Previous — Detection, segmentation, OCR and the retained paper families](dl-detection.md) · [Next → — Autoencoders, VAEs, GANs and diffusion](dl-generative.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Are these really two pictures of the same thing?

![Two crops come from one aerial scene. One shows a truck and one contains only trees.](assets/openings/dl-self-supervision.svg)

Suppose training rewards the model for mapping these crops to similar vectors. What would it learn to ignore?

<details>
<summary>Check your prediction</summary>

They share an image ID. They don’t share a truck. If you reward their embeddings for matching, the model can learn to ignore the very object your search engine needs.

</details>

<details>
<summary>Jump to a concept</summary>

- [The training signal defines useful invariance](#the-training-signal-defines-useful-invariance)

- [Contrastive and triplet objectives](#contrastive-and-triplet-objectives)

- [Collapse and teacher/student learning](#collapse-and-teacher-student-learning)

- [Evaluate a frozen representation](#evaluate-a-frozen-representation)

- [Few-shot and feedback](#few-shot-and-feedback)

- [Inspecting an embedding at object scale](#inspecting-an-embedding-at-object-scale)

</details>

## The training signal defines useful invariance

Make two crops from one aerial tile. One contains a truck and the other contains only trees. Training their embeddings to agree teaches a very particular lesson about trucks.

Self-supervision creates targets from the data itself. Treating two views as equivalent encourages invariance, meaning their representations stay close despite the change. Decide whether the downstream task needs the feature you’re discarding.

A training objective defines which differences matter. Predicting a missing patch rewards information that helps reconstruct it. Matching two views rewards information shared across the views. A global view pair may agree on farmland yet disagree on the presence of a vehicle. Before selecting an encoder, write down one transformation that should preserve your answer and one that must change it.

<a name="start-with-a-case"></a>

## What two augmented views have in common

Inspect paired views after all transformations. Colour jitter may help when lighting varies. It can hurt when the user asks for a red car. Random crops need enough shared evidence for the intended task.

Suppose a truck covers 40 pixels in a million-pixel tile. Create twenty training pairs with the actual crop policy and count how many show the truck in both views, exactly one view or neither. When only one crop contains it, the objective can reward agreement despite its disappearance. A region-aware pairing rule may help, provided it does not rely on labels unavailable at training time. Evaluate scene retrieval and object retrieval separately.

![Two views of the same image. Same object? Wide image; Object crop; Background-only crop](assets/dl-self-supervision-toy.svg)

### Self-check

A positive crop of an image removes its only tiny vehicle. What should you inspect before using that augmentation for vehicle retrieval?

- A. Whether positive views preserve the object evidence the downstream task needs

- B. Whether a crop keeps the same file format

- C. Whether every crop has the same brightness

- D. Whether the two views have the same number of pixels

<details>
<summary>Show answer and explanation</summary>

**A. Whether positive views preserve the object evidence the downstream task needs**

A view can remain a positive under the training rule while losing relevant content. Inspecting view pairs connects augmentation to the downstream task.

</details>

## Contrastive and triplet objectives

A contrastive objective rewards a matching pair relative to alternatives. A triplet loss max(0, dpositive − dnegative + margin) becomes zero when the negative is farther away by at least the margin. Two views of similar trucks can become accidental negatives.

For a query and one positive, exponentiate each similarity divided by temperature τ. Divide the positive term by the sum over the positive and candidate negatives. The negative logarithm of that fraction is a contrastive loss. With similarities 0.8 and 0.6 at τ = 0.1, the positive receives about 88% of the mass. At τ = 1 it receives about 55%. Smaller temperatures make close competitors matter more.

This log-ratio objective is a common form of InfoNCE. The denominator changes with the negative pool. Doubling the batch can expose more useful distractors and more false negatives at once. Compare equal numbers of views and inspect the highest-scoring negative pairs.

Triplet loss instead asks for a minimum distance gap. If a difficult negative is actually another view of the same truck, the loss pushes equivalent examples apart. Sample hard pairs, inspect them by source and compare with random pairs. The quality of the pairing rule can matter as much as the loss formula.

<a name="collapse-and-teacher-student-learning"></a>

## Collapse and teacher/student learning

If every image receives the same vector, positive pairs agree perfectly and retrieval fails. This is collapse. DINO trains a student to predict a slowly updated teacher’s outputs across views, using centring and sharpening to help keep the targets informative.

If every input yields the same vector, a positive-only agreement loss can be perfect. Contrastive negatives oppose this solution because all candidates would tie. In DINO, a student predicts a teacher’s distribution across views. The teacher weights follow a moving average of student weights and receive no direct gradient through the targets. Centring discourages domination by one output and sharpening discourages uniform answers.

Monitor variation across examples and feature dimensions. Strong agreement on positive pairs is encouraging only if unrelated pairs remain distinguishable. Compare nearest neighbours against a random baseline and inspect the spectrum of the centred feature matrix for lost dimensions.

For DINOv2 and DINOv3, record the exact checkpoint, patch size, input normalization, extra tokens and usage terms. Compare KNN on normalized vectors, a linear SVM and a classifier using pooled patch features on the same split. If only the pooled version fails, inspect how much background the pool contains.

[![Two views of one image enter DINO student and teacher branches; stop-gradient and an exponential moving average separate their updates.](assets/paper-figures/dino-fig2.webp)](assets/paper-figures/dino-fig2.webp)

Original figure from [Caron et al., Emerging Properties in Self-Supervised Vision Transformers (2021), Fig. 2](https://arxiv.org/abs/2104.14294). Open the image for full size.

**Read the figure**

Trace each view back from the loss. Which weights get a gradient and which change through the arrow labelled EMA?

<details>
<summary>Show answer</summary>

The student learns through backpropagation. The stop-gradient mark cuts that route to the teacher. Instead, the teacher moves toward the student by an exponential moving average. Its predictions can change even though this loss sends it no gradient.

</details>

### Self-check

Every input maps to exactly the same vector. Which problem does this illustrate?

- A. Balanced class sampling

- B. Improved ranking resolution

- C. A larger embedding vocabulary

- D. Representation collapse

<details>
<summary>Show answer and explanation</summary>

**D. Representation collapse**

Identical vectors satisfy a closeness objective trivially and cannot distinguish inputs for retrieval or classification.

</details>

## Evaluate a frozen representation

Freeze the encoder. Retrieve nearest neighbours and train a small linear classifier using the same split for each candidate. Inspect performance by object size and camera so a better scene representation cannot hide worse object features.

A linear probe asks whether one supervised boundary can read a target from fixed vectors. Nearest-neighbour retrieval asks whether local distances already organize examples usefully. Test both. A probe can learn to ignore a large lighting dimension that still dominates raw neighbour search. Normalize nonzero vectors for cosine comparison and handle zero vectors explicitly. Fit any additional transformation inside the training split.

## Few-shot and feedback

With five labels per class, repeat the experiment with several selections. Keep the evaluation examples separate from the support examples used to define each class. Review feedback for repeated near duplicates.

For a five-shot prototype, embed five support crops, average their vectors and normalize the result for cosine scoring. Keep query crops from different source images. Repeat the draw and report the range. Compare a class represented by one consistent viewpoint with a class containing several distinct appearances. One centroid can fall between modes and resemble neither. Feedback from accepted search results will also favour what the old ranker exposed.

## Inspecting an embedding at object scale

Compare the full tile, a tight truck crop and a ring of background. If the ring alone retrieves the same neighbours, the representation may be matching parking lots. Try pooling features inside the truck region.

Use identical query IDs to compare the last pooled embedding, features pooled within each object and an earlier feature layer. Keep the gallery and retrieval metric fixed. Plot accuracy against native object width and include a background-only control. If tight crops help, rerun with realistic proposal offsets. Perfect ground-truth crops can exaggerate the benefit that survives deployment.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://arxiv.org/abs/2003.08505](https://arxiv.org/abs/2003.08505)

- [https://cs231n.stanford.edu/slides/2025/lecture_12.pdf](https://cs231n.stanford.edu/slides/2025/lecture_12.pdf)

- [https://kevinmusgrave.github.io/powerful-benchmarker/papers/mlrc/#examples-of-unfair-comparisons-in-metric-learning-papers](https://kevinmusgrave.github.io/powerful-benchmarker/papers/mlrc/#examples-of-unfair-comparisons-in-metric-learning-papers)

- [https://lilianweng.github.io/posts/2019-11-10-self-supervised/](https://lilianweng.github.io/posts/2019-11-10-self-supervised/)

- [https://lilianweng.github.io/posts/2021-05-31-contrastive/#moco--moco-v2](https://lilianweng.github.io/posts/2021-05-31-contrastive/#moco--moco-v2)

</details>

**Try it yourself**

Positive distance is 0.4, negative distance 0.6 and margin 0.3. What loss remains?

<details>
<summary>Check my reasoning</summary>

0.4 − 0.6 + 0.3 = 0.1. The order is right, but the gap is still too small.

</details>

<!-- trainee-navigation -->
[← Previous — Detection, segmentation, OCR and the retained paper families](dl-detection.md) · [Next → — Autoencoders, VAEs, GANs and diffusion](dl-generative.md)
<!-- /trainee-navigation -->
