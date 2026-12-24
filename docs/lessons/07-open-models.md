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

## Three tools, three output contracts

| Tool | Mental model | Input and output | Example reference |
|---|---|---|---|
| Embedder | A learned coordinate system; distance reflects what training made similar | Image/clip to vector; aligned text encoder may put text in a comparable space | [CLIP](https://github.com/openai/CLIP) |
| Open-vocabulary detector | Search the image for regions matching text concepts | Image plus category names/phrase to boxes, scores and phrase associations | [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) |
| Generative VLM | Condition a language decoder on visual evidence and a prompt | Image/video plus question to generated tokens | [Qwen2.5-VL interface](https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl) |

These are illustrative established references, not a claim that they are the newest/best choice or
already installed internally. A VLM is a broad term; here it means a generative visual assistant.
Some models span several roles, but their particular input/output and evaluation still matter.

## Build an embedding intuition

Find two photographs of the same car on different roads and a third showing a different car on the first road. Which pair do you expect an image search to return? An embedding encodes whatever distinctions helped its training objective. Background may win.

Take the unit vectors (1, 0), (0.8, 0.6) and (0, 1). Their dot products with the first are 1, 0.8 and 0. For nonzero vectors, divide each by its length first to get cosine similarity. Zero means perpendicular in this space. It says nothing by itself about contradictory meanings. A score of 0.8 gives no guarantee of an 80% success rate.

Contrastive training rewards matching images and captions relative to mismatches. That shared training makes text queries possible. Two unrelated encoders can both output 768 numbers and disagree completely about what each direction means. Check compatibility again after a revision.

Try zero-shot classification by comparing an image with candidate descriptions. Add a third description and watch the softmax shares change. Even an empty road gets a winner. For independent questions, score each separately. With a few labels, average examples into class prototypes or learn a linear classifier on frozen vectors. Fine-tuning changes the encoder itself. Compare label cost, compute and maintenance.

Repeat the search on a vehicle crop. Resizing a full tile may erase the car. Averaging frame vectors may erase order. Sketch what survives each crop, resize, patch projection and pooling operation.

## Open vocabulary is not unlimited visual competence

Ask for “car”, “vehicle” and “red car” on the same image. A closed-set detector offers fixed categories. An open-vocabulary detector lets you supply text. A phrase becomes grounded when the model associates it with a region. A global match gives you no box, and an unlabelled mask gives you no category.

Read the phrase syntax and coordinate convention for your detector. Map boxes back to the original image. Count misses, duplicates and cases where a red background fools the model. Scores can shift with wording. Choose prompts and thresholds on validation data and check them on untouched examples. A zero-shot benchmark can still include concepts seen during pretraining. Test new languages, small objects and new domains directly.

## VLM intuition and limits

A generative vision-language model passes visual features to a language model that writes an answer one token at a time. More pixels, frames and prompt tokens can raise cost. A valid JSON answer is easy to parse and can still describe an object that never appeared.

Show an empty crop, an ambiguous crop and a clear one. Compare the answers with independent labels. Keep “no”, “insufficient evidence” and “failed to parse” separate. Check which frames reached the model before trusting an event claim. A fluent explanation, a token probability and a public benchmark score each leave local reliability to be measured.

## Use an open model deliberately

1. Start from the task and required contract: vector retrieval, spatial detection or generated
   answers. Read a model card and a small official inference example for the approved candidate.
2. Record exact repository/checkpoint revision, code/package versions, model and weight terms,
   supported inputs/languages, parameter dtype, device/memory requirements and known limitations.
   Public weights are not automatically an unrestricted open-source release. Parameter count alone
   does not determine activation memory or latency; large images/many frames can be expensive.
3. Prepare an approved local bundle: weights, config, image/video processor, tokenizer/chat template
   where needed, and dependencies. Use that checkpoint's preprocessing and output postprocessor.
   A copied weights file alone may be insufficient. Review custom code before approving execution;
   do not fix load errors by blindly enabling trust_remote_code or installing arbitrary packages.
4. Load from an explicit internal path with the version-supported offline controls. For Transformers,
   [offline guidance](https://huggingface.co/docs/transformers/installation) describes HF_HUB_OFFLINE=1
   and local_files_only=True. Verify the exact pinned API. Check eval mode and inference/autograd scope.
5. Run one known sample, inspect shapes/ranges and original-coordinate outputs, then reload in a
   fresh process. Record artifact/processor hashes and actual executed settings. Encoder or
   preprocessing changes invalidate cached features and may invalidate downstream heads.
6. Measure actual behavior on a tiny held-out set before choosing it. State observed versus inferred
   speed, memory and accuracy; never copy model-card benchmark numbers into a local result table.

## One-hour intuition probe, not three deployments

Reuse [the prepared data](../reference/DATASETS.md#embedding-vlm-and-open-vocabulary-probe): about 12-20 COCO
images with existing annotations, a few small-object DOTA examples and a few already assigned
ordinary-camera clips. Separate prompt-development examples from a small untouched check set.
This is an illustrative sanity check, not a statistically reliable benchmark or another dataset.

- Spend 20 minutes on a real approved local embedder: encode a tiny gallery, normalize vectors,
  retrieve neighbors for an image/text query if supported, and vary candidate descriptions. Compare
  a full image with a crop. Report a counterexample, not just a successful match.
- Spend 20 minutes tracing a prepared open-vocabulary detector and VLM result on the same images.
  If approved runtime/resources exist, run them; otherwise inspect mentor-supplied saved outputs
  with their exact inputs, prompts, model/processor revisions and generation/postprocessing settings.
  Identify boxes versus vectors versus generated text, including one miss or unsupported claim.
- Spend 20 minutes recording which tool fits three concrete questions, where evidence was lost,
  the fresh-load smoke result, one failure and the next falsifying experiment. Explain it without
  the agent. A supplied output is evidence about that saved run, not a run performed by the trainee.

Keep this exercise separate from later product releases: it introduces model families without
revealing future video questions or prescribing a VLM solution. Use the agent to build a diagram,
challenge a 'similarity = probability' claim and design a counterexample, then verify independently.
A missing approved model bundle is a preparation block, not permission to fabricate successful runs.

## Selected primary references

Read the indicated excerpts within the two-hour cap, not entire repositories or papers:

- [CLIP official README](https://github.com/openai/CLIP): inference/features and zero-shot example.
- [Grounding DINO interface](https://huggingface.co/docs/transformers/model_doc/grounding-dino):
  overview and one image/text example with postprocessing; source implementation linked above.
- [Qwen2.5-VL interface](https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl):
  one multimodal input/generation example; trace the processor and actual image/frame input.
- [Transformers offline installation](https://huggingface.co/docs/transformers/installation):
  only the offline/local-files section. Mirror approved excerpts internally before the cohort.

<!-- trainee-navigation -->
[← Previous — Cloud segmentation research project](../../labs/research/04-clouds.md) · [Next → — Video representations and consumer questions](06-video.md)
<!-- /trainee-navigation -->
