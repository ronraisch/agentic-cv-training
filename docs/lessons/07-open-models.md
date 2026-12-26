# Embeddings, VLMs and open-vocabulary detection

<!-- trainee-navigation -->
[← Previous — Cloud segmentation research project](../../labs/research/04-clouds.md) · [Next → — Video representations and consumer questions](06-video.md)
<!-- /trainee-navigation -->

[Deep Learning syllabus](../syllabi/deep.md) · [Ordinary-camera video](../../labs/research/05-video.md)

Which frames resemble a traffic scene? Where are the vehicles? Did one vehicle enter the intersection before another? The same image collection can support three very different questions. Choose the evidence the answer requires before choosing the model.

Try this before you read on. At 0 seconds you see an empty intersection. At 1 second a car is inside it. At 2 seconds it is empty again. A processor keeps only the first and last frames. What can you conclude from those two frames?

<details>
<summary>Check your claim</summary>

You can report two empty views. You cannot rule out a crossing between them. Keep the timestamps of the frames actually passed to the model. If you can also explain the ranking reversal and recover the original box below, go straight to the probe.

</details>

Complete the probe before the Part 4 video baseline. Count about two hours of study and self-check within the
[DL study estimate](../syllabi/deep.md#viewing-and-study), and one hour of probing within the
[ordinary-camera video work allocation](../training/EXERCISE_INDEX.md#assignments-in-order).
This replaces repeated representation introductions; it is not another model-training project.

## Three tools, three output contracts

| Model example | Input | What can you inspect? |
|---|---|---|
| [CLIP](https://github.com/openai/CLIP) embedder | Image or aligned text | A vector. Which gallery items rank closest? |
| [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) detector | Image and phrase | Boxes with scores and phrase matches. Which region supports the phrase? |
| [Qwen2.5-VL](https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl) assistant | Image or video and question | Generated tokens. Which visible evidence supports the answer? |

These are illustrative established references, not a claim that they are the newest/best choice or
already installed internally. A vision-language model (VLM) is a broad term; here it means a generative visual assistant.
Some models span several roles, but their particular input/output and evaluation still matter.

## Build an embedding intuition

An embedding is a vector learned for an objective, not a list of named facts. Two images can be
close because of background or appearance even when their tiny objects differ. Image-image
similarity can support retrieval, nearest-neighbor labels or a small learned classifier. A frozen
encoder turns supervised learning into learning a decision rule over its representation; it saves
training work but cannot promise to preserve every detail the consumer needs.

Contrastive image/text learning pulls matched pairs toward one another relative to mismatched
pairs. Alignment enables comparing an image vector with text vectors. An image-only self-supervised
encoder need not have any compatible text encoder. Equal dimensions do not imply a common space,
and vectors from different revisions are not automatically comparable.

### A crop can reverse a ranking without changing either candidate

Imagine a full-frame embedding pointing along the first axis, (1, 0). After cropping, the embedding points along the second, (0, 1). These are invented coordinates to isolate the arithmetic. No real encoder assigns universal meanings to those axes.

![A unit quarter-circle with a horizontal full-frame query and a vertical crop query. Candidate A is nearer the first and B nearer the second.](../reading/assets/program-cosine.svg)

A is (0.8, 0.6) and B is (0.6, 0.8). Each candidate has length one because 0.8² + 0.6² = 1. The cosine between unit vectors is their dot product. Multiplying by (1, 0) and summing picks the horizontal coordinate. Switching to (0, 1) picks the vertical one.

| Query | A | B | First |
|---|---|---|---|
| Full frame (1, 0) | 0.8 | 0.6 | A |
| Crop (0, 1) | 0.6 | 0.8 | B |

For vectors of arbitrary length, divide each by its length first. Doubling A doubles a raw dot product without changing direction. A zero vector has no direction at all.

```python
from math import dist

def cosine(a, b):
    pairs = list(zip(a, b, strict=True))
    origin = [0] * len(a)
    scale = dist(a, origin) * dist(b, origin)
    if scale == 0:
        raise ValueError("zero-length embedding")
    return sum(x * y for x, y in pairs) / scale

gallery = {"A": (0.8, 0.6), "B": (0.6, 0.8)}
for query in [(1, 0), (0, 1)]:
    print(max(gallery, key=lambda k: cosine(query, gallery[k])))
assert cosine((1, 0), (1.6, 1.2)) == cosine((1, 0), gallery["A"])
```

The program prints A and then B. Try comparing (1, 0) with itself, A and (0, 1). The results are 1, 0.8 and 0. Orthogonality means zero dot product in this representation. It gives no proof of semantic contradiction. Likewise 0.8 does not imply an 80% chance that a vehicle exists. Check whether a neighbor shares the vehicle or merely the road.

### Adding a description can change every relative score

Zero-shot classification compares image/text embeddings for candidate descriptions without fitting
a new task-specific head. Few-shot learning uses a small labeled set, for example prototypes or a
linear head. Fine-tuning updates some encoder weights. Compare their label, compute and maintenance
costs rather than assuming zero-shot always wins. A softmax over two descriptions will distribute
all mass among them, even if neither describes the image; adding a third description changes those
relative probabilities. Independent yes/no questions need not form one mutually exclusive class set.

For a numerical check, take two equal raw scores. Exponentiating them produces equal positive weights, so each receives half of the total after normalization. Add a third equally scored description and each receives one third. The image never changed. If several attributes can be true simultaneously, forcing them to divide one unit of mass can give a misleading answer.

### Shrink a vehicle to one pixel, or reverse the order of two frames

A 2,048-pixel-wide tile resized to 256 shrinks by a factor of eight. A vehicle spanning 8 × 5 pixels then spans only 1 × 0.625 output pixels geometrically. Its signal can mix with the road. A 256-pixel crop at native resolution preserves the sampling but can cut off the intersection. Compare both inputs with identical prompts and inspect the actual processor output.

Keep the first two frames of the intersection instead. Suppose empty maps to (1, 0) and occupied to (0, 1). The mean is (0.5, 0.5). Reverse the frames and recompute it. Did the car appear or disappear? Can you tell from the mean alone?

<details>
<summary>What did averaging cost?</summary>

Empty then occupied shows an arrival. Reversing the order shows a departure. Both give (0.5, 0.5), so even a perfect classifier of that mean cannot tell the two apart. Even the ordered pair leaves the direction of travel along the road unknown.

</details>

Draw what survives each resize, crop, patch and pooling step.

## Open vocabulary is not unlimited visual competence

A closed-set detector has a predefined output label set. An open-vocabulary detector accepts text
concepts beyond a fixed downstream label list, using learned vision/language relationships. Text
conditioning does not guarantee that an unseen class, small object, language or domain will work.
Zero-shot on a target benchmark also does not prove absence of related concepts in pretraining.

A global CLIP similarity cannot directly localize all instances. A detector needs spatial evidence
and region outputs; generic segmentation alone does not identify their category. Text grounding
associates a phrase with a region. Inspect the selected model's supported phrase syntax, score and
coordinate definitions rather than treating all detector interfaces as interchangeable.

Compare prompts such as 'car', 'vehicle' and 'red car' on the same image. Record missed objects,
duplicate boxes and attribute errors. Inspect resizing, original-image coordinate mapping, thresholds
and postprocessing. Query-specific scores are not automatically comparable or calibrated. Tune a
threshold on validation data; do not select the best wording on the final test. A score change after
a prompt change can reflect the query, not an improved underlying detector.

### Move a crop detection back to the right frame

Suppose a crop begins at original pixel (400, 120). You enlarge it uniformly by two, with no padding, and a detector returns the top-left box edge at (20, 10) in resized coordinates. Divide by two to return to crop coordinates, then add the origin to get (410, 125). Adding the origin first would yield (210, 65), outside the crop. If the processor adds padding, undo that offset before dividing. Verify the model’s actual coordinate convention before applying this example.

Now add 8 pixels of left padding and 4 above the resized crop, keeping the same object. Predict the new detector coordinates before checking.

<details>
<summary>Trace the point both ways</summary>

Expect (28, 14). Subtract (8, 4), divide by two, then add (400, 120). You should still land on (410, 125). Skipping the subtraction puts the point at (414, 127). Draw it on the original frame. A four-pixel horizontal error can move the point off a tiny vehicle.

</details>

## A vision-language model can answer a question about a frame it never saw

A typical generative VLM encodes visual inputs into features/tokens, connects them to a language
model, and generates an answer conditioned on text and visual evidence. Image resolution, number
of frames and prompt length affect cost. A structured JSON response makes parsing easier, but does
not make the answer true. A fluent answer can rely on language priors rather than visible evidence.
Generated confidence and token likelihood are not automatically calibrated answer probabilities.

Ask a grounded question, inspect the actual visual input, and compare to independent labels. Include
absent objects, ambiguity and insufficient evidence. Distinguish a load/parse failure from 'no'.
An image VLM shown sampled frames cannot establish an event it never saw. Even a video-capable
model needs valid sampling, timestamps and a temporal test. No grounding/VQA benchmark alone proves
reliability on small remote-sensing objects or ordinary-camera video in the team's deployment.

Return to the two-frame mean. It stays (0.5, 0.5) because addition ignores order. Run the appearance question on both orders. With both frames visible, “appeared” should become “disappeared”. If only one frame reached the model, fix sampling first. If both arrived in order and the answer stayed the same, test whether the model uses their order. A correct answer on the original alone could be a guess.

## Use an open model deliberately

1. Start from the task and required contract: vector retrieval, spatial detection or generated
   answers. Use the approved bundle’s model card (its description of intended use and limits) and local inference example to identify the expected input and output.
2. Record exact repository/checkpoint revision, code/package versions, model and weight terms,
   supported inputs/languages, parameter dtype, device/memory requirements and known limitations.
   Public weights are not automatically an unrestricted open-source release. Parameter count alone
   does not determine activation memory or latency; large images/many frames can be expensive.
3. Prepare an approved local bundle: weights, config, image/video processor, tokenizer/chat template
   where needed, and dependencies. Use that checkpoint's preprocessing and output postprocessor.
   A copied weights file alone may be insufficient. Review custom code before approving execution;
   do not fix load errors by blindly enabling trust_remote_code or installing arbitrary packages.
4. Load from an explicit internal path with the version-supported offline controls. For Transformers,
   set `HF_HUB_OFFLINE=1` before startup and use `local_files_only=True` on supported loaders.
   Verify the pinned API. In PyTorch, `model.eval()` selects evaluation behavior for layers like dropout.
   Run predictions inside `with torch.inference_mode():` to skip tracking gradients.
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
If a bundle is missing, report the expected mount path and the failing command. Ask the owner to restore the approved files using the [offline setup guide](../setup/OFFLINE_SETUP.md#model-artifacts), then rerun that command. Leave the run marked blocked until you have the files.

For example, a **hypothetical** note might read “Frame 12 contains two labeled cars. The saved detector output has one box after filtering. I need the scores before filtering to tell whether lowering the threshold could recover the second car.” If both cars already have high scores before filtering, inspect whether overlap suppression discarded one. Use your own observations in the probe.

## Selected primary references

These are optional sources for the interfaces described above. Use approved local copies if available. You can work through the examples above offline.

- [CLIP official README](https://github.com/openai/CLIP): inference/features and zero-shot example.
- [Grounding DINO interface](https://huggingface.co/docs/transformers/model_doc/grounding-dino):
  overview and one image/text example with postprocessing; source implementation linked above.
- [Qwen2.5-VL interface](https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl):
  one multimodal input/generation example; trace the processor and actual image/frame input.
- [Transformers offline installation](https://huggingface.co/docs/transformers/installation):
  offline and local-file options.

<!-- trainee-navigation -->
[← Previous — Cloud segmentation research project](../../labs/research/04-clouds.md) · [Next → — Video representations and consumer questions](06-video.md)
<!-- /trainee-navigation -->
