# Self-supervision, contrastive learning, DINO and transferable embeddings

<!-- trainee-navigation -->
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Autoencoders, VAEs, GANs and diffusion](dl-generative.md)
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

- [What two augmented views have in common](#start-with-a-case)

- [Contrastive and triplet objectives](#contrastive-and-triplet-objectives)

- [Collapse and teacher/student learning](#collapse-and-teacher-student-learning)

- [Evaluate a frozen representation](#evaluate-a-frozen-representation)

- [Few-shot and feedback](#few-shot-and-feedback)

- [Inspecting an embedding at object scale](#inspecting-an-embedding-at-object-scale)

</details>

## The training signal defines useful invariance

If you wanted a model to recognize the same truck in sun and shade, what would you put in the two pictures? Probably the truck. Our training code has a much cheaper test for a match. Did the pictures come from the same file?

Self-supervision means deriving a teaching signal from the data. Two views of one tile give us a pair to pull together. A missing square gives us pixels or features to predict from its surroundings. Those two games reward different skills. The first encourages invariance, the ability to keep a representation stable as something changes. The second rewards keeping clues about what belongs in the hole.

<a name="start-with-a-case"></a>

## What two augmented views have in common

A 5 × 8 truck occupies 40 pixels out of a million. Run the real cropper twenty times and draw both windows back on the original. Mark each pair twice, once for each view that kept the truck.

![Twenty pairs from the same file. Five keep the truck twice, eight keep it once and seven lose it altogether.](assets/worked/dl-self-supervision-0.svg)

Twenty pairs from the same file. Five keep the truck twice, eight keep it once and seven lose it altogether.

In this example only five pairs let the encoder compare one truck with itself. In eight, the feature that best explains agreement might be the road. Repeat the audit after resizing. Even a surviving truck can shrink below a pixel. Try colour jitter for changing light, then test whether you still need to tell red cars from white ones.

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

### How much closer is close enough?

Place the matching crop at distance 0.4 and a different crop at 0.6. We ranked them correctly. Ask for a lead of 0.3 and we’re still short by 0.1. Triplet loss charges exactly that shortfall, max(0, positive distance − negative distance + margin).

A contrastive loss can bring a whole gallery into the contest. Let the positive score be 0.8 and a rival score 0.6. Higher is better here. Divide each score by temperature τ and exponentiate it. What fraction of that total belongs to the positive?

```python
from math import exp, log
for tau, rivals in [(0.2, 1), (0.1, 1), (0.1, 5)]:
    p = exp(.8/tau) / (exp(.8/tau) + rivals*exp(.6/tau))
    print(tau, rivals, round(p, 3), round(-log(p), 3))
```

```text
0.2 1 0.731 0.313
0.1 1 0.881 0.127
0.1 5 0.596 0.517
```

Take the negative logarithm of that fraction to get a common InfoNCE loss. A smaller temperature amplifies score differences. Adding identical rivals also changes the loss, even though the original two crops haven’t moved. Check the toughest rival before celebrating a huge gradient. It might be the same truck on its return journey.

<a name="collapse-and-teacher-student-learning"></a>

## Collapse and teacher/student learning

A student has discovered a magnificent shortcut. Answer every image with the same vector. Agreement is perfect and every search is a tie. We call this collapse. Negatives in a contrastive loss make ties expensive. How does a teacher help when we don’t use explicit negatives?

In DINO the student predicts a distribution from one view. Its target comes from a teacher looking at another view. Update the student by gradient descent. Update the teacher more slowly, by averaging its old weights with the new student weights. Centring the teacher scores discourages one output from winning every time. Sharpening the distribution encourages decisive targets. Moving averages alone give no guarantee against collapse.

Inspect feature variation across different images and across coordinates alongside agreement. Then read the two paths in the paper figure. Which path carries a derivative?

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

Freeze two checkpoints. Give both the same unseen routes. First retrieve neighbours of each truck and count how often another truck appears. Then train a linear probe, a classifier with one learned affine transformation on fixed features. Good probe performance with poor neighbours suggests that an accessible direction carries the label while other directions dominate distance.

For DINOv2 or DINOv3 record the exact checkpoint, licence, input normalization, patch size and which special tokens you removed. A vector taken from a register token by mistake is a wonderfully expensive way to debug indexing.

## Few-shot and feedback

Take five labelled trucks, embed them, average the vectors and normalize the mean to unit length. That’s a class prototype. Build one for vans too. Assign a query to whichever prototype has the higher cosine similarity. What if all five trucks are white?

Redraw the five examples several times and report the spread on one untouched evaluation set. Add confirmed corrections to the support pool for the next round. Leave evaluation IDs out of that loop.

## Inspecting an embedding at object scale

Cut a hole where the truck was. Run the same search on the full tile, the truck alone and its surrounding ring. If the ring brings back the same loading bays, the neighbours make sense for a map of warehouses. Would they satisfy someone counting trucks?

Keep query IDs fixed while comparing the pooled image vector, patch vectors averaged inside the truck and an earlier layer at finer resolution if available. Inspect misses by object size. You can now test whether changing the crop or the representation fixes the failure.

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
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Autoencoders, VAEs, GANs and diffusion](dl-generative.md)
<!-- /trainee-navigation -->
