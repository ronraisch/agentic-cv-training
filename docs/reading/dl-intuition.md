# Deep learning intuition: find the bottleneck

<!-- trainee-navigation -->
[← Previous — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) · [Next → — Detection, segmentation, OCR and the retained paper families](dl-detection.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Can this truck qualify as a training example?

![A small centred 8 by 24 target lies inside a 32 by 32 reference box. The training rule requires at least 50% overlap by intersection over union.](assets/openings/dl-intuition.svg)

The matching rule divides shared area by total covered area. Can this candidate reach the cutoff even when perfectly centred?

<details>
<summary>Check your prediction</summary>

The green box fills 192 of 1,024 pixels. Even with perfect centring, it only scores 18.75%. Before adding layers, find out whether the assignment rule ever selects a positive example for this truck.

</details>

![Green marks the same 4 × 4 target in each panel. Orange marks extra area inside the anchor. Shrinking the anchor improves overlap here.](assets/anchors.svg)

Green marks the same 4 × 4 target in each panel. Orange marks extra area inside the anchor. Shrinking the anchor improves overlap here.

<details>
<summary>Jump to a concept</summary>

- [Follow the signal from input to prediction](#what-makes-a-task-learnable)

- [Anchors: check who gets taught to predict the box](#anchors-and-matching)

- [Queries: count how many answers the model can emit](#query-budget)

- [What changes when you turn a knob?](#architecture-knobs)

- [Make an experiment that can change your mind](#make-a-diagnostic-experiment)

- [Further reading](#sources)

</details>

<a name="what-makes-a-task-learnable"></a>

## Follow the signal from input to prediction

Your detector finds buses and misses cars. A larger network costs a week of training. Spend ten minutes first following a single labelled car through the pipeline.

A 6 × 10 car becomes 3 × 5 when you halve the image dimensions. Draw the resized label on the actual tensor converted back to an image. Check whether the crop clipped the car, whether channels agree and whether the coordinates moved with it.

A classifier can predict harbour labels from dark blue water even if it never recognizes a ship. Compare an object crop, its surroundings with the object removed and an image from another coastline. If the background persists as a predictor, decide whether context legitimately belongs to the task. Then check whether the same correlation is available at deployment.

| Question | How learning or prediction can fail | What to look at |
| --- | --- | --- |
| Is the answer visible? | Resize, blur, crop or occlusion removes the distinguishing detail. | Draw labels on the actual model input, including augmented examples. |
| Does the model keep it? | Pooling, coarse grids or a narrow feature bottleneck discard evidence the head needs. | Compare a frozen head on a fine and coarse feature map using the same images. |
| Does the loss ask for it? | Missing labels, weak assignments or overwhelming background give the wrong or infrequent training signal. | Count positives and ignored targets per object and look at their assigned boxes. |
| Can the model learn the mapping? | Optimization is unstable, or the model lacks sufficient capacity or context. | Try to fit a small, clean batch. Log per-loss terms and gradient or parameter updates. |
| Can the system return the answer? | Query capacity, candidate limits, thresholding or suppression remove otherwise usable predictions. | Compare raw outputs, decoded candidates and the final output on the same images. |

<a name="anchors-and-matching"></a>

## Anchors: check who gets taught to predict the box

An anchor is a reference box the model can adjust. A centred 4 × 4 object inside a 16 × 16 anchor has IoU 16/256 = 0.0625. A strict 0.5 rule would reject it unless another rule forces a match. Count positives per object.

For an 8 × 24 truck centred inside a 32 × 32 anchor, overlap is 192/1,024 = 0.1875. An 8 × 24 anchor could match exactly, but a horizontal offset of four pixels halves the intersection and reduces IoU to 96/288 = ⅓. Shape and centre spacing both matter.

For every label record its best overlap, the level that produced it and how many positives the actual matcher assigned. Some matchers force a best candidate or choose a dynamic number of positives. Read the training code before inferring supervision from a nominal threshold.

<a name="query-budget"></a>

## Queries: count how many answers the model can emit

A query-based detector has a finite number of output slots. Sort tiles by labelled count and mark those exceeding the slot count. Extra layers can refine existing answers while leaving the maximum count unchanged.

For tiles with counts nᵢ and Q slots, an upper bound on pooled recall is Σ min(nᵢ, Q) divided by Σ nᵢ, assuming one object per slot and one pass. With counts 10 and 90 and Q = 60 the ceiling is 70%. Averaging the two tile recalls instead gives about 83%. Report which quantity the evaluation uses.

Compare the slot count with later top-K and export limits. Raising Q above a downstream cap cannot raise that final ceiling. Smaller tiles can reduce crowding but may cut objects at borders.

<a name="architecture-knobs"></a>

## What changes when you turn a knob?

Increasing width gives each position more features. Increasing depth adds transformations. Reducing stride keeps more locations. Halving stride along both axes roughly quadruples grid storage at fixed channel count. Choose the change that affects the suspected failure.

Keep three axes separate. Channel width controls the number of values describing a position. Grid resolution controls how many positions survive. Embedding dimension after pooling controls the width of the final summary. Doubling the last dimension cannot recover which cell was bright if all spatial information was already averaged away. Estimate activation storage as batch × channels × height × width × bytes per value before choosing an experiment.

| Change | What the model gets | What you pay or still need to check |
| --- | --- | --- |
| Wider hidden or latent dimension | More feature coordinates at each position, or more coordinates in a pooled embedding. This can relieve a feature bottleneck. | Memory and computation increase. Doubling both dimensions of a dense layer multiplies its weight count by four. A wider projection after a frozen representation can reorganize its information; it cannot distinguish two inputs the frozen encoder represented identically. |
| More layers | More stages of composition and refinement. In a CNN, additional local layers can broaden the receptive field. In a global-attention Transformer, tokens can already exchange information in the first attention layer, and deeper layers can build on those exchanges. | More sequential work and a different optimization problem. Compare training fit, validation gains and inference cost. Extra depth cannot restore spatial detail already discarded. |
| Smaller effective output stride | More spatial sites for small objects or boundaries. At 512 × 512, stride 32 gives 16 × 16 sites and stride 16 gives 32 × 32. | Four times as many sites in this example. A dense head processes more locations. For global attention over the entire grid, the pairwise score matrix has about sixteen times as many entries. |
| Larger input or smaller ViT patches | A larger input can preserve more samples of the object if the source has the detail. Smaller patches give more spatial tokens on the same input. | More feature sites and potentially more memory. Resizing beyond the native image resolution cannot recover details absent from the source. Compare original-scale crops and measure effective object sizes. |
| More queries or more anchor candidates | Queries raise the possible output count. Anchors add candidate starting locations or shapes for assignment and regression. | They solve different problems. Measure the query ceiling for the first, and the number and quality of positive assignments for the second. Account for decoding and post-processing costs. |

<a name="make-a-diagnostic-experiment"></a>

## Make an experiment that can change your mind

Hold the detector fixed and change only tile scale. Compare small-object recall at a matched false-alarm budget. If misses concentrate in crowded scenes even at the larger scale, investigate the output cap and suppression next.

Write down a predicted signature. If downsampling is responsible, the gain from larger inputs should concentrate among small objects and survive a comparison at equal false positives per image. If every gain instead comes from crowded scenes, test query limits and suppression. Keep the split, weights and evaluation geometry fixed. Save examples that contradict the original explanation.

- **Start with a known batch.** Pick a few clear, fully labeled examples, turn off strong augmentation and inspect the transformed labels. Try to overfit those examples and view the decoded outputs. Failure is a reason to check loss targets, gradients and model constraints. Success only shows the system can fit those inputs.

- **Follow the missed cases.** Choose small, crowded and clean examples. Compare the input, assignments, raw scores and final predictions. Record how many objects never became candidates, how many had a usable low-score box, and how many were lost after filtering.

- **Change a knob with a prediction.** If coarseness is the bottleneck, a finer map should improve small-object recall more than it improves large-object recall. If query capacity is the bottleneck, extra queries should help the densest tiles first. If validation is the only problem and training already fits well, test domain shift, shortcuts and labeling before increasing capacity.

- **Decide using paired evidence.** Keep the split and metric code fixed. Compare results on the same examples, repeat noisy runs when practical, and report latency and memory alongside the improvement. Treat a change that also altered preprocessing or training budget as a combined intervention.

### Self-check

A detector with 50 queries misses trucks in scenes with 12 objects, and only eight slots output confident detections. Should you interpret that as a 50-query capacity failure?

<details>
<summary>Show answer and explanation</summary>

The count alone is below the hard limit. Inspect the missing objects at input resolution, their matches during training and low-confidence raw outputs. More queries can change optimization, but this example does not establish that the output count is the binding constraint.

</details>

<a name="sources"></a>

## Further reading

For every proposed explanation, write one observation that would change your mind. For a claim about anchors, finding plentiful positive assignments for the missed objects is a useful reason to look elsewhere.

- [Andrej Karpathy: A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) for inspecting inputs and establishing a tiny baseline.

- [Jay Alammar: A Visual and Interactive Guide to the Basics of Neural Networks](https://jalammar.github.io/visual-interactive-guide-basics-neural-networks/) for tracing predictions and updates in small examples.

- [Google Research: Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook) for experiment design and incremental comparisons.

- [Dive into Deep Learning: Anchor Boxes](https://d2l.ai/chapter_computer-vision/anchor.html) for assignment and offset targets.

- [DETR](https://arxiv.org/abs/2005.12872) for set prediction, [EfficientNet](https://arxiv.org/abs/1905.11946) for studying depth, width and resolution together, and [Roboflow's illustrated small-object tiling guide](https://roboflow.com/blog/detect-small-objects) for the mechanics of slicing and merging.

**Try it yourself**

A tile contains 40 objects and the model has 100 queries. Does increasing to 200 remove a hard count limit on this tile?

<details>
<summary>Check my reasoning</summary>

The original 100 slots already exceed 40. More queries could affect learning, but a shortage of output slots cannot explain these misses by itself.

</details>

<!-- trainee-navigation -->
[← Previous — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) · [Next → — Detection, segmentation, OCR and the retained paper families](dl-detection.md)
<!-- /trainee-navigation -->
