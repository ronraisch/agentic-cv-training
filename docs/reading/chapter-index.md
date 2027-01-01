<a name="browse-the-reading-shelf"></a>

# Research training syllabus

<!-- trainee-navigation -->
[← Previous — Practical work and exercise index](../training/EXERCISE_INDEX.md) · [Next → — Stage 0 · Set up your workspace](../../labs/research/00-installations.md)
<!-- /trainee-navigation -->

[Source coverage](sources.md)

**Study for two mentor sessions per stage.** Try each topic’s self-check without notes. Bring a result you checked and one question. Prepare the discussion topics even if no assignment uses them.

**Work through the assignments in order.** Use the links beside each one to check your prerequisites. Keep studying the other topics alongside the labs.

Choose one source where the material overlaps. Follow both steps when a topic pairs an explanation with practice. Extras are marked “Optional”. If you can already solve a fresh example, skip the familiar material. External links need internet access.

Assignment times include corrections. A working day is 7–8 hours. Plan for five days per week. [Full time budget](../training/EXERCISE_INDEX.md#time-budget)

[1 Development](#stage-development) · [2 Computer vision](#stage-cv) · [3 Machine learning](#stage-ml) · [4 Deep learning](#stage-deep)

<a name="stage-development"></a>

## 1 · Development

10–14 h study · 3–5 h viewing · [Course videos](development.md#videos-and-course-selection) · [Reading list](../syllabi/development.md)

**Mentor session 1**<br>Walk through the parser on an unseen file.

[Linux and GitLab](#workspace) · [Python contracts](#python) · [Code review](#verification)

**Mentor session 2**<br>Trace a saved annotation into the app and reproduce a failed request.

[Image coordinates](#coordinates) · [Agent verification](#agents) · [Timing and concurrency](#concurrency) · [HTTP and deployment](#http)

<a name="labs-development"></a>

### Practical work

| Assignment and time | Before you start | Completion criteria |
| --- | --- | --- |
| [1. Workspace and development setup](../../labs/research/00-installations.md)<br>6 h (0.8–0.9 days) | Start with the devbox. Continue with [Python and model setup](../setup/GETTING_STARTED_INTERNAL.md#stage-1-prepare-for-development). | Run the debugger and verify a tool call after reconnecting. Confirm the model ID. Return to skills practice after the manual review. |
| [2. XML parser and panda drawing](../../labs/research/01-python-manual.md)<br>24 h (3.0–3.4 days) | [Linux and GitLab](#workspace) · [Python contracts](#python) · [Code review](#verification)<br>Write the code and tests by hand. | Render a new XML file and reject invalid input. Explain where parsing, validation and drawing belong. |
| [3. Annotation editor](../../labs/research/01-polygons.md)<br>24 h (3.0–3.4 days) | [Image coordinates](#coordinates) · [Agent verification](#agents)<br>Finish the manual Python review first. Skills practice counts toward step 1. | Save an edit, reload it in the consuming tool and verify that the vertices still match the image. |
| [4. SAM2 service and CI/CD](../../labs/research/01b-sam2-service.md)<br>16 h (2.0–2.3 days) | [Timing and concurrency](#concurrency) · [HTTP and deployment](#http)<br>Build and deploy the first service by hand. | Reproduce a prediction through the deployed route. Trace the same revision from GitLab to its running image. |

<a name="workspace"></a>

### Linux processes and GitLab revisions

[Development](#stage-development) · Mentor session 1 · [Before assignment 2](#labs-development)

**Use both** · Find a running job with [Linux commands](../../readings/research-shell.html). Then follow a change from commit to review in [GitLab](../../readings/research-git.html).

**Optional** · [Practise branching](../../readings/visual-git.html).

**Done when you can** identify a run by its process and logs. Give a teammate the exact revision to reproduce it.

**Self-check** · The GPU holds 12 GB and the last training log is ten minutes old. Your teammate cannot see your latest commit. Check each symptom independently.

<details>
<summary>Compare your answer</summary>

Compare step counters over time and inspect worker logs for a stalled input. Compare the local and remote branch tips. A local commit becomes available to teammates after you push it.

</details>

<a name="python"></a>

### Python modules and input validation

[Development](#stage-development) · Mentor session 1 · [Before assignment 2](#labs-development)

**Read** · [Python foundations](development-foundations.md) and the [shape examples](legacy-shape-rendering.md).

**Optional** · [Python packaging](../../readings/packaging-path.html).

**Done when you can** draw the boundary between decoding a file, validating geometry and drawing a shape. Give each step a test.

**Self-check** · Tomorrow the same circles arrive as JSON. Identify the function that changes and a test you can keep.

<details>
<summary>Compare your answer</summary>

Replace the XML decoder. Send the same circle through both decoders and compare validated geometry. Both paths must still reject a negative radius before drawing.

</details>

<a name="verification"></a>

### Readable code and regression tests

[Development](#stage-development) · Mentor session 1 · [Before assignment 2](#labs-development)

**Choose one** · Read [Clean Code fundamentals](good-code.md#clean-code-fundamentals) or watch [talk 1](https://youtu.be/7EmboKQH8lM) and [talk 2](https://youtu.be/2a_ytyt9sf8).

**Done when you can** name one rule that belongs in a single function. Write a test that would fail if a caller silently changed that rule.

**Self-check** · A new renderer accepts a zero-width rectangle. Parsing still succeeds. Place the check and choose two inputs that catch an off-by-one fix.

<details>
<summary>Compare your answer</summary>

Validate the width when constructing the shared shape. Test zero and the smallest valid integer width, one. Repeat through each renderer’s input path.

</details>

<a name="coordinates"></a>

### Image coordinates and persistent IDs

[Development](#stage-development) · Mentor session 2 · [Before assignment 3](#labs-development)

**Use both** · Trace a point in [image coordinates](../../readings/image-basics.html). Then use [arrays and tables](arrays-data.md) to join predictions by ID.

**Done when you can** convert image coordinates to array indices and back. Preserve the association between a frame and its annotations after sorting.

**Self-check** · A 640 × 480 image is resized to 320 × 240 and padded by 40 rows above and below. Map (120, 100) back to the original using continuous coordinates. Give a test that catches a swapped axis.

<details>
<summary>Compare your answer</summary>

Remove the padding before scaling. The result is (240, 120) in continuous image coordinates. Try an off-centre point such as (600, 40). It maps to (300, 60) and must return to (600, 40) after saving and reopening.

</details>

<a name="agents"></a>

### Checking an agent’s changes

[Development](#stage-development) · Mentor session 2 · [Before assignment 3](#labs-development)

**Read** · [Skills practice](../reference/SKILLS_STAGE1.md) after your manual Python review.

**Optional** · [Coding agent interview](https://www.youtube.com/watch?v=zcLPGC-tvgk).

**Done when you can** explain which skill ran and show the result in the tool that consumes it.

**Self-check** · The agent says saving a polygon works. Its test reads the same object from memory. Design a check that would catch a missing write.

<details>
<summary>Compare your answer</summary>

Save a new polygon with unequal x and y coordinates. Close the process, reopen the file in the consuming app and compare the ID, vertices and overlay.

</details>

<a name="concurrency"></a>

### Timing decorators, caches and concurrency

[Development](#stage-development) · Mentor session 2 · [Before assignment 4](#labs-development)

**Read** · [Python tools](python-tools.md) through [two requests](python-tools.md#two-requests).

**Done when you can** write a timing decorator that preserves the result and exceptions. Explain when concurrent requests can overlap.

**Self-check** · Each call waits 90 ms for I/O and spends 10 ms on the event loop. Estimate the time for two identical calls, sequentially and concurrently, with an empty cache.

<details>
<summary>Compare your answer</summary>

Sequential calls take about 200 ms. If both waits start together, the two CPU sections still run in turn, so expect about 110 ms. Measure misses separately from cache hits.

</details>

<a name="http"></a>

### HTTP requests and service deployment

[Development](#stage-development) · Mentor session 2 · [Before assignment 4](#labs-development)

**Use both** · Trace one [request and response](development-interfaces.md). Then follow the container image from [GitLab to deployment](../../readings/ci-deployment.html).

**Optional** · [Try the requests offline](../../readings/research-api.html#requests).

**Done when you can** locate validation, inference and storage. Match a running service to its source revision.

**Self-check** · Health checks pass. A threshold of 1.4 and a valid production image both fail. Separate an input problem from a deployment problem.

<details>
<summary>Compare your answer</summary>

Send a valid request with the same image. Check whether the invalid threshold was rejected before inference. Trace the valid request into the model logs and verify the deployed image digest and mounted weights.

</details>

<a name="stage-cv"></a>

## 2 · Classical computer vision

12–18 h study · 8–12 h viewing · [Course videos](cv.md#videos-and-course-selection) · [Reading list](../syllabi/cv.md)

**Mentor session 1**<br>Derive a line vote and predict a filter response.

[Sampling and filters](#filters) · [Thresholds](#thresholds) · [Hough voting](#hough)

**For discussion** · [Fourier analysis](#frequency)

**Mentor session 2**<br>Defend the alignment on a difficult pair. Explain a stereo or flow failure.

[Perspective](#projection) · [Robust matching](#matching) · [Warp validation](#warp)

**For discussion** · [Stereo and depth](#stereo) · [Optical flow](#flow)

<a name="labs-cv"></a>

### Practical work

| Assignment and time | Before you start | Completion criteria |
| --- | --- | --- |
| [5. Plate rectification](../../labs/research/02-classical-cv.md#task-1-rectify-a-plate-before-recognition)<br>13 h (1.6–1.9 days) | [Sampling and filters](#filters) · [Thresholds](#thresholds) · [Hough voting](#hough) · [Perspective](#projection)<br>Keep an unmodified crop for comparison. | Save the original IDs, misses, both crop versions, fallback reasons and timings for the ML comparison. |
| [6. Two-image stitching](../../labs/research/02-classical-cv.md#task-2-stitch-two-images-from-one-flight)<br>12 h (1.5–1.7 days) | [Robust matching](#matching) · [Warp validation](#warp)<br>Reuse the perspective model from step 5. | Test points excluded from fitting. Check roof and road alignment, parallax, repeated windows and occlusion. Justify one rejected stitch. |

<a name="filters"></a>

### Sampling, convolution and edges

[Classical computer vision](#stage-cv) · Mentor session 1 · [Before assignment 5](#labs-cv)

**Choose one** · Read [Signals and filters](cv-filtering.md) or watch [UD810 1 and 2A](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Practice** · Compare [four outputs for one photograph](../../readings/vision-tasks.html). Mark the coordinates each task needs.

**Optional** · [Image filtering examples](../../readings/1-image-filters.html).

**Done when you can** predict the response of an asymmetric filter to an edge and explain when to blur before resizing.

**Self-check** · Reduce alternating black and white columns by half. Compare taking even columns, taking odd columns and averaging pairs first.

<details>
<summary>Compare your answer</summary>

The two sampling offsets give opposite constant images. Averaging each pair first gives the same grey at both offsets. Filtering removes detail above the new sampling limit.

</details>

<a name="thresholds"></a>

### Thresholds, colour and morphology

[Classical computer vision](#stage-cv) · Mentor session 1 · [Before assignment 5](#labs-cv)

**Step 1** · Compare global and local [thresholds](../../readings/thresholding.html).

**Step 2** · Study colour and morphology in [UD810 9A–9B](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml) or try [morphological filtering](../../readings/morphological-filtering.html) on a colour channel.

**Done when you can** choose a threshold under uneven lighting and a structuring element that preserves narrow strokes.

**Self-check** · A shaded plate loses half its letters. Increasing the closing radius joins adjacent characters. Separate the two errors.

<details>
<summary>Compare your answer</summary>

Inspect the binary mask before closing. Use a local reference for uneven illumination, then reduce the element along the gap between letters. Check stroke continuity and distinct characters.

</details>

<a name="hough"></a>

### Line detection with Hough voting

[Classical computer vision](#stage-cv) · Mentor session 1 · [Before assignment 5](#labs-cv)

**Choose one** · Read [Hough voting](cv-geometry.md#voting-for-a-geometric-explanation) or watch [UD810 2B](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Optional** · [Interactive Hough lines](../../readings/hough-lines.html).

**Done when you can** turn one edge pixel into votes and predict how bin width affects two nearly parallel lines.

**Self-check** · Two pixels lie at (3, 1) and (3, 8). Compute their distances along a normal at 0° and 90°. Identify the vote they share.

<details>
<summary>Compare your answer</summary>

At 0° both project to 3. At 90° the distances are 1 and 8. Their shared peak describes the vertical line x = 3. Coarser distance bins can merge it with a nearby parallel line.

</details>

<a name="frequency"></a>

### Spatial frequencies and Fourier spectra

[Classical computer vision](#stage-cv) · Mentor session 1 · For discussion

**Choose one** · Read [Fourier intuition](cv-filtering.md#fourier-intuition-and-implementation) or watch [UD810 2C](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Optional** · [Interactive Fourier guide](../../readings/interactive-fourier.html) and FFT filtering.

**Done when you can** sketch the spectrum of a striped image and predict how rotating or shifting the stripes changes it.

**Self-check** · Vertical stripes repeat every eight pixels. Predict the two fundamental peaks after a horizontal shift of two pixels and after a 90° rotation.

<details>
<summary>Compare your answer</summary>

The peaks start on the horizontal frequency axis at ±1/8 cycles per pixel. A circular shift changes phase by a quarter cycle and preserves magnitude. Rotation moves the peaks to the vertical axis.

</details>

<a name="projection"></a>

### Camera projection and planar transforms

[Classical computer vision](#stage-cv) · Mentor session 2 · [Before assignment 5](#labs-cv)

**Choose one** · Read [Homogeneous coordinates and camera projection](cv-geometry.md#homogeneous-coordinates-and-transformations) or watch [UD810 3A, 3C and 3D](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Done when you can** map a point through a homography and state when a single plane describes the scene.

**Self-check** · Your transform returns (600, 300, 3). Locate that point in pixels. Explain why a transform fitted on a road can miss the roof.

<details>
<summary>Compare your answer</summary>

Divide by the last coordinate to obtain (200, 100). With camera translation the roof has different parallax. Check points on both planes independently.

</details>

<a name="stereo"></a>

### Epipolar geometry and stereo depth

[Classical computer vision](#stage-cv) · Mentor session 2 · For discussion

**Choose one** · Read [Stereo and epipolar geometry](cv-geometry.md#stereo-and-epipolar-geometry) or watch [UD810 3B](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Optional** · [Two-view geometry](../../readings/part1-basics-and-two-view-geometry.html).

**Done when you can** draw the search line for a corresponding point. Convert disparity into depth and identify an unreliable match.

**Self-check** · For a rectified pair with focal length 800 px and baseline 0.2 m, compare disparities of 8 and 4 px. Estimate the effect of measuring one pixel too much.

<details>
<summary>Compare your answer</summary>

Depth is 160 divided by disparity, in metres. The estimates fall from 20 to 17.8 m and from 40 to 32 m. Small disparities amplify the same pixel error.

</details>

<a name="matching"></a>

### Corners, descriptors and RANSAC

[Classical computer vision](#stage-cv) · Mentor session 2 · [Before assignment 6](#labs-cv)

**Choose one** · Read [Features through RANSAC](cv-matching-motion.md) or watch [UD810 4A–4C](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Optional** · [Reconstruction and estimation](../../readings/part2-reconstruction-and-estimation.html).

**Done when you can** select distinctive points, reject ambiguous descriptors and test the fitted model on independent points.

**Self-check** · A repeated window pattern gives 90% inliers and shifts every match by one window. Design a check that survives this failure.

<details>
<summary>Compare your answer</summary>

Hold out manually identified, distinctive corners outside the pattern. Measure their errors and inspect the displacement direction. RANSAC can reward a consistent but wrong translation.

</details>

<a name="warp"></a>

### Warping and dense correspondence checks

[Classical computer vision](#stage-cv) · Mentor session 2 · [Before assignment 6](#labs-cv)

**Use both** · Trace an [inverse warp](cv-matching-motion.md#warping-and-blending). Then check [dense matches](cv-geometry.md#checking-dense-matches) on independent points.

**Done when you can** choose interpolation and check road and roof points separately. Mark occlusions and repeated patterns before reporting alignment.

**Self-check** · Held-out road points have horizontal errors of +1 and −1 px. Roof errors are +7 and +6 px. Test a −6 px shift against a 2 px tolerance. Give a way to distinguish parallax from bad matches.

<details>
<summary>Compare your answer</summary>

The road changes to −5 and −7 px while the roof changes to +1 and 0. No single horizontal shift can meet both tolerances. Check independently identified points at each height and exclude repeated patterns and occlusions.

</details>

<a name="flow"></a>

### Optical flow and tracking

[Classical computer vision](#stage-cv) · Mentor session 2 · For discussion

**Choose one** · Read [Optical flow through tracking](cv-matching-motion.md#optical-flow-from-local-evidence) or watch [UD810 6 and 7A](https://docs.google.com/spreadsheets/d/1ecUGIyhYOfQPi3HPXb-7NndrLgpX_zgkwsqzfqHPaus/pubhtml).

**Done when you can** explain brightness constancy and show which motion a straight edge can constrain.

**Self-check** · A vertical edge moves three pixels right and five down. Predict what a small patch halfway along the edge can recover. Choose a second patch.

<details>
<summary>Compare your answer</summary>

Only the three-pixel horizontal component is observable on an ideal straight edge. A visible corner adds a second gradient direction. Check that the corner remains visible in both frames.

</details>

<a name="stage-ml"></a>

## 3 · Machine learning and evaluation

14–22 h study · 3–5 h viewing · [Course videos](ml.md#videos-and-course-selection) · [Reading list](../syllabi/ml.md)

**Mentor session 1**<br>Defend a split and compare two model families.

[Estimation](#estimation) · [Grouped validation](#validation) · [Model choice](#models)

**For discussion** · [Ensembles](#ensembles)

**Mentor session 2**<br>Calculate a metric by hand. Explain a misleading result and its uncertainty.

[Error rates](#rates) · [Detection AP](#ap)

**For discussion** · [Ranking and MRR](#ranking) · [PCA and clustering](#clusters)

<a name="labs-ml"></a>

### Practical work

| Assignment and time | Before you start | Completion criteria |
| --- | --- | --- |
| [7. Plate recognition evaluation](../../labs/research/03-evaluation-ml.md#task-1-did-plate-rectification-help)<br>7 h (0.9–1.0 days) | [Grouped validation](#validation) · [Error rates](#rates)<br>Reuse every original plate ID from step 5. | Report exact matches, character errors and latency. Keep misses in the denominator and check the effect of removing one scene. |
| [8. Motion classification](../../labs/research/03-evaluation-ml.md#task-2-classify-tracklet-motion)<br>14 h (1.8–2.0 days) | [Estimation](#estimation) · [Model choice](#models)<br>Reuse the grouped split method from step 7. | Compare a rule and a trained classifier on unseen sequences. Reload the model and reproduce a decision from the observations available at that time. |
| [9. Detection rescoring](../../labs/research/03-evaluation-ml.md#task-3-rescore-frozen-detections)<br>10 h (1.3–1.4 days) | [Detection AP](#ap)<br>Freeze the boxes and vary only the scores. | Rematch each ranking and compare precision–recall curves and AP. Separate ranking gains from objects the detector missed. |

<a name="estimation"></a>

### Estimation and linear models

[Machine learning and evaluation](#stage-ml) · Mentor session 1 · [Before assignment 8](#labs-ml)

**Read** · [Estimation and linear models](ml-foundations.md).

**Practice** · Start with [features and labels](../../readings/ml-introduction.html). Try the [regression exercises](../../readings/regression-course.html) before [gradient descent](../../readings/gradient-descent.html).

**Optional** · [Itay · Statistics](https://www.youtube.com/watch?v=aClpa7VORrE&list=PLuS9MY73SUnKeZQBk5LWxZah_-njyk-gV&index=12) or [Maximum likelihood and regularization](../../readings/maximum-likelihood.html).

**Done when you can** choose a loss for a continuous target and a binary outcome. Explain how a prior changes a maximum likelihood estimate.

**Self-check** · Three out of three plates are readable. Estimate the success probability by maximum likelihood and then with a Beta(2, 2) prior using the posterior mode.

<details>
<summary>Compare your answer</summary>

Maximum likelihood gives 1. The posterior is Beta(5, 2), with mode 4/5. A small sample leaves room for the prior to pull the estimate away from certainty.

</details>

<a name="validation"></a>

### Grouped splits, bias and shift

[Machine learning and evaluation](#stage-ml) · Mentor session 1 · [Before assignment 7](#labs-ml)

**Read** · [Bias and validation](ml-bias-validation.md). Use the [fairness cases](../../readings/fairness-course.html) to identify a group missing from an evaluation.

**Done when you can** choose the unit of independence, keep it intact during validation and estimate uncertainty on paired results.

**Self-check** · Two hundred clips come from four cameras. The next deployment adds a fifth. Explain why bootstrapping clips can give a narrow interval and propose a stronger test.

<details>
<summary>Compare your answer</summary>

Clips from the same camera share conditions. Hold out one camera at a time, compare methods on the same examples and report all four differences. Four cameras still give limited evidence about a new one.

</details>

<a name="models"></a>

### Generative classifiers, neighbours and margins

[Machine learning and evaluation](#stage-ml) · Mentor session 1 · [Before assignment 8](#labs-ml)

**Use both** · Inspect [feature scaling](../../readings/ml-scaling.html). Then compare [Naive Bayes, Gaussian classifiers, KNN and SVM](ml-generative-neighbors.md).

**Done when you can** choose a classifier from the feature scales, class geometry and sample size. Fit preprocessing inside each training fold.

**Self-check** · Two neighbours differ from a query by (1 m, 4 s) and (2 m, 1 s). Predict the Euclidean nearest neighbour before and after converting metres to centimetres.

<details>
<summary>Compare your answer</summary>

The second wins at √5 versus √17. After conversion the first wins at roughly 100 versus 200. Define a meaningful distance or scale using training data only.

</details>

<a name="ensembles"></a>

### Trees, bagging and boosting

[Machine learning and evaluation](#stage-ml) · Mentor session 1 · For discussion

**Read** · [Trees and ensembles](ml-trees-ensembles.md).

**Optional** · [Ron · Advanced ML](https://youtu.be/-KWgXpDZVoI?si=Za38DBG7d9ppzUdZ).

**Done when you can** contrast averaging trees with sequential error correction. Show how to train a stacking model without leaking labels.

**Self-check** · Three trees trained on identical rows with identical settings give identical predictions. Predict the effect of averaging. Suggest a change and a validation check.

<details>
<summary>Compare your answer</summary>

Averaging identical outputs changes nothing. Resample training groups or features to diversify trees. Compare the ensemble with a single tree on the same unseen groups.

</details>

<a name="rates"></a>

### Classification, regression and calibration

[Machine learning and evaluation](#stage-ml) · Mentor session 2 · [Before assignment 7](#labs-ml)

**Read** · [Decision units through regression](ml-metrics.md).

**Done when you can** calculate precision and recall at a threshold, choose a regression error and check whether predicted probabilities match observed frequencies.

**Self-check** · Out of 100 plates, 80 are detected. The old reader gets 60 right. The new path skips 10 difficult detections and gets 56 of the remaining 70 right. Calculate both rates on both denominators.

<details>
<summary>Compare your answer</summary>

Conditional accuracy rises from 60/80 = 75% to 56/70 = 80%. End-to-end accuracy falls from 60% to 56%. Pair the original 100 IDs and report skipped cases separately.

</details>

<a name="ap"></a>

### Detection matching and precision–recall

[Machine learning and evaluation](#stage-ml) · Mentor session 2 · [Before assignment 9](#labs-ml)

**Use both** · Read [detection matching](ml-metrics.md#detection-and-segmentation). Then reorder the [truck detections](../lessons/03-metrics-ml.md#detection-rescoring) by hand.

**Done when you can** match each prediction at most once, draw the precision–recall curve and compute average precision (AP) at a fixed overlap threshold.

**Self-check** · Two objects have qualifying detections in order A, A, B. Move B to second place. Compute AP in both orders using mean precision at true positives.

<details>
<summary>Compare your answer</summary>

The duplicate is a false positive. The first order gives (1 + 2/3)/2 = 5/6. The second gives (1 + 1)/2 = 1. Recall ends at one in both cases.

</details>

<a name="ranking"></a>

### Ranking by the first relevant result

[Machine learning and evaluation](#stage-ml) · Mentor session 2 · For discussion

**Read** · [Ranking and retrieval](ml-metrics.md#ranking-and-retrieval).

**Done when you can** calculate mean reciprocal rank (MRR) with misses and give a retrieval failure it cannot detect.

**Self-check** · The first useful hit ranks 1, 4 and outside the top ten on three queries. Compute MRR@10. Predict the effect of removing all other useful results.

<details>
<summary>Compare your answer</summary>

The scores are 1, ¼ and 0. Their mean is 5/12, about 0.417. Removing later hits leaves MRR unchanged even if recall drops sharply.

</details>

<a name="clusters"></a>

### Dimensionality reduction and clustering

[Machine learning and evaluation](#stage-ml) · Mentor session 2 · For discussion

**Read** · [PCA, clustering, t-SNE and UMAP](ml-unsupervised.md).

**Optional** · [HDBSCAN examples](../../readings/ml-hdbscan.html).

**Done when you can** explain the direction PCA preserves. Compare a centroid method and a density method on unequal clusters.

**Self-check** · A 2D embedding separates day and night clips perfectly. Design a check before interpreting the islands as two kinds of motion.

<details>
<summary>Compare your answer</summary>

Colour points by camera, lighting and motion. Compare neighbours in the original feature space and repeat within lighting groups. A projection can separate nuisance variables.

</details>

<a name="stage-deep"></a>

## 4 · Deep learning, open models and video

16–26 h study · 18–28 h viewing · [Course videos](deep.md#videos-and-course-selection) · [Reading list](../syllabi/deep.md)

**Mentor session 1**<br>Trace a gradient and follow a checkpoint into the app.

[Gradients](#training) · [CNNs](#cnn) · [Feature maps](#features) · [Detection](#detection) · [Attention and ViT](#attention) · [Training diagnosis](#debugging) · [Mask decoding](#masks)

**Mentor session 2**<br>Defend a video decision. Sketch a generative model and isolate a retrieval failure.

[Recurrence and video](#sequences) · [Vision and language](#open-models) · [Detection heads](#heads) · [Inference](#deployment)

**For discussion** · [Distributed training](#distributed) · [Embeddings](#embeddings) · [Generative models](#generation) · [Depth maps](#depth) · [Vector search and RAG](#retrieval)

<a name="labs-deep"></a>

### Practical work

| Assignment and time | Before you start | Completion criteria |
| --- | --- | --- |
| [10. Stripe classifier and oriented detection](../../labs/research/04-oriented-detection.md)<br>14 h (1.8–2.0 days) | [Gradients](#training) · [CNNs](#cnn) · [Detection](#detection)<br>Use [PyTorch Blitz](../../readings/pytorch-blitz.html) for the [stripe notebook](../lessons/04-torch.md#notebook-exercise--can-you-tell-a-horizontal-stripe-from-a-vertical-one). Before the detector run, try [one architecture change](#debugging) and repeat the [AP check](#ap). | Trace one gradient. Show a rotated box in the app and compare runs on the same held-out scenes. Isolate one training change. |
| [11. Cloud segmentation](../../labs/research/04-clouds.md)<br>8 h (1.0–1.1 days) for the proposal and revisions | [Feature maps](#features) · [Mask decoding](#masks)<br>Agree on thin cloud and available bands. | Train and evaluate a baseline. Show the team how a threshold affects work saved and visible objects hidden. |
| [12. Video classification](../../labs/research/05-video.md)<br>34 h (4.3–4.9 days) | [Recurrence and video](#sequences) · [Attention and ViT](#attention) · [Vision and language](#open-models)<br>Run the probe before training a baseline. | Test road, indoor/outdoor and sky-only predictions on a new clip. Show how timing affects one answer and when to abstain. |
| [13. Queued labelling and training](../../labs/research/05b-rabbitmq-sam3-detector.md)<br>24 h (3.0–3.4 days) | [Detection heads](#heads)<br>Review [job redelivery](development-interfaces.md#start-with-a-case) and audit the labels before training. | Replay an interrupted job without duplicating output. Export labels and evaluate one YOLO or RT-DETR model. |
| [14. Inference and handover](../../labs/research/06-handover.md)<br>16 h (2.0–2.3 days) | [Inference](#deployment)<br>Bring the saved model and a new clip. | A peer restarts the notebook, matches service outputs and timestamps, and runs a new clip without training. |

<a name="training"></a>

### Loss, regularization and backpropagation

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [Before assignment 10](#labs-deep)

**Choose one** · Read [Training a network](dl-training.md) or watch [CS231n 1 · introduction](https://www.youtube.com/watch?v=2fq9wYslV0A&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=1), [CS231n 2 · classifiers](https://www.youtube.com/watch?v=pdqofxJeBN8&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=2), [CS231n 3 · optimization](https://www.youtube.com/watch?v=dyNGd06MWn4&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=3), [CS231n 4 · backpropagation](https://www.youtube.com/watch?v=25zD5qJHYsk&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=4).

**Next** · Work through [data setup](../../readings/cs231n-neural-networks-2.html), [normalization](../../readings/normalization.html) and [training diagnostics](../../readings/cs231n-neural-networks-3.html) in order.

**Optional** · [Gradient descent](../../readings/intuition/gradient-descent.html).

**Done when you can** trace one scalar from a logit through loss, gradient and update. Separate a backward pass from a parameter change.

**Self-check** · A weight starts at 2. Two fresh backward passes each contribute 0.3. No gradients are cleared. Predict the weight before and after one plain SGD step at 0.1.

<details>
<summary>Compare your answer</summary>

Backward leaves the weight at 2. The accumulated gradient is 0.6, so the step gives 1.94. Clearing between passes would give 1.97.

</details>

<a name="cnn"></a>

### Convolution and receptive fields

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [Before assignment 10](#labs-deep)

**Choose one** · Read [Convolutional networks](dl-cnns.md) or watch [CS231n 5 · CNNs](https://www.youtube.com/watch?v=f3g1zGdxptI&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=5) and [CS231n 6 · architectures](https://www.youtube.com/watch?v=aVJy4O5TOk8&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=6).

**Optional** · [Computing receptive fields](../../readings/receptive-fields.html).

**Done when you can** calculate the output stride and receptive field of stacked layers. Predict when downsampling will erase a small object.

**Self-check** · Stack two 3 × 3 convolutions with strides 2 then 1 and no dilation. Calculate the receptive field away from the border. Reverse the strides.

<details>
<summary>Compare your answer</summary>

With stride 2 first, the second layer spans centres two pixels apart, giving 3 + 2 × 2 = 7. Reversing gives 3 + 2 × 1 = 5. Both have output stride 2.

</details>

<a name="features"></a>

### Feature maps, pooling and transfer

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [Before assignment 11](#labs-deep)

**Use both** · Inspect [feature maps](dl-feature-maps.md). Then trace the [classification head](dl-classification-head.md) through pooling.

**Optional** · [Grad-CAM](../../readings/grad-cam.html).

**Done when you can** choose a feature layer for localization or classification. Compare two ways of masking a region before trusting a heatmap.

**Self-check** · Shuffle the positions in each channel just before global average pooling. Predict the logits and explain what a spatial decoder would lose.

<details>
<summary>Compare your answer</summary>

Every channel mean survives, so a classifier that sees only these means returns the same logits. The decoder loses correspondence between features and pixels.

</details>

<a name="detection"></a>

### Object detection and segmentation

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [Before assignment 10](#labs-deep)

**Choose one** · Read [Detection and segmentation](dl-detection.md) or watch [CS231n 9 · detection and segmentation](https://www.youtube.com/watch?v=PTypu6GqEd4&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=9).

**Next** · Draw the [detector comparison](../syllabi/deep.md#explain-the-architecture-before-training-it) before your first run.

**Optional** · [SSD and anchor matching](../../readings/dl-ssd.html).

**Done when you can** trace proposals or dense predictions through scoring and suppression. Distinguish missing candidates from poor ranking.

**Self-check** · Two detectors keep three of eight trucks. Before filtering, A covers three and B covers all eight. Identify which can reach 75% recall by filtering alone. Design a test that separates the score threshold from suppression.

<details>
<summary>Compare your answer</summary>

Six matches are needed. A cannot recover absent candidates. Replay B’s saved candidates, vary one filter at a time, rematch at fixed IoU and count false positives. Coverage makes six possible but does not guarantee them.

</details>

<a name="attention"></a>

### Self-attention and vision transformers

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [Before assignment 12](#labs-deep)

**Step 1** · Read [attention](dl-attention.md) or watch [CS231n 8 · transformers](https://www.youtube.com/watch?v=RQowiOF_FvQ&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=8).

**Step 2** · Trace image patches in [ViT](dl-vit.md).

**Optional** · [Attention visualized](../../readings/intuition/attention.html).

**Done when you can** sketch queries, keys and values. Show how patch size affects positional information and attention memory.

**Self-check** · Halve the patch width from 16 to 8 on a 224 × 224 image. Ignoring special tokens, calculate the change in token count and attention scores per head.

<details>
<summary>Compare your answer</summary>

The grid grows from 14² = 196 to 28² = 784 tokens. Each token compares with four times as many tokens. The score matrix grows sixteenfold.

</details>

<a name="debugging"></a>

### Diagnosing a stalled model

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [During assignment 10](#labs-deep)

**Use both** · Read [Training bottlenecks](dl-intuition.md). Then run one [architecture comparison](../../readings/architecture-choices.html) and sketch how the gradient passes through a residual block.

**Done when you can** hold the split and inputs fixed. Use gradients and parameter values to explain whether a new layer learned.

**Self-check** · The loss falls and a new head has a nonzero gradient, yet its weights stay fixed. Identify two checks before changing the architecture.

<details>
<summary>Compare your answer</summary>

Verify that the optimizer contains those exact parameters and that their learning rate is nonzero. Compare a cloned tensor before and after the step. Other layers can lower the loss.

</details>

<a name="masks"></a>

### Segmentation heads and cloud masks

[Deep learning, open models and video](#stage-deep) · Mentor session 1 · [Before assignment 11](#labs-deep)

**Use both** · Trace a [mask decoder](dl-segmentation-head.md). Then work through the [cloud decision](../lessons/05-clouds.md).

**Done when you can** explain how a decoder recovers spatial detail. Relate a false cloud prediction to the downstream detector.

**Self-check** · Two masks have equal overlap with ground truth. One hides five small trucks, the other hides empty road. Choose an additional metric and its denominator.

<details>
<summary>Compare your answer</summary>

Measure the fraction of visible target objects lost among all visible targets on the same scenes. Report the work saved at each threshold alongside that loss.

</details>

<a name="sequences"></a>

### Recurrent state and video sampling

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · [Before assignment 12](#labs-deep)

**Step 1** · Read [sequence models](dl-sequences.md) or watch [CS231n 7 · recurrence](https://www.youtube.com/watch?v=kG2lAPBF7zA&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=7).

**Step 2** · Study the [video examples](../lessons/06-video.md) or watch [CS231n 10 · video](https://www.youtube.com/watch?v=wElqklprhPE&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=10).

**Done when you can** sketch the state path in an RNN and LSTM. Separate a missed event from a model that ignores order.

**Self-check** · A road is visible from 4.25 to 4.75 s. Sample at whole seconds, then shift by half a second. Design a separate test for sensitivity to order.

<details>
<summary>Compare your answer</summary>

The first schedule misses the road. The second sees it at 4.5 s. Reverse the exact same frames on an entering versus leaving task. Mean pooling cannot distinguish the two orders.

</details>

<a name="distributed"></a>

### Batch size across devices

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · For discussion

**Read** · In data-parallel training each worker starts with the same weights and processes its own batch. For equal batches, workers average their gradients before applying the same update. A slow worker or gradient exchange can delay the whole group.

**Optional** · [CS231n 11 · Distributed training slides](https://cs231n.stanford.edu/slides/2025/lecture_11.pdf).

**Done when you can** sketch one synchronized update and identify a communication cost that can limit speedup.

**Self-check** · Four workers each process 16 distinct samples and average gradients once per step. Compare updates per pass over 640 samples with one worker at batch size 16.

<details>
<summary>Compare your answer</summary>

The global batch is 64, giving 10 updates instead of 40. Workers must exchange gradients. Measure synchronization time before assuming fourfold speedup.

</details>

<a name="embeddings"></a>

### Self-supervision and verification

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · For discussion

**Step 1** · Read [self-supervision](dl-self-supervision.md) or watch [CS231n 12 · self-supervision](https://www.youtube.com/watch?v=4howBU7THbM&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=13).

**Step 2** · Set a [verification threshold](../../readings/face-verification.html).

**Done when you can** sketch a contrastive pair and a teacher–student update. Choose a threshold using held-out identities.

**Self-check** · A threshold gives a 0.1% false match rate. Estimate false accepts across 100,000 nonmatching pairs and explain why a pairwise result alone cannot validate a gallery search.

<details>
<summary>Compare your answer</summary>

Expect about 100 false accepts. Search picks the best among many candidates per query. Measure false identifications on full galleries with unseen identities.

</details>

<a name="open-models"></a>

### Vision-language models and open vocabulary

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · [Before assignment 12](#labs-deep)

**Step 1** · Read [vision and language](dl-vision-language.md) or watch [CS231n 16 · vision and language](https://www.youtube.com/watch?v=mQOK0Mfyrkk&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=16).

**Step 2** · Complete the [one-hour probe](../lessons/07-open-models.md#one-hour-intuition-probe-not-three-deployments) before the video baseline.

**Done when you can** distinguish a similarity score, a localized box and a generated answer. Test a failure on an unfamiliar clip.

**Self-check** · A crop raises the score for “road” but removes every road pixel. Separate background cues from evidence of a road.

<details>
<summary>Compare your answer</summary>

Compare a road-only crop, background-only crop and unrelated background with identical prompts. Inspect localization and allow abstention if the score follows context.

</details>

<a name="heads"></a>

### Dense heads and DETR queries

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · [Before assignment 13](#labs-deep)

**Read** · [Detection heads](dl-detection-head.md) after attention and conventional detection.

**Optional** · [DETR walkthrough](https://www.youtube.com/watch?v=T35ba_VXkMY).

**Done when you can** compare dense assignment with one-to-one matching. Explain what unmatched queries learn.

**Self-check** · A decoder emits one box per query and has 50 queries for 70 distinct objects. Bound recall and decide whether lowering the threshold can remove that limit.

<details>
<summary>Compare your answer</summary>

Even perfect matching gives at most 50/70, about 71%. A lower threshold can release filtered boxes but cannot create more queries.

</details>

<a name="generation"></a>

### Autoencoders, VAEs, GANs and diffusion

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · For discussion

**Choose one** · Read [Generative models](dl-generative.md) or watch [CS231n 13 · generative models I](https://www.youtube.com/watch?v=zbHXQRUNlH0&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=13) and [CS231n 14 · generative models II](https://www.youtube.com/watch?v=Edr4uZFh4EE&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=14).

**Done when you can** sketch each model and label the parts used to generate an image. Explain the risk of reconstructing unreadable details.

**Self-check** · Remove the encoder from a trained VAE and the discriminator from a trained GAN. Describe how to produce a sample from each and why an ordinary autoencoder differs.

<details>
<summary>Compare your answer</summary>

Draw a latent code from the prior and run the VAE decoder or the GAN generator. A plain autoencoder does not train its codes to follow that prior. A plausible digit can still be invented.

</details>

<a name="depth"></a>

### Relative and metric depth

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · For discussion

**Read** · [Depth maps](dl-3d.md).

**Optional** · [CS231n schedule · Lecture 15 on 3D vision](https://cs231n.stanford.edu/2025/schedule.html) and camera pose.

**Done when you can** explain which comparisons survive an unknown scale and use independent correspondences to check depth near an occlusion.

**Self-check** · A model predicts depths 2 and 6 in arbitrary units. The first point is 8 m away. State the assumption needed to infer 24 m for the second.

<details>
<summary>Compare your answer</summary>

Both predictions must share one multiplicative scale. A shift or arbitrary monotonic mapping can preserve order but change the ratio. Check a second measured point.

</details>

<a name="retrieval"></a>

### Vector search and retrieval-augmented generation

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · For discussion

**Use both** · Compare [exact and approximate search](dl-retrieval.md#exact-and-approximate-search) using [MRR](#ranking). Then trace the evidence in [RAG](dl-retrieval.md#rag).

**Optional** · [HNSW lab](../../readings/hnsw-lab.html).

**Done when you can** trace a query through embedding, index, reranking and generation. Separate quantization loss from retrieval and answer errors.

**Self-check** · Exact search ranks the supporting passage second. Approximate search ranks it eighth. Only five passages reach the model. Isolate the cause before changing the prompt.

<details>
<summary>Compare your answer</summary>

Inspect the final context. Replay exact top five with the same prompt, then supply the passage alone. Compare full-precision and quantized search on the same vectors to isolate compression effects.

</details>

<a name="deployment"></a>

### Adaptation, inference and handover

[Deep learning, open models and video](#stage-deep) · Mentor session 2 · [Before assignment 14](#labs-deep)

**Read** · [Fine-tuning, LoRA, quantization and inference](dl-deployment.md).

**Done when you can** select an adaptation method. Reproduce a checkpoint in a fresh process and compare service and notebook predictions.

**Self-check** · The notebook and service agree on decoded frames but disagree on labels. Locate the earliest mismatch before attributing it to quantization.

<details>
<summary>Compare your answer</summary>

Compare timestamps, preprocessed tensors, checkpoint and adapter versions, evaluation mode, logits, label order and thresholds in sequence. Replay identical tensors at both precisions.

</details>

<a name="chapters"></a>

## Chapter index

Use the [illustrated readings](../../readings/README.html) or look up a chapter by stage.

<details>
<summary>Browse all chapters by topic</summary>

## Development

[Development syllabus](../syllabi/development.md)

| Topic | Chapters |
| --- | --- |
| Workspace, Linux and GitLab | [Linux, Git, containers and Python foundations](development-foundations.md) |
| Python, modularity and data contracts | [Linux, Git, containers and Python foundations](development-foundations.md) · [NumPy, Pandas, data contracts and visual exploration](arrays-data.md) |
| Readable code and verification | [Writing good code](good-code.md) |
| Advanced Python and concurrency | [Types, decorators, concurrency and interactive experiments](python-tools.md) |
| HTTP and FastAPI | [HTTP, services and application boundaries](development-interfaces.md) |
| Agent workflows and evidence | [HTTP, services and application boundaries](development-interfaces.md) |

## Computer Vision

[Computer Vision syllabus](../syllabi/cv.md)

| Topic | Chapters |
| --- | --- |
| Images, convolution, correlation and filters | [Signals, filters, edges and Fourier analysis](cv-filtering.md) |
| Hough and Fourier | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Signals, filters, edges and Fourier analysis](cv-filtering.md) |
| Cameras, perspective and stereo | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md) |
| Corners, descriptors and robust matching | [Features, RANSAC, warping and optical flow](cv-matching-motion.md) |
| Warping and optical flow | [Features, RANSAC, warping and optical flow](cv-matching-motion.md) · [Signals, filters, edges and Fourier analysis](cv-filtering.md) |

## Machine Learning

[Machine Learning syllabus](../syllabi/ml.md)

| Topic | Chapters |
| --- | --- |
| Paradigms, estimation and linear models | [Learning paradigms, probability, estimation and linear models](ml-foundations.md) |
| Bias, validation and shift | [Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) |
| Evaluation across task types | [Classification, detection, regression, ranking and selective prediction](ml-metrics.md) |
| Generative classifiers, neighbors and SVM | [Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) |
| Trees and ensembles | [Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) |
| Unsupervised learning and visualization | [PCA, clustering, t-SNE and UMAP](ml-unsupervised.md) · [NumPy, Pandas, data contracts and visual exploration](arrays-data.md) |

## Deep Learning

[Deep Learning syllabus](../syllabi/deep.md)

| Topic | Chapters |
| --- | --- |
| Classification, loss and training | [Neural networks, backpropagation, optimization and reliable training](dl-training.md) · [Learning paradigms, probability, estimation and linear models](ml-foundations.md) |
| CNNs, training practice and architectures | [CNNs, receptive fields and efficient architecture families](dl-cnns.md) · [Neural networks, backpropagation, optimization and reliable training](dl-training.md) |
| Feature maps and transfer | [Feature maps: what the backbone keeps](dl-feature-maps.md) |
| Detection and segmentation survey | [Detection, segmentation, OCR and the retained paper families](dl-detection.md) |
| Sequences | [RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) |
| Transformers and ViT | [The Transformer: from translation to self-attention](dl-attention.md) · [Vision Transformers: from image patches to features](dl-vit.md) |
| Task heads on visual embeddings | [Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) |
| Architecture and training intuition | [Deep learning intuition: find the bottleneck](dl-intuition.md) |
| Self-supervision and embeddings | [Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) |
| Generative models and depth | [Autoencoders, VAEs, GANs and diffusion](dl-generative.md) · [Depth maps and optional camera pose](dl-3d.md) |
| Vision-language and retrieval | [CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md) · [Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md) |
| Adaptation, optimization and handover | [Transfer learning, LoRA, quantization, compilation and inference](dl-deployment.md) |

</details>

## Additional practice by topic

Try one change before opening the answer. Say what you expect, what you would measure and what would prove you wrong. If the example feels obvious, change the input again.

- Two files with the same number of rows produce too many detections. [Trace the join](../lessons/01-development.md).

- A correct crop lands in the wrong place. [Undo the coordinate changes](../lessons/02-classical-cv.md).

- The reader gets just as many plates right but needs more editing. [Compare the same plates](../lessons/03-metrics-ml.md).

- Loss fell but the new layer may have stayed frozen. [Follow one weight](../lessons/04-torch.md).

- A cloudy tile still contains a visible truck. [Price the skipped detection](../lessons/05-clouds.md).

- The camera saw an event the model missed. [Shift the sampling clock](../lessons/06-video.md).

- A crop reverses a search result. [Check which evidence changed](../lessons/07-open-models.md).

## Three extension readings

For a buffer that disappears during inference, follow [ownership in C++](development-cpp.md). For a limited annotation budget, try [choosing examples to label](ml-advanced-learning.md). For a missing observation, try [reasoning about possible routes](ml-probabilistic-survey.md).

Try the [offline playgrounds](../playgrounds/README.md) for code design, image
filters, decision boundaries and attention.

<!-- trainee-navigation -->
[← Previous — Practical work and exercise index](../training/EXERCISE_INDEX.md) · [Next → — Stage 0 · Set up your workspace](../../labs/research/00-installations.md)
<!-- /trainee-navigation -->
