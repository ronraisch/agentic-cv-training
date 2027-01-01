# Which readings earn time in the first pass?

Astra’s editorial review for Nir and Ron · 29 December 2026 · Updated 1 January 2027 after Nir’s fourth export

Open the [course review](reading-review.html#course) from your checkout. Expand a stage for the proposed order, then open any title to see the choice, timing, reason, sections, exercise link and a question to try. The sidebar keeps the existing syllabus order. The numbers are stable reading IDs.

**Keep all four stages. Move a few prerequisites earlier and make the last stage more selective.** The strongest sequence already runs from correcting an image to measuring the effect on the same plates. Extend that habit to every stage. Ask what the next person or system will do with the result, keep one failure and show what changes on a fresh input.

## Make three decisions together first

1. **Which results must everyone be able to defend?** Keep a saved annotation, a defensible warp or refusal, a paired comparison, a trained model failure and a clean replay common to both teams. Allow different examples and optional depth. Start with readings 23, 40 and 99 to test the boundary.
2. **How much can fit before the first model experiment?** Try the architecture experiment and one traced example per detector family. Leave the long implementations open for reference. Measure the stripe and oriented detection work, and schedule the cloud baseline explicitly.
3. **What needs correction before assignment?** Resolve the numerical cases below. A source can earn a place while a specific claim still needs a correction. Keep the full articles and pictures available when recommending a narrower first pass.

## Who can start?

[Start here](../training/START_HERE.md) promises that university programming is enough. Expect someone who can trace a loop and explain a function. Don't rely on experience with GitLab, deployment, tensor indexing, probability, camera geometry or a research split. Try these prompts at the relevant stage within the existing [mentor conversations](../mentor/READING_AND_SESSIONS.md).

| Before | Ask on a new example | If the trainee gets stuck |
|---|---|---|
| Editing an image | In a 3 by 7 RGB image, which element has x = 5 and y = 1? What happens after a crop? | Draw the axes and trace array row 1, column 5 in readings 2, 13 and 14. |
| Comparing methods | Of 100 true objects, 80 have proposals and 60 are read correctly. What does 60/80 leave out? | Use a missing row and the [plate example](../lessons/03-metrics-ml.md). Contrast conditional success with 60/100 across all objects. |
| Estimation | Do 9/13 and 90/130 heads give the same estimate and the same evidence? | Use reading 32. Under a Beta(2,2) prior the modes are 10/15 and 91/132. Identify the independent trials before applying this to frames. |
| Neural training | If the loss falls, which tensors changed? What could stay frozen? | Trace the [stripe notebook](../lessons/04-torch.md) before a second backward pass. Compare one weight and its gradient before and after the optimizer step. |

Skip a familiar reading when the trainee can handle a changed example. A successful run and a clear explanation are separate pieces of evidence. The two teams can choose their own examples without assuming different entry requirements.

## Where to spend the time

The [training index](../TRAINING_INDEX.md) and [exercise index](../training/EXERCISE_INDEX.md) give the current budgets. The last two columns are editorial proposals. **Core** means the selected passage or activity. **Optional** means use it when a diagnostic or team goal calls for it. **Omit** applies to that assignment. Keep the underlying requirements such as timing, K-means and receptive fields.

| Stage | Work + revisions | Study | Viewing | Core / optional / omit | Selected reading |
|---|---:|---:|---:|---:|---:|
| Development | 62 + 8 h | 10–14 h | 3–5 h | 11 / 0 / 1 | 3 h 30 |
| Computer vision | 21 + 4 h | 12–18 h | 8–12 h | 10 / 2 / 0 | 4 h 50 |
| Machine learning | 27 + 4 h | 14–22 h | 3–5 h | 23 / 4 / 2 | 6 h 35 |
| Deep learning | 86 + 10 h | 16–26 h | 18–28 h | 28 / 16 / 3 | 7 h 23 |
| Total | 196 + 26 h | 52–80 h | 32–50 h | 72 / 22 / 6 | 22 h 18 |

After the [second export](reading-candidates.md#second-export), allow 10 minutes for the new async exercise and 15 minutes for the shortened packaging guide. The [third export](reading-candidates.md#third-export) confirms the [local asyncio exercise](../reading/python-tools.html#two-requests) and moves the [polynomial fit and penalty comparison](../../readings/linear-regression-examples.html) into the core. Allow 15 minutes for that comparison. The desk keeps the historical source IDs for comparison.

The [fourth export](reading-candidates.md#fourth-export) changes the proposed route. Count the PCA plots inside reading 50 and keep the architecture comparison in 73. The proposed changes include items still awaiting source review.

Treat the minutes as a first estimate within existing study or lab blocks. They cover the desk selections. Leave time for the local chapters, papers, drawings, derivations, debugging and mentor questions. Count the previews of 13 and 14 once. The 20 minutes for 11 and 12 sit inside the [75-minute skills block](../reference/SKILLS_STAGE1.md). Reading 100 sits inside [two hours of open-model study](../lessons/07-open-models.md). The one-hour probe belongs to video work.

**What looks overrepresented?** I counted visible English word-like tokens on the original 96 offline pages at their initial state in Chromium. I used the main text or body, excluding code blocks, tables, navigation, math containers, sidebars, SVG and controls. This rough measure misses interactive steps and collapsed material. It gives about 32k, 24k, 62k and 147k tokens by stage. Before the second export, three development chapters (6–8) accounted for 61% of that stage. Five DL readings (70, 72, 80, 84, 96) account for 30% of DL. At an illustrative 200 words per minute, DL prose alone could occupy about 12 of the 16–26 study hours. Use these concentrations to choose where to focus. The counts cannot predict learning time or savings.

**Where is the schedule exposed?**

- [Stripe and oriented detection](../../labs/research/04-oriented-detection.md) share 12 + 2 hours. Keep the stripe explanation. Agree on a small comparison table before training. Reuse a baseline, change the schedule with the optimizer held fixed, then the optimizer with the schedule held fixed where meaningful. Check batch mixing and group overlap separately. A two-run comparison that changes both supports a claim about the combined recipe only.
- [Clouds](../../labs/research/04-clouds.md) requires an evaluated baseline and a presentation. The 7 + 1 hours cover the proposal and revision only. Reserve **4–8 additional active hours provisionally** for running, evaluating and presenting a prepared baseline. Re-estimate after the first dataset and run. Unattended training under the lab's 16-hour GPU limit is separate. With that allowance, 326–372 active hours become 330–380 and the scheduling envelope becomes 350–400. These are scheduling scenarios without cohort measurements.
- Eight 45-minute conversations use six hours. The [two handover windows](../../labs/research/06-handover.md) use another 80 minutes. That leaves 40 minutes of the eight-hour attendance allowance for other reviews. Identify which meetings include the skills demonstration and the project reviews, and budget additional attendance explicitly if needed.
- Video, queue work and handover total **74 hours including corrections**. Protect the sampling test, label audit, restart and peer replay before allocating extra time to architecture surveys, full ViT replication, LoRA or compiler internals. Use one lecture sequence and deepen selected sections on demand.

## Recommended order and coverage gaps

### 1. Development

Keep [manual Python](../../labs/research/01-python-manual.md) before [assisted work](../syllabi/development.md). The first budget row groups preparation with skills, so mark the later start of skills clearly. Use the guided Git game first and ask what a colleague can fetch after a push. Replace the dynamic build-system detour (6) with the [timing decorator and cache example](../reading/python-tools.md). Time consumption of a lazy result and replace the bytes behind the same filename.

Preview image axes and task outputs before [polygon editing](../../labs/research/01-polygons.md). Reopen one changed annotation in the consumer. Count labels before joining predictions to avoid multiplying rows. Keep the [first SAM2 deployment and CI steps](../../labs/research/01b-sam2-service.md) manual. Trace one request that reaches a healthy service but produces the wrong coordinates. Leave package publishing and the full coroutine crawler for a concrete failure.

### 2. Computer vision

Keep the full filtering and geometry chapters with the visual aids requested in [Nir’s decisions](reading-candidates.md#nirs-first-exported-decisions). Separate the two geometry visits. Use lines and a planar warp for plates, then correspondences and triangulation for stitching. Use the [CV lab](../../labs/research/02-classical-cv.md) to preserve original IDs, detector misses, configuration, fallback reasons and latency for ML. Avoid selecting the final method on these examples.

Both teams need practical epipolar reasoning, depth and [dense-match checks](../reading/cv-geometry.md#checking-dense-matches). Check independent roof and road points, parallax, repeated windows and occlusion. Bring a pair where the correct decision is to refuse the stitch. Teach sampling and aliasing at first pass. Keep FFT filtering and camera pose optional.

### 3. Machine learning

Move 35 and 39 before the first metric comparison in [ML task 1](../../labs/research/03-evaluation-ml.md). Freeze eligibility, prediction time, groups, denominator and the two runs. In the [four plates](../lessons/03-metrics-ml.md) both get 3/4 exactly right. Character error rises from 1/16 to 4/16. Ask which outcome the consumer values and what happens to a missing detection. Add a small uncertainty check by recomputing the paired difference after leaving each scene out. With few groups, report instability and avoid strong generalization claims.

Build one row per motion decision before scaling. Fit transforms inside training folds. Keep a rule baseline, bagging and boosting, then compare to a learned model on held-out groups. Keep K-means in 47. Drop the repeated treatment in 48. For task 3, use the [truck queue](../lessons/03-metrics-ml.md#detection-rescoring) and [PR calculation](../reading/ml-metrics.md#one-object-can-produce-two-detections) before toolkit conventions. Freeze [training labels](../reference/WORKED_EXAMPLES.md#ml-evaluation) in original detector order. Rematch for each ranking under evaluation. Compare raw, rule and learned scores, with a metadata ablation. Keep AP for detection and MRR for first useful retrieval.

### 4. Deep learning and delivery

Use [the syllabus](../syllabi/deep.md) to connect the stripe notebook, receptive fields and the architecture experiment. Draw a residual block and one alternative. Trace two-stage proposals, a dense head, suppression and an oriented failure. Separate confidence, NMS overlap and evaluation IoU. Teach attention before the [DETR cost matrix](../reading/dl-detection-head.md#set-detection). Its two assignments cost 10 and 4. The short matching blog belongs here as a supplement. Omit PixelCNN masks (69) from the common assignment.

Resolve one wording conflict. The [Torch lesson](../lessons/04-torch.md) calls generative modeling optional. The syllabus asks for sketches of each family. Keep the roles of an autoencoder, VAE, GAN and diffusion model, and a drawing of [recurrent state](../reading/dl-sequences.md). Leave full gate derivations and generative implementations optional. Keep [metric versus relative depth](../reading/dl-3d.md) common.

The largest gaps are connections between readings and decisions already present in the labs. Add these short prompts to the route before commissioning more surveys.

| Where to put it | What the trainee should bring |
|---|---|
| [Mask decoder](../reading/dl-segmentation-head.md) before [clouds](../lessons/05-clouds.md) | Two masks with equal skipped area and different hidden objects. Agree on thin cloud and inference bands, then justify a threshold with downstream costs. |
| [Retrieval and RAG](../reading/dl-retrieval.md#rag) after exact search and MRR | Keep record 17 first and truncate its sensor field in the prompt. Reciprocal rank stays fixed while answer support changes. Teach this before specialized multimodal papers. |
| [Open models](../lessons/07-open-models.md) before [ordinary video](../../labs/research/05-video.md) | A real local embedding and traces for a detector and a visual assistant, using saved outputs where permitted. Undo padding, resize and crop to recover (410, 125), then check a fresh load. |
| [Video](../lessons/06-video.md) before accepting the baseline | The road is visible from 4.25 to 4.75 seconds. Shift integer sample times by half a second and reverse the same frames. Explain the separate effects of coverage and order. |
| [Queue and SAM3](../../labs/research/05b-rabbitmq-sam3-detector.md) before detector training | Split by scene before pseudo-labeling. Audit missed and false labels independently. Crash after saving and before acknowledgement, then verify one durable result on redelivery. Train one selected detector. |
| [Handover](../../labs/research/06-handover.md) | A peer loads the frozen inference artifacts in a clean process, checks timestamps and predictions against the service and tries a new clip. |

Offer uneven decoder overlap (89) when masks show artifacts. For the video team, try 99 after the ordinary-camera baseline. Hold the target frame fixed, remove a neighbor and inspect motion, occlusion and flicker. A sharper isolated frame cannot establish which details came from the scene.

The [penguin boundary](../../readings/logistic-regression.md) is corrected in both editions. For 2z₀ + z₁ = 0 at z₀ = 1, z₁ must be −2. The fitted example checks the same sign and the return to millimetres against the original plot.

## Check these claims before publishing

| Reading | Independent check | Recommended action |
|---|---|---|
| [39 · ROC AUC](../../readings/metrics-classification.md) | Give the only positive score 0.1 and the only negative 0.9. Zero pairs are ordered correctly. | Describe 0.5 as chance and 0 as the reversed perfect ranking. |
| [48 · K-means](../../readings/k-means.md) | 1,000 RGB pixels need 3,000 raw bytes. Packed 4-bit indices plus 16 RGB entries need 500 + 48 bytes before headers. | Remove the million-fold file-size claim before reusing the example. |
| [54 · Softmax](../../readings/basics.html) | Logits 2 and 4 give 0.1192 and 0.8808. | Round to 0.12 and 0.88 and distinguish the output from observed reliability. |
| [61 · Whitening](../../readings/cs231n-neural-networks-2.html) | A centered component with variance 9 has unit variance after dividing by 3. | Align prose and code comment with the square-root denominator, including the stabilizer. |
| [88 · Verification](../../readings/face-verification.md) | Always predicting different identities gets 4,500/4,950 ≈ 90.9%. | Correct 89%. Label accuracy at the F1-selected threshold as validation and test once on independent identities for the unseen-person claim. |

## How to use the review

Choose **Hide Astra suggestions** for an independent pass. Check topic relevance, the source and its figures, then edits. **Fill recommendation** creates an editable draft for one reading. Confirm it at the bottom or discard it. Prior answers remain in place until you confirm replacement. A manual decision saves as you go. **Find another source** stays open. Export includes separate drafts so you can resume. Compare reads only the other reviewer’s answers. Exchange JSON directly and keep it out of Git.

The [100 proposals](astra-recommendations.js) cover the 96 original assignments and four proposed topics. They use the local materials, sampled rendered examples, previous human feedback and [source comparisons](reading-candidates.md). They do not certify external replacements or change student pages, grades or human decisions. Resolve disagreements before [offline publication](offline-reading-wiki.md). Pilot the route with a newcomer and an experienced researcher. Log active time, waits, hints, one saved result reopened by its consumer and an unseen example. Review the estimates after the first run.

Run the [desk check](../../tools/check_reading_desk.py) with cached Playwright and Chromium available. Set `CHROMIUM` to the local executable if needed.

```sh
uv run --offline --no-project --with playwright==1.55.0 python tools/check_reading_desk.py
```
