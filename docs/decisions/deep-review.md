# Deep learning review

These judgments combine an author pass with independent agents who inspected reduced screenshots before reading the corresponding articles. The judgments are estimates of teaching quality. Nobody measured human comprehension. The [review guide](illustrated-reading.md) defines the dimensions and minimum scores.

| Reading | Intuition | Visual | Flow | Math | Skim | Example | Code | Judgment | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Training](../reading/dl-training.html) | 18 | 17 | 12 | 14 | 8 | 10 | 5 | 5 | 89 |
| [CNNs](../reading/dl-cnns.html) | 19 | 18 | 13 | 14 | 9 | 10 | 5 | 4 | 92 |
| [Feature maps](../reading/dl-feature-maps.html) | 18 | 18 | 13 | 13 | 9 | 9 | 5 | 4 | 89 |
| [Sequences](../reading/dl-sequences.html) | 17 | 17 | 13 | 13 | 8 | 9 | 5 | 4 | 86 |
| [Attention](../reading/dl-attention.html) | 19 | 18 | 13 | 14 | 9 | 10 | 5 | 5 | 93 |
| [ViT](../reading/dl-vit.html) | 18 | 18 | 13 | 14 | 9 | 9 | 5 | 4 | 90 |
| [Classification head](../reading/dl-classification-head.html) | 17 | 16 | 13 | 14 | 8 | 9 | 5 | 4 | 86 |
| [Detection head](../reading/dl-detection-head.html) | 18 | 18 | 13 | 13 | 9 | 9 | 5 | 5 | 90 |
| [Segmentation head](../reading/dl-segmentation-head.html) | 18 | 18 | 13 | 14 | 9 | 9 | 5 | 5 | 91 |
| [Intuition](../reading/dl-intuition.html) | 18 | 17 | 13 | 13 | 9 | 9 | 4 | 5 | 88 |
| [Detection](../reading/dl-detection.html) | 18 | 18 | 13 | 14 | 9 | 10 | 5 | 5 | 92 |
| [Self-supervision](../reading/dl-self-supervision.html) | 18 | 16 | 12 | 14 | 8 | 9 | 5 | 5 | 87 |
| [Generative models](../reading/dl-generative.html) | 18 | 17 | 13 | 13 | 8 | 9 | 5 | 4 | 87 |
| [Depth](../reading/dl-3d.html) | 18 | 17 | 13 | 14 | 9 | 9 | 5 | 5 | 90 |
| [Vision and language](../reading/dl-vision-language.html) | 18 | 16 | 13 | 13 | 8 | 9 | 5 | 5 | 87 |
| [Retrieval](../reading/dl-retrieval.html) | 18 | 18 | 13 | 13 | 9 | 10 | 5 | 5 | 91 |
| [Deployment](../reading/dl-deployment.html) | 18 | 18 | 13 | 14 | 9 | 10 | 5 | 5 | 92 |

## What a reader could reconstruct and where to probe

Each entry records a skim finding, correction or limitation, and a transfer test. They also explain the reasons for withholding points.

* **Training** goes from a gradient of four to oscillation and divergence. The reviewer lost track of the objective when the input changed. We now label the return to unit input and the half-square. The examples still require switching conventions. Tenfold curvature reduces the safe rate by ten.
* **CNNs** shows three overlapping windows covering seven pixels. Marking the second stride explains the inherited jump of four. Changing the final stride changes spacing without changing the current span. The architecture survey has fewer worked details.
* **Feature maps** shows mirrored activations producing the same mean of 3.5. Clarified the two stride conventions. Max pooling also loses the address. Recovering it needs indices or a grid. Channel semantics still depend on the trained model.
* **Sequences** recovers direction from states 1.25 and 0.5 despite equal means. Gate roles were missing from the skim, so a new sketch follows 0.4 + 0.3 into memory. A stationary open door can fool a threshold on state. The gate example uses supplied fractions.
* **Attention** recovers source, prefix, query swap, weighted values and head recombination. The phone view previously lost the end of the equation. The revised formula fits 356 CSS pixels. Changing a future input should preserve earlier causal outputs. The original paper diagram still benefits from zoom. The miniature weights illustrate arithmetic only.
* **ViT** shows the grid, position and projection, then 4× tokens and 16× pairs. Corrected a caption that referred to a bar plot. Adding the class token at width 16 produces 197² scores. A finer grid cannot replace missing sensor detail.
* **Classification** shows the tie at t = 1 and the two ways to pool. Separated varying one coordinate from rescaling both. The linear head accepted both batches and returned two rows of three scores. With zero biases a positive rescaling preserves the winner. No learned boundary was fitted.
* **Detection head** shows 64/90 and a set decoder. Added the missing dense decode from (40,32) to two corners and qualified the diagnosis. Duplicates can lower recall even when slots remain. Rotated decoding remains implementation-specific.
* **Segmentation** makes the two unmatched columns visible. At width 19 the IoU is 0.9. Added a concrete query producing opposite pixel decisions. Reversing its sign reverses membership at the stated threshold. The original U-Net labels need full size.
* **Intuition** shows only 8 and 10 clearing the overlap cutoff. Restored the 100/140 constraint to the headings. Probe a sparse scene before blaming query count. The exercise assumes a simple matcher without forced positives.
* **Detection** separates proposal loss from suppression at offsets three and four. Clarified width versus area. The new two-truck cost table shows why assigning greedily can cost 10 instead of 4. Real cost weights need inspection.
* **Self-supervision** shows lost aircraft, a zero-loss interval and teacher updates. Different crops and vehicles still require a conceptual jump. An empty runway outranking the plane suggests background dependence. The paper figure uses small abbreviations.
* **Generative models** contrasts P and R with a half-intensity optimum. Added family sketches after reviewers could reconstruct the failure but not the training signals. A 90% white probability shifts the optimum to 0.9. Family coverage stays at sketch depth.
* **Depth** shows near and far bounds of 30 and 60 m. Marked the switch between camera rigs. At one pixel the far limit becomes unbounded. The exercise assumes correct rectification.
* **Vision and language** shows the falling red share under a new prompt. A distant car separates location errors from failures to see a vehicle. Corrected the task heading. No actual checkpoint confidence is inferred from the invented scores.
* **Retrieval** distinguishes exact matching from useful results. Five positions expose the first-hit and coverage trade-off. Added a quantization reversal. Rescoring cannot recover an item absent from the candidate list. The retrieval examples use a tiny gallery.
* **Deployment** shows 35 + 24 = 59 ms. Corrected the figure description and frozen-encoder terminology. Six images fit the target and seven miss. Cache reuse requires deterministic evaluation. The calculation excludes queuing across batches.

## Acceptance evidence

Tests 1, 6 and 8 included executing all 20 marked Python snippets in separate namespaces, checking the central computations and comparing attention rows and outputs against NumPy. Tests 2–5, 7 and 9 used the reduced-view review, a prerequisite and prose pass, and the counterexamples above. Tests 10–11 used file URLs in offline Chromium, both widths, rendered image checks and numerical controls. Test 12 is in the [integrated review](textbook-review.md). The experiments explain controlled cases and make no claims about production speed or accuracy.
