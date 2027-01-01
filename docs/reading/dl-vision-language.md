# CLIP, VLMs, open-vocabulary detection and open-model use

<!-- trainee-navigation -->
[← Previous — Depth maps and optional camera pose](dl-3d.md) · [Next → — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Can a model assign 99% to “red car” on an empty road?** Give it only “red car” and “blue truck” as possible labels. A normalized comparison must divide all its probability between them, even if both descriptions fit badly.

Suppose someone wants to search images using a phrase such as “red car near a roundabout.” A system may rank images by similarity to the phrase, answer a question about a selected image or return a region containing the object. These outputs require different evidence. Start with how an image and a phrase can be compared at all.

<details>
<summary>Jump to a concept</summary>

- [Matching and generation answer different questions about a scene](#two-ways-to-connect-text-and-images)

- [Zero-shot labels and prompts](#zero-shot-labels-and-prompts)

- [Prompt competition can change confidence without changing the image](#worked-dl-vision-language)

- [Ground each proposed label in a region before checking location](#open-vocabulary-localization)

- [Test the spatial claim by moving the car away from the roundabout](#vlm-reasoning-and-uncertainty)

- [Using an open model responsibly in an experiment](#using-an-open-model-responsibly-in-an-experiment)

- [Comparing whole-image and region-level evidence](#comparing-whole-image-and-region-level-evidence)

</details>

<a name="two-ways-to-connect-text-and-images"></a>

## Matching and generation answer different questions about a scene

### One frame, three different requests

Give a model an image of a roundabout and ask it to choose between red car, crane truck and empty road. An image–text encoder can compare the image vector with vectors for those phrases. It returns a ranking over the phrases you offered. A high relative score can still occur when all three choices are poor descriptions.

Now ask where the red car is. A whole-image score has no box coordinates. An open-vocabulary detector can take the phrase and return candidate regions with scores. You can check whether the region actually overlaps the car and whether the score changes when you crop away the background.

Finally ask whether the red car is entering the roundabout. A generative vision–language model can produce a sentence. Entering is a claim about motion, so one frame may leave it ambiguous even if the car is visible. Matching an image, locating an object and explaining an event produce different outputs and need different evidence.

How can a sentence and a photograph be close? CLIP (Contrastive Language–Image Pre-training) trains two encoders together. Take a batch with a car photo and a truck photo, each with its caption. Score all four pairings. For the car photo, training favors its caption over the truck caption. For the car caption, it favors its photo over the truck photo. Repeat across batches and the two encoders learn a shared space. This is a dual encoder.

### Use the output that matches the question

Trace one row of that comparison. Suppose the unit image vector is (1, 0) and the unit text vectors are (0.8, 0.6) for “car” and (0.6, 0.8) for “truck”. Their dot products with the image are 0.8 and 0.6. To search a gallery, keep the “car” column and rank the images down it. Can you point to a pixel from that column alone?

| Question | Typical output | What to check |
| --- | --- | --- |
| Which images look relevant? | Ranked images | Relevance of the returned images and missed small objects |
| Where is each car? | Candidate boxes or masks | Matches to labelled objects and duplicate or missed detections |
| Is a red car near the roundabout? | Generated answer | Whether the image supports the object, attribute and spatial relation |

A generative vision–language model (VLM) feeds visual features to a language model that predicts one token at a time. It can finish “The car is entering…” from familiar wording even when the frame leaves motion ambiguous. Ask which extra frame would settle the question.

### Self-check

A user asks for the coordinates of every visible red car. Which output directly addresses the request?

- A. Localized candidates for the phrase

- B. One similarity score for the whole image

- C. A ranking of scene captions

- D. A yes/no response only

<details>
<summary>Show answer and explanation</summary>

**A. Localized candidates for the phrase**

Coordinates require region-level evidence. Image-level similarity or an answer about presence does not locate individual cars.

</details>

## Zero-shot labels and prompts

Zero-shot classification compares an image against text candidates without fitting a task-specific classifier on labeled examples from those classes. The candidate set, wording and context affect results. Softmax over candidate similarities normalizes relative scores within that set; adding another candidate can change probabilities without changing the image. It is not an object-presence probability calibrated for arbitrary deployment scenes.

If you have three labeled crops per class, you can average their embeddings to form a typical example, or prototype, for each class. Comparing with these prototypes is one few-shot approach. Another fits a linear classifier on the vectors. A novel label in your experiment may still describe something familiar from pretraining. Check new instances independently.

[![CLIP contrastive pretraining, text-derived classifier and zero-shot image scoring.](assets/paper-figures/clip-fig1.webp)](assets/paper-figures/clip-fig1.webp)

Original figure from [Radford et al., Learning Transferable Visual Models From Natural Language Supervision (2021), Fig. 1](https://proceedings.mlr.press/v139/radford21a.html). Open the image for full size.

<details>
<summary>Read the figure</summary>

In panel 1, identify which cells are the matched image–caption pairs. In panel 3, find what replaces the training captions when a new image is classified.

<details>
<summary>Show answer</summary>

The matched pairs lie on the diagonal. At inference, the text encoder embeds prompts built from the candidate labels. The image embedding is compared with those prompt embeddings.

</details>

</details>

<a name="start-with-a-case"></a>

## When the best text match names an absent object

An image encoder gives “red car” a higher similarity than “bicycle.” If these are the only candidates, red car wins. It may still be absent: the comparison ranks supplied descriptions rather than establishing that one must be true.

![“Red car” wins. There is no red car. “Red car”: 0.31; “Bicycle”: 0.28; Neither may be present](assets/dl-vision-language-toy.svg)

Try a photograph of a red sign on an empty road. Compare the full scene with a crop around the sign and another that excludes it. If “red car” drops only when you remove the sign, you have a clue about a color shortcut. Check more labeled scenes before drawing a conclusion.

### Self-check

An image ranks red car above bicycle in a two-label similarity comparison. What does that establish?

- A. A car is present with probability 1

- B. Red car is the higher-scoring candidate in that comparison

- C. The model found the car's location

- D. There are no bicycles in the image

<details>
<summary>Show answer and explanation</summary>

**B. Red car is the higher-scoring candidate in that comparison**

Relative similarity says which candidate ranks higher. It does not establish presence, localization or calibrated probability.

</details>

<a name="worked-dl-vision-language"></a>

## Prompt competition can change confidence without changing the image

Start a new example. A cosine lies between −1 and 1. Before softmax, CLIP scales it by a learned positive factor. Suppose that factor is 10. Cosines of 0.5 for red car and 0 for truck give scores of 5 and 0. With only those choices, red car gets 100/(1 + exp(−5)) ≈ 99.33%. Add an empty-road prompt whose score varies. The red share is exp(5) divided by the sum of all three exponentials. Divide numerator and denominator by exp(5) to see only score differences.

![Red-car share (%) — empty = -5 → 99.33 / empty = 2 → 94.65 / empty = 5 → 49.83 / empty = 8 → 4.741](assets/probe-vision-language.svg)

When the empty-road score is 5, the denominator becomes 1 + exp(−5) + 1. An equally scored empty-road prompt nearly halves its share. Even a large closed-list probability needs an absent-object test.

```python
from math import exp
rows = [(100/(1+exp(-5)+exp(s-5)),) for s in [-5, 2, 5, 8]]
assert rows[0][0] > 99 and rows[-1][0] < 5
print(rows)
```

For the roundabout query, keep separate checks for the car, its color and its location. Test an empty roundabout and a red car far away. A global score can increase on either scene without satisfying the whole request.

<a name="open-vocabulary-localization"></a>

## Ground each proposed label in a region before checking location

Suppose a detector proposes just two regions, the sign and the road, missing a tiny car. Even a perfect classifier of those crops cannot recover the car. Count how many labeled objects have an overlapping candidate before classification (proposal recall). Then check which survive scoring. Some open-vocabulary detectors, such as OWL-ViT and OWL-V2, score text against local features and predict boxes directly. Check how your particular checkpoint produces candidates.

Associating a phrase with a region is called grounding. Give a promptable segmenter the sign’s box and it might outline the sign beautifully. If a VLM called that box a car, the accurate outline still leaves you with the wrong label.

Thresholds depend on classes, prompts, scale and sensor. Evaluate positive recall and confusing negatives on independent target data. An absence of returned boxes may reflect a candidate limit, crop choice or low resolution rather than true absence. Save prompts, scores and model identity with outputs so errors can be diagnosed.

<a name="vlm-reasoning-and-uncertainty"></a>

## Test the spatial claim by moving the car away from the roundabout

Take three labeled examples. One contains a red car near the roundabout. A second shows the same intersection empty. A third contains a red car on a distant road. An answer of “yes” on all three gives one correct answer and two distinct failures. The empty scene tests whether the model requires vehicle evidence. The third tests whether it uses distance. Define “near” before collecting the labels, for example a center within 20 metres of the mapped boundary on a georeferenced image.

A VLM can describe a scene, compare hypotheses or answer a bounded question. Ask for observable evidence and allow abstention, but verify against annotated examples. It can exploit language priors or overlook fine visual differences. A verbal confidence statement is not a measured uncertainty estimate. Test counterexamples with absent objects, misleading text and changed spatial relations.

## Using an open model responsibly in an experiment

Read the model card for intended tasks, input normalization, supported resolutions, checkpoint loading, output convention and use conditions. Freeze the chosen revision and weights, record their hash and load from an approved local path. Tokenizer/processor versions are part of the model interface. A forward method existing in a repository does not establish that a particular exported checkpoint uses it. Confirm a real loaded checkpoint and a consumed output.

Benchmark the whole path: preprocessing, tiling/cropping, GPU execution, merging and downstream decisions. In a proposal/embedding/classifier system, evaluate each stage and the end-to-end result. A verifier can improve precision while reducing recall or adding substantial latency. Decide its use from measured tradeoffs, and retain a route for uncertain examples to be reviewed.

## Comparing whole-image and region-level evidence

Try a fourth scene with a blue car beside the roundabout and a red truck 70 metres away. The model finds “red”, “car” and “roundabout”. Should you count a hit?

<details>
<summary>Check the two boxes</summary>

No. Compare whole-image and crop scores for each vehicle, including a tiny example. Check color on the same instance as the vehicle type, then measure that instance’s distance in the mapped frame. A tight crop alone may hide the roundabout. If you lack the map scale, report that the 20-metre test remains unresolved.

</details>

Keep the two boxes with the original frame so another reader can check your decision.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_16.pdf](https://cs231n.stanford.edu/slides/2025/lecture_16.pdf)

</details>

<!-- trainee-navigation -->
[← Previous — Depth maps and optional camera pose](dl-3d.md) · [Next → — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md)
<!-- /trainee-navigation -->
