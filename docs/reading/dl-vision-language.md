# CLIP, VLMs, open-vocabulary detection and open-model use

<!-- trainee-navigation -->
[← Previous — Depth maps and optional camera pose](dl-3d.md) · [Next → — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Find the red car near the roundabout. Take your time.

![A red building and a white car sit by a roundabout. The only red car is far down the road.](assets/openings/dl-vision-language.svg)

Imagine you have to circle the object that proves your answer. Which pixels would you mark?

<details>
<summary>Check your prediction</summary>

The frame contains red, a car and a roundabout. The nearby red thing is a roof. The nearby car is white. The red car is at the other end of the road. Ask which object satisfies every part of the question, then agree on what “near” means.

</details>

<details>
<summary>Jump to a concept</summary>

- [Two ways to connect text and images](#two-ways-to-connect-text-and-images)

- [Zero-shot labels and prompts](#zero-shot-labels-and-prompts)

- [Open-vocabulary localization](#open-vocabulary-localization)

- [VLM reasoning and uncertainty](#vlm-reasoning-and-uncertainty)

- [Using an open model responsibly in an experiment](#using-an-open-model-responsibly-in-an-experiment)

- [Comparing whole-image and region-level evidence](#comparing-whole-image-and-region-level-evidence)

</details>

## Two ways to connect text and images

A dual encoder such as CLIP maps images and text into a shared space. Compare their normalized vectors to rank descriptions. A generative vision-language model, or VLM, uses visual features and a text prompt to produce an answer token by token.

Ask three questions about one frame. “Which frames resemble this one?” needs a ranking. “Where is the truck?” needs a spatial answer. “Did it enter the yard?” needs observations across time. These outputs require different evidence even when the same encoder participates in each system.

A dual encoder computes one vector per input independently. This lets you precompute a gallery and score many text queries cheaply. A generative VLM projects visual features into a representation the language model can read, then predicts answer tokens. Its output depends on wording and decoding as well as the visual input.

| Question | Typical output | What to check |
| --- | --- | --- |
| Which images look relevant? | Ranked images | Relevance of the returned images and missed small objects |
| Where is each car? | Candidate boxes or masks | Matches to labelled objects and duplicate or missed detections |
| Is a red car near the roundabout? | Generated answer | Whether the image supports the object, attribute and spatial relation |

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

For zero-shot classification, write candidate descriptions and compare each with the image. Try several phrasings on validation data. Record the exact candidates, since adding another description changes the normalized scores.

For an image and several text descriptions, normalize each vector and compute cosine scores. A learned scale can make softmax over the candidates very sharp. If the first two scaled scores tie, each receives half the mass. Add an equally plausible third and each receives a third although the image is unchanged. Validate the entire prompt set and use independent decisions for labels that can coexist.

[![CLIP contrastive pretraining, text-derived classifier and zero-shot image scoring.](assets/paper-figures/clip-fig1.webp)](assets/paper-figures/clip-fig1.webp)

Original figure from [Radford et al., Learning Transferable Visual Models From Natural Language Supervision (2021), Fig. 1](https://proceedings.mlr.press/v139/radford21a.html). Open the image for full size.

**Read the figure**

Choose one image row in the training matrix. Which caption should win, and where do the candidate texts come from at inference?

<details>
<summary>Show answer</summary>

The paired caption sits on the diagonal because the batch was ordered in pairs. At classification time the text encoder embeds descriptions of candidate classes. A new image competes against those descriptions, so the choice of candidates matters.

</details>

<a name="start-with-a-case"></a>

## When the best text match names an absent object

Offer only “red car” and “blue car” for an empty road. One still wins. Include empty scenes in validation and choose a rejection policy for weak evidence. A high relative score alone gives no calibrated guarantee.

Compare a red car, a white car beside a red sign and an empty road under the same prompts. If all three favour “red car” over “blue car”, inspect the absolute scores and the crops. A direction associated with red may dominate the class comparison. Add examples where the object is absent and estimate how frequently the rejection policy fails. Keep the final examples separate from prompt selection.

![“Red car” wins. There is no red car. “Red car”: 0.31; “Bicycle”: 0.28; Neither may be present](assets/dl-vision-language-toy.svg)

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

## Open-vocabulary localization

An open-vocabulary detector uses a text description to score localized regions. Draw the returned boxes and inspect whether the colour belongs to the car or nearby pavement. A small crop can remove the roundabout needed to answer the spatial question.

A phrase-grounding model links text tokens to regions. Check whether the returned score refers to a whole phrase, a token or a detection. Convert normalized coordinates using the size the processor used, then reverse padding and resizing. Overlay the result on the original image. A box over the whole street can score well for a phrase while failing the requirement to locate individual cars.

For OWL-V2 or Grounding DINO, check the local processor’s supported query format and threshold conventions. Time image decoding, text encoding, GPU inference and box conversion separately. Reusing text features can change the cost of a fixed vocabulary compared with a fresh user query on every image.

## VLM reasoning and uncertainty

Give the VLM a detailed crop and a wider view with the same candidate marked. Ask which evidence supports each part of the claim and allow an uncertain answer. Check the spatial relation from coordinates when possible.

Give the model a question with three possible outcomes, present, absent and insufficient evidence. Check the decoded image or sampled frames yourself. If the event falls between samples, the correct operational response may be uncertainty. Track malformed answers separately. A model that always abstains can make accepted-case accuracy look perfect while solving almost no cases. Report both coverage and error.

## Using an open model responsibly in an experiment

Record the local checkpoint, revision, preprocessing, prompt and decoding settings. Check the model’s usage terms and required files before moving it offline. Test on known positives, confusing negatives and genuinely unreadable cases.

A checkpoint may need a matching tokenizer, chat template, image processor and generation configuration. Load the approved local bundle in a fresh process with network access disabled. Record actual image size, token count, frame selection, model revision, dtype and device. Measure peak memory and elapsed time including preprocessing and decoding. A published parameter count omits the cost of activations and generated context.

## Comparing whole-image and region-level evidence

Compare whole images, object crops and paired views on the same examples. Break errors into missed candidates, wrong colours and wrong spatial relations. Each suggests a different change.

Pair each full image with a detailed crop and a wider view retaining landmarks. Keep the question and decoding settings fixed. Label separately whether the object exists, whether its attribute is visible and whether the spatial relation holds. A crop that fixes colour but removes the landmark has solved only one subproblem. Compare answers on matched cases and include hard negatives from the same sites.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_16.pdf](https://cs231n.stanford.edu/slides/2025/lecture_16.pdf)

</details>

**Try it yourself**

The crop shows a red car clearly but contains no landmarks. Which part remains unresolved?

<details>
<summary>Check my reasoning</summary>

Its position relative to the roundabout. Recover the crop coordinates in a wider view and apply a defined distance rule.

</details>

<!-- trainee-navigation -->
[← Previous — Depth maps and optional camera pose](dl-3d.md) · [Next → — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md)
<!-- /trainee-navigation -->
