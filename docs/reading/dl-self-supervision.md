# Self-supervision, contrastive learning, DINO and transferable embeddings

<!-- trainee-navigation -->
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Autoencoders, VAEs, GANs and diffusion](dl-generative.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**What if the two views agree on the runway but only one contains the plane?** Calling two crops a positive pair encourages their embeddings to agree. Whether that helps depends on what the crops still share. Let’s isolate the cost of choosing the wrong pair.

A collection of images can be useful even if nobody has labelled which objects appear in each image. The images themselves supply relationships, such as two crops of the same photo. A learning objective can use those relationships to train a representation that will later be tested on a task with its own labels.

<details>
<summary>Jump to a concept</summary>

- [The training signal defines useful invariance](#the-training-signal-defines-useful-invariance)

- [Contrastive and triplet objectives](#contrastive-and-triplet-objectives)

- [How far can the positive move before the triplet loss rises?](#worked-dl-self-supervision)

- [Why identical embeddings can satisfy a naive similarity objective](#collapse-and-teacher-student-learning)

- [Freeze the encoder and compare object retrieval with scene retrieval](#evaluate-a-frozen-representation)

- [Few-shot and feedback](#few-shot-and-feedback)

- [Inspecting an embedding at object scale](#inspecting-an-embedding-at-object-scale)

</details>

## The training signal defines useful invariance

Self-supervision creates a learning target from the observations. Two transformed views of one image may be a positive pair, a masked patch may be a reconstruction target, or one model's output may supervise another view. The chosen transformations define what the representation should ignore. Cropping can remove the object of interest, and color invariance can be harmful if color is the operational attribute. Pretraining is not automatically neutral with respect to the downstream task.

<a name="start-with-a-case"></a>

## What two augmented views have in common

A wide image contains a tiny truck. One augmented crop includes it; another contains only the surrounding background. The training process still treats these as related views of the same source image.

![Two views of the same image. Same object? Wide image; Object crop; Background-only crop](assets/dl-self-supervision-toy.svg)

Try covering the truck in crop A. The road still gives you a way to match A to B. That shortcut might help retrieve a stretch of road while hurting vehicle retrieval. Inspect actual crop pairs at the scale the encoder sees.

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

### Put a number on a useful neighbor

Take two crops of the same car from consecutive frames and one crop of a different car. An encoder maps each crop to a vector. Suppose a distance function gives 0.7 between the first two vectors and 0.5 between the first and third. The different car is currently closer to your query than the same car.

A triplet objective can ask for the positive to be closer than the negative by a margin of 0.2. Its loss for this example is max(0, 0.7 − 0.5 + 0.2), or 0.4. If training moves the positive distance to 0.2 and the negative to 0.5, the loss becomes zero. This particular ordering now satisfies the margin.

The loss trusts the pairs you supplied. If a tracker switches identities, the positive could be a different vehicle. If your actual job is grouping all trucks rather than finding the same physical truck, treating every other truck as a negative can conflict with that goal. Inspect a few examples of each pair type before interpreting a training curve.

Contrastive learning can turn this into a multiple-choice question. In an InfoNCE objective, score each candidate by similarity divided by a positive temperature, then apply softmax and train on the correct choice. Suppose the correct crop scores 0.8 and a rival 0.6 before division. At temperature 0.2, the correct share is exp(4)/(exp(4) + exp(3)) ≈ 0.73.

<details>
<summary>Does lowering temperature help if the labels are wrong?</summary>

At temperature 0.1 the same choice gets about 0.88. The ranking stays fixed. You are sharpening the preference even if the higher-scoring car is actually the wrong one.

</details>

Larger batches or a queue of recent embeddings supply more rivals, including possible false negatives. Two samples treated as different by the training rule might depict the same vehicle.

For triplets, which rivals should you sample? Easy negatives already satisfy the margin. A semi-hard negative sits farther away than the positive but inside the margin. A hard negative is closer than the positive and might even be mislabeled. Compare these choices with random sampling using the same distance and normalization. Those choices set the scale of the margin.

### What does the training objective call similar?

Take a crop of a red truck and two altered versions of it. One is brighter, while the other has been cropped so tightly that only a wheel remains. Treating both as positive views asks the representation to keep them close. That may help with illumination changes. It may also teach the model to consider a partial view similar even when important information about truck type is missing.

<a name="worked-dl-self-supervision"></a>

## How far can the positive move before the triplet loss rises?

Take the original plane photo as your reference crop (the anchor), a second crop called positive and an unrelated negative. Let their distances from the anchor be p and n. Fix n = 0.6 and margin m = 0.2. We want n ≥ p + m. The shortfall p + m − n matters only when positive, which gives the triplet loss max(0, p + m − n).

![Triplet loss — p = 0.1 → 0 / p = 0.3 → 0 / p = 0.4 → 0 / p = 0.6 → 0.2 / p = 0.9 → 0.5](assets/probe-self-supervision.svg)

The negative stays 0.6 away and the margin is 0.2. Past a positive distance of 0.4, the loss encourages closing the gap even if the plane is missing.

```python
rows = []
for p in [.1, .3, .4, .6, .9]:
    rows.append((round(max(0, p + .2 - .6), 6),))
assert rows[-1] == (.5,)
print(rows)
```

Inspect a batch of paired crops at native resolution. Evaluate scene retrieval and object retrieval separately. Strong runway matches can coexist with poor aircraft matches because the training pairs rewarded the shared background.

<a name="collapse-and-teacher-student-learning"></a>

## Why identical embeddings can satisfy a naive similarity objective

What if the encoder simply returns (1, 0) for every input? Even a rule that requires unit-length vectors permits this failure, called **representation collapse**.

### Rewarding the match alone lets the empty runway tie for first

Use two unit vectors to test a shortcut. Let one view show an aircraft and the other a tighter crop of that plane. Include an empty runway as a negative example.

![Two aircraft crops and an empty runway all coincide after collapse. Separating the runway keeps the positive pair together.](assets/collapsed-views.svg)

Both encoders give the aircraft pair a dot product of 1. Only the right one gives the empty runway a lower score. A loss that compares only the two views cannot tell these encoders apart.

Now take away the explicit negatives. In the original self-supervised DINO, a teacher sees one crop and gives a distribution over learned outputs. A student sees a different crop and tries to predict that distribution. These outputs have no supplied names like “plane” or “road.” The teacher subtracts a running average from its scores (centering) to counter persistent favorites. A low temperature sharpens the distribution to discourage uniformly vague targets.

### DINO stops the teacher gradient (sg) and updates its weights by exponential moving average (ema)

Read “sg” as stop-gradient. The student learns by cross-entropy against the teacher’s fixed target for this step. Suppose a teacher weight is 2 and the updated student weight is 4. With illustrative momentum 0.9, the next teacher weight is 0.9 × 2 + 0.1 × 4 = 2.2. Blocking the loss gradient into the teacher still lets its weights change slowly. In the figure follow the horizontal arrow to see how.

[![Two views of one image enter DINO student and teacher branches; stop-gradient and an exponential moving average separate their updates.](assets/paper-figures/dino-fig2.webp)](assets/paper-figures/dino-fig2.webp)

Original figure from [Caron et al., Emerging Properties in Self-Supervised Vision Transformers (2021), Fig. 2](https://arxiv.org/abs/2104.14294). Open the image for full size.

<details>
<summary>Read the figure</summary>

Start at x and trace the two views. Which arrow updates the teacher, and what does “sg” block?

<details>
<summary>Show answer</summary>

EMA, an exponential moving average of student weights, updates the teacher. Stop-gradient blocks backpropagation through the teacher target. The student learns from the loss comparing its output with that target.

</details>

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

<a name="evaluate-a-frozen-representation"></a>

## Freeze the encoder and compare object retrieval with scene retrieval

DINOv2 and DINOv3 change aspects of the data and training recipe. Check the specific encoder’s license, patch size, normalization and output tokens. A pooled vector and a spatial grid support different tests.

Build a gallery with the same aircraft photographed again plus three alternatives. Include the same runway without a plane, a similar plane at a different airport and a different plane in the original scene. Which one should rank first? Decide whether the task is identity, category or place recognition before calling any of these a mistake.

Linear probing trains a small classifier on frozen features. KNN tests neighborhood structure. Fine-tuning changes the encoder as well as the head and has a different compute and overfitting profile. Report the number of labeled examples, class split and whether novel test categories were used in model selection. Strong image-level transfer does not establish precise instance localization. Crop context, object scale and resize strategy affect proposal embeddings.

For vector comparison, cosine similarity normalizes direction while Euclidean distance also reflects norms unless vectors are normalized. On unit vectors, squared Euclidean distance is 2−2 cosine similarity. Verify that stored and queried vectors use the same encoder, preprocessing and normalization. An index of mixed versions can return mathematically valid but semantically meaningless neighbors.

## Few-shot and feedback

Two labeled examples of a class have embeddings (1, 0) and (0, 1). Their mean (0.5, 0.5) is a class prototype. For cosine scoring, normalize that nonzero mean. With negative examples too, you can train a linear classifier such as an SVM. A Mahalanobis score weights deviations using the covariance of the labeled examples. Two samples reveal variation along only one direction, so you cannot invert their full 2D sample covariance. You could pool covariance across classes or shrink it toward a diagonal matrix with positive entries. Tune these choices without looking at the final query labels and report uncertainty.

## Inspecting an embedding at object scale

With a frozen encoder, changing only the crop context or resize policy isolates a small but important part of the retrieval system. The nearest images show whether the representation follows the object, the background or an attribute such as colour. Proposal recall remains a separate limit: a good embedding cannot retrieve a crop the detector never produced.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://arxiv.org/abs/2003.08505](https://arxiv.org/abs/2003.08505)

- [https://cs231n.stanford.edu/slides/2025/lecture_12.pdf](https://cs231n.stanford.edu/slides/2025/lecture_12.pdf)

- [https://kevinmusgrave.github.io/powerful-benchmarker/papers/mlrc/#examples-of-unfair-comparisons-in-metric-learning-papers](https://kevinmusgrave.github.io/powerful-benchmarker/papers/mlrc/#examples-of-unfair-comparisons-in-metric-learning-papers)

- [https://lilianweng.github.io/posts/2019-11-10-self-supervised/](https://lilianweng.github.io/posts/2019-11-10-self-supervised/)

- [https://lilianweng.github.io/posts/2021-05-31-contrastive/#moco--moco-v2](https://lilianweng.github.io/posts/2021-05-31-contrastive/#moco--moco-v2)

</details>

<!-- trainee-navigation -->
[← Previous — Deep learning intuition: find the bottleneck](dl-intuition.md) · [Next → — Autoencoders, VAEs, GANs and diffusion](dl-generative.md)
<!-- /trainee-navigation -->
