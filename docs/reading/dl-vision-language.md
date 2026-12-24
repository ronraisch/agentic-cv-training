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

- [A text match can name the scene without locating the car](#two-ways-to-connect-text-and-images)

- [Zero-shot classification compares the image with candidate phrases](#zero-shot-labels-and-prompts)

- [A winning prompt can describe an absent object](#start-with-a-case)

- [Open-vocabulary detection scores regions against a phrase](#open-vocabulary-localization)

- [The crop can prove colour while the wide shot establishes location](#vlm-reasoning-and-uncertainty)

- [Save the actual resized input alongside the model revision](#using-an-open-model-responsibly-in-an-experiment)

- [Compare the frame, the car and the background separately](#comparing-whole-image-and-region-level-evidence)

</details>

<a name="two-ways-to-connect-text-and-images"></a>

## A text match can name the scene without locating the car

Give three people the opening picture. One files it under “traffic”. One draws a box around each car. The third writes “the red car is too far away”. All three have read the same image. Which answers would let you check the distance yourself?

| Query | Answer format |
| --- | --- |
| Which scene? | label |
| Where is the car? | box |
| What happened? | sentence |

In a dual encoder such as CLIP, one network turns the frame into a vector and another turns the phrase into a vector. We can save the image vectors overnight and score new phrases in the morning. A vision-language model that generates text can instead let a language decoder consult visual features as it writes each word. Ask it why and you may get an explanation. You still need a way to check which pixels support it.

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

<a name="zero-shot-labels-and-prompts"></a>

## Zero-shot classification compares the image with candidate phrases

Put one image and three descriptions on your desk. Encode each separately. Divide each vector by its length. The dot product of two normalized vectors is their cosine similarity. The description with the largest score wins. We just built a classifier without fitting a new head on labelled examples of these categories. That’s zero-shot classification.

Try “a car”, “a red car seen from above” and “an overhead photograph of a red vehicle” on the same held-out images. Did the ranking change because of colour, viewpoint or wording? Choose a prompt policy on validation examples before evaluating. In the paper figure, follow one image across the row to see how the model learned to compare descriptions.

[![CLIP contrastive pretraining, text-derived classifier and zero-shot image scoring.](assets/paper-figures/clip-fig1.webp)](assets/paper-figures/clip-fig1.webp)

Original figure from [Radford et al., Learning Transferable Visual Models From Natural Language Supervision (2021), Fig. 1](https://proceedings.mlr.press/v139/radford21a.html). Open the image for full size.

**Read the figure**

Choose one image row in the training matrix. Which caption should win, and where do the candidate texts come from at inference?

<details>
<summary>Show answer</summary>

The paired caption sits on the diagonal because the batch was ordered in pairs. At classification time the text encoder embeds descriptions of candidate classes. A new image competes against those descriptions, so the choice of candidates matters.

</details>

<a name="start-with-a-case"></a>

## A winning prompt can describe an absent object

Here’s a particularly cooperative road. It will give you a winning car colour even at three in the morning with absolutely no traffic.

![The empty road scores 0.24 for red car and 0.20 for blue car. A forced choice always picks a colour.](assets/worked/dl-vision-language-0.svg)

The empty road scores 0.24 for red car and 0.20 for blue car. A forced choice always picks a colour.

Use a softmax to turn the scores into shares of the total. Subtract the maximum before exponentiating for numerical stability. What happens if we simply multiply both scores by a large positive number?

```python
from math import exp
scores = [.24, .20]
for scale in (1, 20, 100):
    votes = [exp(scale*(s-max(scores))) for s in scores]
    print(scale, round(votes[0]/sum(votes), 3))
```

```text
1 0.51
20 0.69
100 0.982
```

The winner stayed put. Its share changed dramatically without adding a single pixel. A learned scale has the same mathematical role. A share among offered labels is a dangerous substitute for a probability of presence. Include empty roads and white cars beside red signs. Use those cases to test an abstention rule and report how many real cars it rejects.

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

<a name="open-vocabulary-localization"></a>

## Open-vocabulary detection scores regions against a phrase

Keep the text query and shrink the evidence to a region. An open-vocabulary detector scores localized candidates against descriptions. A phrase-grounding model can associate particular words with particular regions. Draw the boxes on the original. Does “red” land on the roof while “car” lands on the white car?

| Candidate region | Red car | Red roof |
| --- | --- | --- |
| Driveway | 0.84 | 0.14 |
| Warehouse | 0.12 | 0.87 |

For OWL-V2 or Grounding DINO, inspect the local processor’s query format, score definitions and thresholds. Undo padding and scale before measuring. If “near” means within 30 pixels in this camera, define the two points first. A car centre six pixels from the rim of a large circle can be a long way from its centre.

<a name="vlm-reasoning-and-uncertainty"></a>

## The crop can prove colour while the wide shot establishes location

Give the reader a tight crop to judge colour and a wider frame with the same candidate marked to judge location. Ask for present, absent or insufficient evidence, with a region supporting the answer. Then change only the mark. An unchanged answer about a different car deserves investigation.

![The tight crop shows red paint. Only the wide view places the car beside the roundabout.](assets/atlas/30-4.svg)

Test an obscured car separately from an empty road. An honest “can’t tell” on the first is useful. On the second it may cost a human review. Keep both outcomes in the report.

<a name="using-an-open-model-responsibly-in-an-experiment"></a>

## Save the actual resized input alongside the model revision

Save the checkpoint revision, usage terms, image processor, tokenizer, chat template, prompt and decoding settings together. Try loading them with the network disabled. A missing tokenizer can stop a perfectly good set of weights from answering even one question.

| Original car | Input width | Car seen |
| --- | --- | --- |
| 8 px in 2048 | 512 | 2 px |
| 8 px in 128 | 512 | 32 px |

Record the actual resized input too. The reader may have received a two-pixel fleck where you saw a car. Compare with a manually supplied crop under the same question before assigning blame to reasoning.

<a name="comparing-whole-image-and-region-level-evidence"></a>

## Compare the frame, the car and the background separately

Run the opening case three times. Save the whole-frame ranking, the region scores and the final judgement. Supply a verified region on the last run. If that rescues the answer, inspect the proposals. If even the verified crop fails, isolate colour with the tight view and distance with the wide one. A single end-to-end accuracy number would have buried that distinction.

| Evidence | Colour | Location |
| --- | --- | --- |
| Tight crop | clear | unknown |
| Wide shot | unclear | clear |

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
