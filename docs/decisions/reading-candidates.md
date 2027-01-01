# Next reading comparisons

Start with [Astra’s course review](reading-review.html#course) for the proposed order and all 100 recommendations. The [curriculum review](curriculum-review.md) explains timing, coverage gaps and claims to check. A filled recommendation stays a draft until you confirm it.

After human selection, follow the [offline publishing guide](offline-reading-wiki.md).

Open the [review desk](reading-review.html) in a browser from your checkout. Use **Export mine** to share your decisions. **Compare or restore → Compare a file** displays a second review without replacing yours. Keep exports outside Git. For supporting evidence see the [initial screen](terra-screen.md), [16 closer inspections](terra-depth.md) and [29 section recommendations](terra-scope.md).

The course owner reviewed the first four leads on 2026-12-29. These decisions guide scope. Keep candidates outside the [assigned sequence](../../readings/README.md) pending [blind review](../../.agents/skills/review-readings/SKILL.md) and offline checks. A useful reference can remain a reference when a different reading teaches the research decision.

| Decision to test | Incumbent | Candidate and scope | Fresh case for the human reader |
|---|---|---|---|
| Choose a local threshold | [OpenCV](../../readings/thresholding.html) | [HIPR2 adaptive thresholding](https://homepages.inf.ed.ac.uk/rbf/HIPR2/adpthrsh.htm), neighborhood choice and worked images | Predict the failure when the window fits entirely inside a thick stroke. Which window change would you try? |
| Explain which neighbors move | [Feature scaling](../../readings/ml-scaling.html) | [Data Science, chapter 5](https://datasciencebook.ca/classification1.html), Euclidean distances and scaling | Convert one feature to different units. Compare that with adding a noisy sensor. What would you measure on held-out examples? |
| Separate duplicate detections from localization errors | [Toolkit](../../readings/detection-metrics.html) and [truck example](../reading/ml-metrics.html#detection-and-segmentation) | [TIDE](https://dbolya.com/tide/paper.pdf), error definitions and illustrated cases | Two boxes cover one target. Change the IoU cutoff, then remove a duplicate. Which change affects AP and why? Keep the PR calculation in the core. |
| Separate failed visual retrieval from unsupported generation | [Retrieval exercise](../../readings/retrieval-check.md) | [ColPali](https://huggingface.co/blog/manu/colpali), visual document retrieval and evaluation only | Rank the correct page, then swap the image supplied to the generator. Explain why MRR stays fixed. The generation diagnosis still needs separate coverage. |

## Fourth export

On 1 January 2027 Nir returned 94 entries. The desk counts 93 complete forms and one explicit request for a new CNN reading. A complete form may still request a replacement. Ron can open the [handoff](reading-review.html#handoff) without importing any personal file. The six blank entries are 3, 51, 94–96 and 100. Review 51 alongside 50. Nir’s feedback appears separately from the editable draft. Keep each reviewer’s answers on their own computer.

The seven comparisons below are **unscored proposals**. Open the [offline worked examples](reading-previews.html) for context. The external articles need a network connection. For each publication the digest identifies the HTML response inspected on 1 January. It does not cover dynamically loaded assets. Freeze a rendered copy, figures and interactions before scoring. If the response changes, inspect and pin it again. Use the [blind panel](../../.agents/skills/review-readings/SKILL.md) for each scope and its incumbent. Record a winner only after the [registered reviewers](reading-reviewers.md) pass calibration and the panel meets the [selection rules](illustrated-reading.md#selection-after-all-reviews-arrive). A local exercise cannot improve an upstream score.

| ID | First candidate to inspect | Scope | Question | Response SHA-256 |
|---|---|---|---|---|
| 38 | [Anna-Lena Popkes · Support vector machines](https://alpopkes.com/posts/machine_learning/support_vector_machines/) | Read sections 2–3 on the margin, then 6 and 8 on the dual and kernels. Skip the implementation. | Can you compute the polynomial kernel two ways and explain why they agree? | `ede1cf20083c2fb3b0e7ba2212a5126fd3c098afc9385eb6bae72581e391476a` |
| 46 | [Bangda Sun · Practical comparison of XGBoost and LightGBM](https://bangdasun.github.io/2019/03/21/38-practical-comparison-xgboost-lightgbm/#2-Common-Tricks) | Read sections 2.1–2.3 after the residual example. Compare growth order, split bins and missing values. Check current options in the linked references. | With one split left, which leaf grows first? Can the same library do both? | `498fb15155f838da7da9889b56d987e7b146dd8fa98ec642260304eb9bb16c55` |
| 50 | [Sebastian Raschka · Linear Discriminant Analysis](https://sebastianraschka.com/Articles/2014_python_lda.html) | Read the comparison with PCA and the class-separation figures. Use the combined preview for the importance-weighted example. | Which projection reconstructs the data better, and which preserves the label? | `78905ae10e31e55337b3242d8be69c8c5919807c299c14f3e1acf9a79a862f18` |
| 49 | [Alessio Borgi · DBSCAN](https://alessioborgi.github.io/blog/basics/dbscan/) | Start at Core, border and noise. Work through the one-dimensional example and stop at varying density. Then use the existing HDBSCAN plots. | Can one radius keep the sparse group intact without joining two dense groups? | `f20901638de0a04b497d5a9a043dc776e16a3232c78c2f7771c8d9889b5ed1fb` |
| 65 | [Standard Deviations · How CNNs work](https://t-redactyl.io/posts/2024-08-10-how-do-cnns-work/) | Start with the image and filter figures and follow one response through pooling. The code is optional. No prior Waldo lesson is needed. | Can you locate the response after moving the edge and predict what stride 2 will miss? | `2b8df0805e3affca16eac5d110f8eba477d2b25e44159ed9c56cfdde33604454` |
| 75 | [PyTorch · Transfer learning for computer vision](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html#finetuning-the-convnet) | Compare Finetuning the ConvNet with ConvNet as fixed feature extractor. Check which parameters the optimizer receives. | Would you freeze the same layers with 50 similar images and with 5,000 images from a new sensor? | `009c1f48597572e48158f55705aa453ee4fcd38f83a363430afab008e3b79eae` |
| 98 | [Sagar Trivedi · RAG visual field guide](https://sagartrivedi.dev/learn-rag/#s4) | Follow A chunk, A query, A prompt and A pipeline. Start with text retrieval. Use the failure table before comparing visual retrieval systems. | When a citation is wrong, did the fact disappear from search, the prompt or the answer? | `fe5896b1166edf42fb28da5401a1064fe4d9a0086da81f3c4ea3edcf33b18c37` |

For 38, check the margin width using the norm of the weight vector. For 46, check current growth options in the [XGBoost parameters](https://xgboost.readthedocs.io/en/stable/parameter.html) and [LightGBM features](https://lightgbm.readthedocs.io/en/latest/Features.html). For 50, the local weighting example extends the article. For 65, try the static filter figures before the script-dependent simulator. For 98, judge the general introduction separately from the visual retrieval extension. Keep the earlier DETR and video comparisons scoped to their own tasks.

## Third export

On 1 January 2027 Nir confirmed 32 of the 100 desk entries. The previous 19 decisions stand. He added 12 decisions and closed the asyncio request. The desk keeps the original IDs so both reviewers can compare independent exports.

- **7** closes the replacement request with [Two requests](../reading/python-tools.html#two-requests). The local example runs without a server. Compare sequential waits and a failed task before returning to the service.
- **20, 21 and 30** stay intact. Hough lines and gradient descent are core. [Lane finding](../../readings/finding-lane-lines-on-the-road.html) is optional.
- **23 and 24** connect [Part 2](../../readings/part2-reconstruction-and-estimation.html#check-a-stitch) with independent road and roof checks, a repeated window and an occlusion. The [flow chapter](../../readings/visionbook/optical_flow.html#the-aperture-problem) keeps the barber pole above the next heading. Check the image position as well as successful decoding.
- **25, 27, 29, 31 and 32** add short routes through the full readings. Keep the polynomial fit and penalty comparison in the [core notes](../reading/ml-foundations.html#fit-a-line-to-apartment-prices). Use the plots on demand.
- **26** adds [Split by sequence](../../readings/introducing-sklearn.html#split-by-sequence). The held-out clip is C. A fresh process computes [8, 19] from the reordered track and predicts moving, matching the in-memory model. A renamed field fails input validation. These toy rows test the pipeline only.
- **33** corrects the [penguin boundary](../../readings/logistic-regression.html) and includes the [original data](../../readings/data/penguins_classification.csv). Replaying the split yields 1.000 test accuracy. At length 45 mm the fitted boundary gives depth 18.68 mm, at the color change. Both probabilities are 0.5 at the unrounded point.

On the first pass through the figures, the penguin color change was visible near (45, 19), but the axes alone could not tell us how to use standardized weights. The second pass supplies the inverse transform. The barber pole decoded successfully even when it covered the next paragraph. The [browser check](../../tools/check_reading_wiki.py) now compares the image bottom with the next heading at three widths.

## Second export

On 30 December Nir returned 20 entries, including the same seven decisions as before. Nineteen were complete. Reading 7 requested a replacement, resolved in the [third export](#third-export). Keep the JSON private and use the original desk IDs even when the sequence changes.

- **2, 4, 5 and 13** now have guided stops for indexing, offsets, the parser and pixel coordinates. The other sections remain available.
- **6 and 7** left the sequence. Keep the [timer and cache](../reading/python-tools.md#decorators-and-descriptors). The [two-request exercise](../reading/python-tools.html#two-requests) became the selected source on 1 January. The two historical copies remain accessible from the desk. Their original panel scores apply only to those copies.
- **8** now opens with a [short uv guide](../../readings/packaging-path.html). All three original chapters remain expandable. **9 and 10** connect the endpoint, startup and pipeline examples to the [manual deployment](../../labs/research/01b-sam2-service.md).
- **14** shows [thirteen tasks](../../readings/vision-tasks.html) and the input. Two eye markers convey sparse samples of the flow. In the registration view the arrows reverse. The relative depth colors alone cannot tell a viewer that the distances are hypothetical, so the figure and caption label them explicitly.
- **16, 17 and 19** now point to the phase figures, optional spike exercise and plate gap example. Preserve the full explanations and figures.

### Async candidates for decision 7

Start with the [local timeline](../reading/python-tools.html#two-requests). Compare [FastAPI’s illustrated example](https://fastapi.tiangolo.com/async/#concurrent-burgers) for the intuition and [Q-Hung’s tutorial](https://butchiso.com/en/blog/2026-03-27-asyncio-in-python/) from Coroutine through TaskGroup for syntax. Use [Python’s reference](https://docs.python.org/3.11/library/asyncio-task.html#task-groups) to check failure semantics. Ask what happens to B if A raises before B finishes. These external leads are unscored. The [reviewer register](reading-reviewers.md) has no approved panel yet.

## Nir’s first exported decisions

These seven core choices supersede the earlier comparisons below. Scores still describe the original sources. No new panel score was assigned.

| Reading | Choice and scope |
|---|---|
| 1 | Start with [Learn Git Branching](../../readings/learn-git/index.html). Retain the D3 sandbox as extra practice. |
| 11 | Keep the [dictionary](../../readings/ai-coding-dictionary.html) and trace one tool result across two calls. |
| 12 | Keep [Pocock’s skills](../../readings/matt-pocock-skills.html) as a short team-guided exercise. Check current recommendations online when possible. |
| 15 | Keep the full [filtering lesson](../../readings/1-image-filters.html) in order. Make Python optional and show the numerical results alongside the figures. |
| 18 | Keep [OpenCV thresholding](../../readings/thresholding.html) unchanged. |
| 22 | Keep the [geometry foundation](../../readings/part1-basics-and-two-view-geometry.html) and carry the same camera rig into [reconstruction](../../readings/part2-reconstruction-and-estimation.html). The second part has no separate vote. |
| 28 | Keep the [scikit-learn plots](../../readings/ml-scaling.html) and explain distances before any implementation. |

### Check after the first revision

The first draft hid the original lessons inside collapsed references. Nir approved the short scaling example and requested the full filtering and geometry readings. Keep new explanations beside the relevant figures. In offline Chromium, all 32 filtering figures and 35 and 21 geometry figures appeared in their original order. The filtering plots trace smoothing through edge detection and denoising. The geometry drawings show the rays but cannot alone explain the effect of a one-pixel error. The embedded control now accompanies triangulation and gives 4.36 m and 16 m for the two worked examples.

## Earlier human comparisons

- **Thresholding.** Keep HIPR2 for the concept. Ask the reader to predict what happens to a thick stroke before changing the neighborhood. Keep the OpenCV examples for practice.
- **Feature scaling.** Strong explanation, long chapter. Start with section 5.7.1, Centering and scaling. Use the earlier distance example only if the reader needs a refresher. End when they can predict which neighbors change after switching units.
- **Detection metrics.** Keep TIDE as a reference. For a short first pass use [Figure 1 and its definitions on page 5](https://dbolya.com/tide/paper.pdf#page=5). Ask which box is a duplicate and which is misplaced. Then work the [truck example](../reading/ml-metrics.html#detection-and-segmentation) and explain why the PR curve changes. Leave the full error attribution method optional.
- **Multimodal retrieval.** Retire ColPali as the primary overview for this cohort. The reviewer needs a current comparison of retrieval pipelines. For the next review try [ViDoRe V3 pipeline comparisons](https://huggingface.co/blog/antoineedy/vidore-v3-pipeline-framework-and-leaderboard), sections 1–3 and 7, alongside the [ACL 2026 evaluation paper](https://aclanthology.org/2026.acl-long.755/). Ask when page images help over extracted text and how to tell whether a bad answer came from retrieval. Check the generation step separately. Neither source has human approval yet.

For fast-changing topics record the date of the comparison and which decision newer evidence could change. Keep this editorial check separate from the global teaching score. For a long but strong source, test a bounded section against the same goal before shortening it.

## Review order

1. Reconcile the [coverage map](../../readings/COVERAGE.md) with [recorded gaps](../../readings/MISSING.md). Track a learning decision for each assignment, including cases where the notes already cover it.
2. Compare incumbent and candidate against the same decision. Record blocked or rejected sources and unresolved gaps. After the gaps have qualified material, run human review in diverse sets of three and record the reader's reasoning.
3. Verify offline conversions with networking disabled. Check fonts, math, diagrams, controls, datasets and dependencies. Preserve source attribution and separate optional links from required assets.
4. Connect each approved reading to its prerequisite, purpose and next exercise. Walk the full path from [Start here](../training/START_HERE.md), check sequencing and workload, and reopen any gap the walkthrough exposes.

## Alternatives after the [Terra screen](terra-screen.md)

Compare the suggested section against the current lesson on the same new case. These leads await independent reviews. Start with the first three because they address a misleading explanation or a gap in experimental design.

| Item | Candidate section | Decision for the trainee |
|---|---|---|
| 44 | [Cornell on bagging and forests](https://www.cs.cornell.edu/courses/cs4780/2017sp/lectures/lecturenote18.html) and [implementation reference](https://scikit-learn.org/stable/modules/ensemble.html#forest) | When a dominant predictor wins every split, how might feature sampling change agreement between trees? |
| 35 | [Cross-validation split diagrams](https://scikit-learn.org/stable/auto_examples/model_selection/plot_cv_indices.html) and [learning curves](https://scikit-learn.org/stable/auto_examples/model_selection/plot_learning_curve.html) | With ten photos per person, choose a split for unseen people before deciding whether more photos would help. |
| 48 | [Vector quantization](https://scikit-learn.org/stable/auto_examples/cluster/plot_face_compress.html), compare reconstructions only | Which details disappear first? Calculate the storage needed for indices and the palette separately. |
| 22–23 | [Stereo matching](../../readings/visionbook/3d_scene_understanding_stereo.html#stereo-matching) in the local MIT chapter | On a repeated pattern, can two matches satisfy the same epipolar constraint? Check a separate point and an occlusion. |
| 33 | [Multiclass boundaries](https://scikit-learn.org/stable/auto_examples/linear_model/plot_logistic_multinomial.html), extension after the corrected binary derivation | Which regions change when one-vs-rest replaces multinomial training? |
| 42 | [Pruning curves](https://scikit-learn.org/stable/auto_examples/tree/plot_cost_complexity_pruning.html) | Choose a smaller tree using validation data. Reserve a fresh test set for the final estimate. |
| 88 | [Threshold tuning](https://nayandas69.github.io/faceverify/tutorials/threshold-tuning.html), tool-specific reference | Which error becomes more frequent when you tighten the acceptance rule? |
| 93 | [HNSW simulator](https://jaskamalkainth.github.io/blog_posts/experiments/hnsw-simul/) | Keep the graph fixed and change search width. Compare recall and distance counts with the local lab. |

## Gaps after the [29 scope reviews](terra-scope.md)

The [coverage map](../../readings/COVERAGE.md) includes course-only work. The [gap log](../../readings/MISSING.md) already assigns packaging, CI/CD and face verification. Keep team-specific labs in place. These leads target decisions where a separate illustration could help. They are unscored and have no offline verification yet.

| Decision | Bounded comparison | What a learner should infer |
|---|---|---|
| Diagnose a wrong visual answer | [ViDoRe v3 pipeline comparisons](https://huggingface.co/blog/antoineedy/vidore-v3-pipeline-framework-and-leaderboard), then [Loud and Clear, Figure 1](https://arxiv.org/html/2610.21318v1) and the poster example only | Freeze the retrieved page and rank. Compare a downsampled image with a readable crop. MRR stays fixed even if the answer changes. Check whether the crop omitted context before blaming generation. The second source is a research preprint. |
| Find a template under changed lighting | [Boston University slides 5–14](https://www.cs.bu.edu/fac/betke/cs585/open/2024-cs585-template-matching-ncc-pyramids-Jan30.pdf#page=5) | Add a constant brightness offset without clipping. Squared differences change while mean-centered normalized correlation stays fixed for nonconstant patches. |
| Reject a stereo match | [Princeton stereo lecture](https://www.cs.princeton.edu/courses/archive/fall16/cos429/notes/cos429_f16_lecture14_3d_stereo.pdf#page=11), occlusion and matching examples alongside 22–23 | A repeated window can lie on the correct line. An occluded window may have no counterpart. Check an independent point and left–right consistency. |
| Distinguish outliers from drift | [Evidently, drift versus outliers](https://www.evidentlyai.com/ml-in-production/data-drift), conceptual examples only | A change in the share of night images can shift the distribution without any individually unusual image. Check labeled performance by slice. |
| Interpret classifier confidence | [Reliability diagrams and histograms](https://scikit-learn.org/stable/modules/calibration.html#calibration-curves) | For a bin averaging 0.8 with 60 positives out of 100, identify overconfidence and check bin support. |
| Choose a Gaussian classifier | [LDA and QDA ellipsoids](https://scikit-learn.org/stable/auto_examples/classification/plot_lda_qda.html), compare boundaries only | Unequal covariances can justify a quadratic boundary. Check held-out error before adding flexibility. |
| Avoid leakage in stacking | [Stacking predictors](https://scikit-learn.org/stable/auto_examples/ensemble/plot_stack_predictors.html), estimator diagram and final comparison | Trace one training row. Its prediction for the second stage must come from a fit that excluded it. The diagram alone cannot verify the split. |
| Choose a clustering assumption | [Clustering comparison grid](https://scikit-learn.org/stable/auto_examples/cluster/plot_cluster_comparison.html), rings and moons only | Compare spectral clustering and hierarchical linkage with K-means. Change neighborhood connectivity before trusting a partition. |
| Explain one-to-one detection matching | [DETR matching](https://tursunboev.com/posts/2023-04-20-hungarian-matching-detr/), cost matrix through the two-target example | For costs [[1,2],[2,9]], greedy costs 10 while the crossed assignment costs 4. Contrast this training assignment with evaluation matching in 84. |
| Choose informative negatives | [Triplet mining](https://omoindrot.github.io/triplet-loss), distance diagram and definitions only, before the TensorFlow implementation | At positive distance 0.4 and margin 0.2, a negative at 0.5 is semi-hard and contributes 0.1. Keep mining separate from verification in 88. |
| Localize an unseen category | [Text and image queries](https://huggingface.co/docs/transformers/tasks/zero_shot_object_detection), illustrated outputs only | Hold the image fixed and change the query. Check the box against a labeled region. A good image-level match alone cannot demonstrate localization. This is a code-heavy reference. |
| Diagnose upsampling artifacts | [Distill, uneven overlap](https://distill.pub/2016/deconv-checkerboard/), first diagrams and resize-convolution comparison | With stride 2 and kernel width 3, adjacent interior outputs receive different numbers of contributions. Compare with resizing before convolution. |

## Human review before integration

Open the [decision sheet](reading-review.html) locally. Decide whether the team needs each topic, then choose a source and record any edits. Export one file per reviewer. Preliminary comments do not count as signed decisions.

- **RAG.** The course owner wants a general explanation first. Try [Pinecone](https://www.pinecone.io/learn/retrieval-augmented-generation/) or [AWS](https://aws.amazon.com/what-is/retrieval-augmented-generation/). Loud and Clear is too specialized for that role. Its citation count was not verified.
- **DETR.** The matching article is concise and useful immediately after DETR. Keep the object detection introduction separate.
- **Transposed convolution.** The owner liked Distill but may skip the topic. Evaluate [BasicVSR](https://ckkelvinchan.github.io/projects/BasicVSR/) separately for the team's interest in video super-resolution. Look for details supported by neighboring frames and temporal inconsistencies.

## Offline rendering checks

Compared with the original PR at `a5b40e8`, 84 of the 96 assignments have identical text tokens outside scripts and styles, and the same counts of figures, math, tables, headings and controls. This comparison covers the stored HTML. Use [the browser checks](offline-reading-wiki.md#test-the-release) for the live controls.

- The Git, dictionary, skills, filtering, geometry and scaling edits follow the decisions above. Nine notebook outputs in filtering were widget representations, object display strings or an estimator echo. The numerical examples and plots remain visible. The longer skill instructions are an [archived reference](../../readings/wiki/references/skills-snapshot.html).
- The introduction to machine learning, attention, Transformer and diffusion readings replace five network players with optional links and local activities. A sixth player was in an extra explainability page. The HNSW simulation displays the replay speed in steps per frame.
- On an illustrations-only pass, the wine plots showed a change of neighbors but could not tell the reader which statistics to reuse. The worked example explains why to fit on training data. The PCA notebook's parameter table now opens help for the selected setting. Follow [n_components](../../readings/wiki/references/pca.html#param-n_components) to check the default, then compare the fitted estimator returned by `fit` with the projected samples returned by `transform`.
- In the [metrics guide](../../readings/detection-metrics.html#a-practical-example), all 17 original contents links now reach a heading. In the [Fourier chapter](../../readings/visionbook/image_processing_fourier.html), margin captions follow their figures at narrow widths. Use the book link above the title to search the full text.
