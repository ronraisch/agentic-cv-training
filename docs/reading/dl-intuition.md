# Deep learning intuition: find the bottleneck

<!-- trainee-navigation -->
[← Previous — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) · [Next → — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md)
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

- [A truck can fit inside an anchor and still miss the overlap threshold](#what-makes-a-task-learnable)

- [Count positive anchors before blaming the classifier](#anchors-and-matching)

- [With one box per query, sixty queries cap detections at sixty](#query-budget)

- [Wider features add channels. Smaller strides add locations](#architecture-knobs)

- [Resize the same scene to test whether sampling caused a miss](#make-a-diagnostic-experiment)

- [Trace a missed truck from labels to final boxes](#sources)

</details>

<a name="what-makes-a-task-learnable"></a>

## A truck can fit inside an anchor and still miss the overlap threshold

The green truck in the opening fits inside the anchor and still fails the overlap rule. Before ordering a larger network, follow that truck like a parcel. At which step do we lose its trace?

| Centred boxes | Area | Overlap |
| --- | --- | --- |
| Truck 8 × 24 | 192 | inside |
| Anchor 32 × 32 | 1,024 | IoU 0.188 |

A 6 × 10 object shrinks to 3 × 5 after a factor-of-two resize. Draw the label on the actual tensor after augmentation. Did the crop clip it? Did the label move with the pixels? Next look at the feature grid and at the examples the loss rewards. Finally inspect what survives the output filters. The questions in the table follow those checkpoints.

An apparently successful model can also solve the wrong task. Try a harbour crop with the ship covered, then a ship without the harbour. If water alone predicts the answer, decide whether that clue will survive a different coastline.

| Question | How learning or prediction can fail | What to look at |
| --- | --- | --- |
| Is the answer visible? | Resize, blur, crop or occlusion removes the distinguishing detail. | Draw labels on the actual model input, including augmented examples. |
| Does the model keep it? | Pooling, coarse grids or a narrow feature bottleneck discard evidence the head needs. | Compare a frozen head on a fine and coarse feature map using the same images. |
| Does the loss ask for it? | Missing labels, weak assignments or overwhelming background give the wrong or infrequent training signal. | Count positives and ignored targets per object and look at their assigned boxes. |
| Can the model learn the mapping? | Optimization is unstable, or the model lacks sufficient capacity or context. | Try to fit a small, clean batch. Log per-loss terms and gradient or parameter updates. |
| Can the system return the answer? | Query capacity, candidate limits, thresholding or suppression remove otherwise usable predictions. | Compare raw outputs, decoded candidates and the final output on the same images. |

<a name="anchors-and-matching"></a>

## Count positive anchors before blaming the classifier

The first anchor is 32 × 32. The 8 × 24 truck fills 192 of 1,024 pixels, so even perfect centring yields 0.1875. Give it an anchor with exactly the right dimensions. Problem solved? Move the anchor four pixels sideways.

![Shift an eight-pixel-wide anchor by four. The common strip covers half of each rectangle but just one third of their union.](assets/worked/dl-intuition-0.svg)

Shift an eight-pixel-wide anchor by four. The common strip covers half of each rectangle but just one third of their union.

The shared strip now has width four and area 96. The union is 192 + 192 − 96 = 288. IoU falls to one third. Shape and centre spacing both matter.

Save each label’s best overlap, feature level and number of assigned positive examples. Some matchers force one positive even at low overlap. Others choose a changing number of candidates. Read the actual assignment result before concluding that the truck received no gradient.

<a name="query-budget"></a>

## With one box per query, sixty queries cap detections at sixty

Switch to a set detector with sixty slots. One tile contains ten vehicles, a second contains ninety. Even perfect localization can recover at most ten plus sixty. The thirty cars left over in the dense tile cannot borrow the fifty unused slots next door.

![Sixty slots per image. Ten plus ninety vehicles yield at most seventy matches.](assets/atlas/26-2.svg)

```python
counts, slots = [10, 90], 60
found = [min(n, slots) for n in counts]
print(sum(found)/sum(counts))
print(round(sum(m/n for m,n in zip(found, counts))/len(counts), 3))
```

```text
0.7
0.833
```

The pooled ceiling is 70%. Averaging the two tile recalls gives about 83%. Those are different claims. For counts nᵢ and one object per query, sum min(nᵢ, Q) and divide by the total count for a pooled upper bound. Check later top-K and export limits too. Smaller tiles reduce crowding but create boundary cases.

<a name="architecture-knobs"></a>

## Wider features add channels. Smaller strides add locations

Widen a vector and you get more coordinates per position. Reduce the stride and you get more positions. Add a layer and you get another transformation. These changes have different costs. For a 512-pixel square, moving from stride 32 to 16 changes a 16 × 16 grid into 32 × 32. Four times the sites occupy roughly four times the activation storage at fixed precision and width.

| 256 px input | Stride | Features |
| --- | --- | --- |
| Baseline | 16 | 16 × 16 × 64 |
| Wider | 16 | 16 × 16 × 128 |
| Finer | 8 | 32 × 32 × 64 |

A wider projection after global averaging cannot separate two inputs that the average already made identical. Use the table to choose a change that can still affect the specific failure you observed.

| Change | What the model gets | What you pay or still need to check |
| --- | --- | --- |
| Wider hidden or latent dimension | More feature coordinates at each position, or more coordinates in a pooled embedding. This can relieve a feature bottleneck. | Memory and computation increase. Doubling both dimensions of a dense layer multiplies its weight count by four. A wider projection after a frozen representation can reorganize its information; it cannot distinguish two inputs the frozen encoder represented identically. |
| More layers | More stages of composition and refinement. In a CNN, additional local layers can broaden the receptive field. In a global-attention Transformer, tokens can already exchange information in the first attention layer, and deeper layers can build on those exchanges. | More sequential work and a different optimization problem. Compare training fit, validation gains and inference cost. Extra depth cannot restore spatial detail already discarded. |
| Smaller effective output stride | More spatial sites for small objects or boundaries. At 512 × 512, stride 32 gives 16 × 16 sites and stride 16 gives 32 × 32. | Four times as many sites in this example. A dense head processes more locations. For global attention over the entire grid, the pairwise score matrix has about sixteen times as many entries. |
| Larger input or smaller ViT patches | A larger input can preserve more samples of the object if the source has the detail. Smaller patches give more spatial tokens on the same input. | More feature sites and potentially more memory. Resizing beyond the native image resolution cannot recover details absent from the source. Compare original-scale crops and measure effective object sizes. |
| More queries or more anchor candidates | Queries raise the possible output count. Anchors add candidate starting locations or shapes for assignment and regression. | They solve different problems. Measure the query ceiling for the first, and the number and quality of positive assignments for the second. Account for decoding and post-processing costs. |

<a name="make-a-diagnostic-experiment"></a>

## Resize the same scene to test whether sampling caused a miss

Write down the observation that would embarrass your favourite theory. If coarse sampling explains the misses, larger inputs should help small objects at matched false alarms per image. If the gains instead follow object count, check slot limits or suppression. Hold weights, split and matching geometry constant. Keep a failed case from each size range.

| Hypothesis | Check first |
| --- | --- |
| Poor sampling | pixels per truck |
| Capacity limit | objects per tile |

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

## Trace a missed truck from labels to final boxes

Return to the original 8 × 24 truck. If training logs show plenty of useful positive assignments, retire the anchor explanation and inspect the decoder. A useful experiment buys you the right to stop pursuing at least one idea.

| Example stage | Trucks left |
| --- | --- |
| Ground truth | 12 |
| Candidates | 11 |
| After suppression | 7 |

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
[← Previous — Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) · [Next → — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md)
<!-- /trainee-navigation -->
