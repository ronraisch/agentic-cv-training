# Embeddings, VLMs and open-vocabulary detection

<!-- trainee-navigation -->
[← Previous — Cloud segmentation research project](../../labs/research/04-clouds.md) · [Next → — Video representations and consumer questions](06-video.md)
<!-- /trainee-navigation -->

## Which answer can you draw on the image?

![Three possible outputs for the same car are a similarity score of 0.84, a rectangle and the words “a yellow car”.](../reading/assets/openings/lesson-07.svg)

<details>
<summary>Check your prediction</summary>

The rectangle gives coordinates. The score can rank similar images, and the description can answer a question about colour. Choosing a model starts with the information its caller actually needs.

</details>

[Deep Learning syllabus](../syllabi/deep.md) · [Ordinary-camera video](../../labs/research/05-video.md)


Required before the Part 4 video baseline. Count about two hours of study and self-check within the
[DL study estimate](../syllabi/deep.md#viewing-and-study), and one hour of probing within the
[ordinary-camera video work allocation](../training/EXERCISE_INDEX.md#assignments-in-order).
Use the same images throughout so you can compare what each model tells you.

<a name="three-tools-three-output-contracts"></a>

## A ranked list, a bounding box and a sentence serve different tasks

A colleague asks you to “find the yellow car”. Hand them a ranked album, a box drawn on one picture or the sentence “the car is yellow”. Which one lets them crop it?

| What the colleague needs | What you give the model | What comes back |
|---|---|---|
| Similar pictures | A crop or supported query for an embedder such as [CLIP](https://github.com/openai/CLIP) | A vector to compare with a gallery |
| A place to cut | An image and phrase for an open-vocabulary detector such as [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) | Boxes, scores and phrase associations |
| An answer in words | A frame or supported video and question for a generative VLM such as [Qwen2.5-VL](https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl) | A sequence of generated tokens |

The middle row gives the crop coordinates. Some models support several roles. These examples illustrate interfaces. Check what’s actually approved and installed locally.

<a name="build-an-embedding-intuition"></a>

## Swap the road to check what the embedding remembers

Photograph one car on two roads. Add another car on the first road. Search with the first image. Did you just build a vehicle finder or a road finder?

Let the query be (1, 0), the same car elsewhere (0.8, 0.6) and the other car (0, 1). These illustrative vectors already have length one. For real nonzero vectors, divide by their lengths first. Their dot product is then the cosine of the angle between them.

```python
query = (1, 0)
gallery = [(1, 0), (.8, .6), (0, 1)]
print([sum(x*y for x, y in zip(query, v)) for v in gallery])
```

The scores are 1, 0.8 and 0. Zero means perpendicular in this learned space. A score of 0.8 gives no guarantee of 80% accuracy. Contrastive training rewards matching captions and images relative to mismatches. That joint training gives directions shared meaning. Two unrelated models can each return 768 numbers with completely different meanings.

Repeat the search with a tight crop. Draw the car after resizing, dividing into patches and pooling. Which step could erase it? For video, reverse the frames before averaging. The same mean can represent a car arriving or leaving.

![Even an empty road gives one candidate the larger score.](../reading/assets/worked/dl-vision-language-0.svg)

Try zero-shot classification by offering two descriptions. Add a third. Even if the first two similarities stay fixed, the denominator of softmax changes. Score independent questions separately. With a few labels, compare average class vectors (prototypes) and a linear head on frozen features. Fine-tuning changes the encoder and the cost of maintaining cached results. Record how many labels and how much compute each option needs.

<a name="open-vocabulary-is-not-unlimited-visual-competence"></a>

## Changing the prompt can change which box wins

Try “car”, “vehicle” and “yellow car” on one image. A closed-set detector has a fixed menu. Here you supply text. When the model links the phrase to a location, it grounds the phrase. A global score gives you no location. An unlabelled mask gives you no name.

Inspect query syntax, threshold definitions and coordinate units. Map boxes back to the source and draw them. Now put a white car beside a yellow wall. Count false matches, duplicates and misses. Pick prompts and thresholds on development examples, then freeze them. A zero-shot task may still involve concepts seen in pretraining. Test unfamiliar languages, small objects and new settings directly.

<a name="vlm-intuition-and-limits"></a>

## Verify the model’s words against a crop and its surroundings

A generative vision-language model lets a language decoder consult visual features while choosing one token at a time. Give it a clear crop, a blurry one and an empty road. It can write perfectly valid JSON about a car that never existed. Compare with independent labels. Record “no”, “insufficient evidence” and “couldn’t parse” separately.

Before accepting a story about an event, inspect which frames reached the processor. More frames, pixels and prompt tokens can increase memory and time. Neither a fluent explanation nor the likelihood of its words establishes local accuracy.

<a name="use-an-open-model-deliberately"></a>

## Pin the model and processor so another reader can replay the result

Try reopening yesterday’s result in a fresh process. Start from the approved model card and inference example. Record the checkpoint and code revisions, dependencies, weight and code licences, supported inputs, languages, dtype, device requirements and known limits. Downloadable weights can still have usage restrictions.

Load the local bundle with its config, weights, processor, tokenizer, chat template where needed and matching postprocessor. Review custom code before execution. A missing file calls for inspecting the bundle. Resist enabling remote code or installing unreviewed packages to silence an error.

For a compatible Transformers version use `HF_HUB_OFFLINE=1` and `local_files_only=True` with an explicit local path. Check the pinned API. Use evaluation mode and an inference context. Run one known sample and compare input shapes, ranges and original-coordinate outputs after a fresh load. Save hashes and actual settings. If preprocessing or encoder changes, recompute vectors and recheck downstream heads. Measure memory, speed and held-out quality locally. Keep model-card numbers separate.

<a name="one-hour-intuition-probe-not-three-deployments"></a>

## Spend one hour comparing all three outputs on the same images

Use [the prepared data](../reference/DATASETS.md#embedding-vlm-and-open-vocabulary-probe), about 12–20 labelled COCO images, a few small-object DOTA examples and a few assigned ordinary-camera clips. Keep a small check set untouched while choosing prompts. This is a sanity check.

1. **First 20 minutes.** Encode a tiny gallery with the approved local embedder. Normalize, retrieve by image and by text if supported, vary descriptions and compare full frame with crop. Find a counterexample. If the required bundle is missing, report the block.
2. **Next 20 minutes.** Trace detector and VLM outputs on the same images. Run them if available or inspect mentor-supplied results with exact inputs, prompts, processor and model revisions, generation settings and postprocessing. Label saved runs as supplied. Find a miss or an unsupported claim.
3. **Last 20 minutes.** Match three questions to three output types. Show where evidence disappeared, the reload result, one failure and an experiment that could prove your explanation wrong. Have your agent sketch the system and challenge the score interpretation. Verify independently and explain without the agent.

Leave the later video requirements for their own exercise. You haven’t committed to a VLM by trying one.

<a name="selected-primary-references"></a>

## Primary papers on representation, localization and visual language

The examples above work offline. For the two-hour study block use approved local excerpts where available. The original sources identify the passages to mirror.

- [CLIP README](https://github.com/openai/CLIP) on feature extraction and zero-shot classification.
- [Grounding DINO interface](https://huggingface.co/docs/transformers/model_doc/grounding-dino) on processing an image and query and recovering boxes.
- [Qwen2.5-VL interface](https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl) on tracing one image or frame through generation.
- [Transformers offline installation](https://huggingface.co/docs/transformers/installation) on local files and offline mode.

<!-- trainee-navigation -->
[← Previous — Cloud segmentation research project](../../labs/research/04-clouds.md) · [Next → — Video representations and consumer questions](06-video.md)
<!-- /trainee-navigation -->
