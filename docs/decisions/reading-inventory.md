# Reading inventory

The route follows first appearances in the chapter index. Repeated assignments stay in the syllabus. Companion numbers identify exercise lessons. The baseline counts describe what was available to build on in the original source, including illustrative and code fragments. They do not measure quality or imply that every original illustration was kept.

Each scored row received a content revision, rendered review and a second editorial pass. Open the score for the specific reconstruction, changes, failure cases and limits. The [integrated review](textbook-review.md) records test results and scope.

| Route | Reading | Prerequisites | Decision or computation | Baseline assets | Review |
|---|---|---|---|---|---|
| 1 | [Linux, Git, containers and Python foundations](../reading/development-foundations.html) | Shell paths and calls | Trace a missing input across working directories and mounts | 1 image | [86](dev-review.md) |
| 2 | [NumPy, Pandas, data contracts and visual exploration](../reading/arrays-data.html) | Indexing and arithmetic | Trace axes, broadcasting and frame identity | 1 image, 2 listings | [92](dev-review.md) |
| 3 | [Writing good code](../reading/good-code.html) | Readable functions and tests | Catch an inclusive crop bug at its consumer | 7 listings | [89](dev-review.md) |
| 4 | [Types, decorators, concurrency and interactive experiments](../reading/python-tools.html) | Function calls and return values | Predict timer placement and cache misses | 1 image | [89](dev-review.md) |
| 5 | [HTTP, SQL, services and application boundaries](../reading/development-interfaces.html) | Python exceptions and row identifiers | Recover one durable result after a retry | 1 image, 2 listings | [90](dev-review.md) |
| 6 | [Signals, filters, edges and Fourier analysis](../reading/cv-filtering.html) | Arrays and coordinates | Predict edge responses and aliasing | 1 image, 2 math blocks or spans, 2 listings | [88](cv-review.md) |
| 7 | [Hough voting, cameras, stereo and projective geometry](../reading/cv-geometry.html) | Edges and coordinates | Recover lines and justify point ordering | 1 image, 3 math blocks or spans | [90](cv-review.md) |
| 8 | [Features, RANSAC, warping, optical flow and tracking](../reading/cv-matching-motion.html) | Projective geometry | Reject a plausible but incorrect match | 1 image, 2 math blocks or spans | [90](cv-review.md) |
| 9 | [Learning paradigms, probability, estimation and linear models](../reading/ml-foundations.html) | Arithmetic and a slope reminder | Fit a predictor and diagnose overshoot | 2 images, 8 math blocks or spans | [89](ml-review.md) |
| 10 | [Bias, variance, dataset shift and trustworthy validation](../reading/ml-bias-validation.html) | Model fitting and sampling | Distinguish camera leakage from repeat-fit variance | 1 image, 1 math expression | [88](ml-review.md) |
| 11 | [Classification, detection, regression, ranking and selective prediction](../reading/ml-metrics.html) | Binary labels and counts | Recompute precision and recall after a threshold change | 1 image, 3 math blocks or spans, 2 listings | [91](ml-review.md) |
| 12 | [Naive Bayes, Gaussian discriminants, KNN and kernels](../reading/ml-generative-neighbors.html) | Probability and distances | Explain a prior or neighbor vote reversal | 1 image, 5 math blocks or spans | [89](ml-review.md) |
| 13 | [Trees, forests, AdaBoost, gradient boosting and model combination](../reading/ml-trees-ensembles.html) | Classification error | Trace how one stump changes the next vote | 1 image, 2 math blocks or spans | [94](ml-review.md) |
| 14 | [PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.html) | Vectors and distances | Distinguish variance, clusters and semantic labels | 1 image | [90](ml-review.md) |
| 15 | [Neural networks, backpropagation, optimization and reliable training](../reading/dl-training.html) | Losses and local slopes | Reconstruct a gradient and its stability limit | 1 image, 2 math blocks or spans, 2 listings | [89](deep-review.md) |
| 16 | [CNNs, receptive fields and efficient architecture families](../reading/dl-cnns.html) | Sliding filters | Compute span and spacing through a stack | 2 images, 3 math blocks or spans | [92](deep-review.md) |
| 17 | [Feature maps: what the backbone keeps](../reading/dl-feature-maps.html) | Convolution and indexing | Choose between grids and pooled vectors | 1 image, 1 listing | [89](deep-review.md) |
| 18 | [RNNs, LSTMs, temporal models and video understanding](../reading/dl-sequences.html) | Frame sampling | Distinguish reversed clips using state | 1 image | [86](deep-review.md) |
| 19 | [The Transformer: from translation to self-attention](../reading/dl-attention.html) | Vectors and recurrent state | Rebuild one masked row and the complete attention matrix | 2 images, 2 math blocks or spans, 2 listings | [93](deep-review.md) |
| 20 | [Vision Transformers: from image patches to features](../reading/dl-vit.html) | Self-attention | Predict patch-grid and pair counts | 1 image | [90](deep-review.md) |
| 21 | [Classification heads on CNN and Transformer embeddings](../reading/dl-classification-head.html) | Feature vectors and class labels | Diagnose a boundary with a bias term | 1 math expression, 1 listing | [86](deep-review.md) |
| 22 | [Detection heads: dense CNNs and DETR-style decoders](../reading/dl-detection-head.html) | Spatial features and box coordinates | Decode distances and compute a slot ceiling | 1 image | [90](deep-review.md) |
| 23 | [Segmentation heads: feature grids, skip connections and mask queries](../reading/dl-segmentation-head.html) | Pixel grids and overlap | Predict how a shift changes a thin mask | 2 images, 1 math expression | [91](deep-review.md) |
| 24 | [Deep learning intuition: find the bottleneck](../reading/dl-intuition.html) | Detection and matching | Separate missing positives from exhausted queries | Prose and links | [88](deep-review.md) |
| 25 | [Detection, segmentation, OCR and the retained paper families](../reading/dl-detection.html) | Detection heads and overlap | Compare suppression with joint assignment | 1 image | [92](deep-review.md) |
| 26 | [Self-supervision, contrastive learning, DINO and transferable embeddings](../reading/dl-self-supervision.html) | Distance and image crops | Identify harmful invariances | 2 images | [87](deep-review.md) |
| 27 | [Autoencoders, VAEs, GANs and diffusion](../reading/dl-generative.html) | Reconstruction error | Explain ambiguity and generator training signals | 1 image | [87](deep-review.md) |
| 28 | [Depth maps and optional camera pose](../reading/dl-3d.html) | Stereo correspondences | Bound range error from disparity | 1 image, 1 math expression | [90](deep-review.md) |
| 29 | [CLIP, VLMs, open-vocabulary detection and open-model use](../reading/dl-vision-language.html) | Embedding similarity | Test absent objects and spatial claims | 2 images | [87](deep-review.md) |
| 30 | [Vector search, quantization, RAG and retrieval evaluation](../reading/dl-retrieval.html) | Vector distances | Separate retrieval order from answer grounding | 1 image | [91](deep-review.md) |
| 31 | [Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.html) | Feature extraction and timing | Budget batch delay and device time separately | 1 image, 1 math expression | [92](deep-review.md) |
| Extension | [Archived edge route: C/C++, ownership, builds and binary networks](../reading/development-cpp.html) | C++ functions and arrays | Separate link errors, lifetime and packed sign arithmetic | 1 image | [85](dev-review.md) |
| Extension | [Retained advanced topics: learning setups, ranking and recommendation](../reading/ml-advanced-learning.html) | Labels and distance functions | Separate training objectives from ranking outcomes | 1 image | [85](ml-review.md) |
| Extension | [Retained survey: GLMs, Gaussian processes, graphical models and other learning](../reading/ml-probabilistic-survey.html) | Probability and conditioning | Track uncertainty through missing observations | Prose and links | [85](ml-review.md) |
| Lab 01 | [Development in a research monorepo](../lessons/01-development.md) | Python containers | Detect duplicate joins and mutation through a view | Prose and links | [85](dev-review.md) |
| Lab 02 | [Classical CV for plates and airborne imagery](../lessons/02-classical-cv.md) | Line geometry | Map a crop into the full image | Prose and links | [87](cv-review.md) |
| Lab 03 | [Evaluation and classical ML](../lessons/03-metrics-ml.md) | Classification and edit distance | Compare readers on the same observations | Prose and links | [89](ml-review.md) |
| Lab 04 | [Training and inference fundamentals](../lessons/04-torch.md) | Losses and arrays | Check accumulated gradients with finite differences | Prose and links | [87](dev-review.md) |
| Lab 05 | [Cloud segmentation as an operational decision](../lessons/05-clouds.md) | Pixel masks | Assess a missed target inside a cloud mask | Prose and links | [89](cv-review.md) |
| Lab 06 | [Video representations and consumer questions](../lessons/06-video.md) | Frame timestamps | Test sampling phase against a short event | Prose and links | [90](cv-review.md) |
| Lab 07 | [Embeddings, VLMs and open-vocabulary detection](../lessons/07-open-models.md) | Embeddings and boxes | Choose evidence for image, region and temporal queries | Prose and links | [89](dev-review.md) |

## Other HTML pages

* [chapter-index](../reading/chapter-index.html) — navigation, syllabus or source register
* [cv](../reading/cv.html) — navigation, syllabus or source register
* [deep](../reading/deep.html) — navigation, syllabus or source register
* [development](../reading/development.html) — navigation, syllabus or source register
* [index](../reading/index.html) — navigation, syllabus or source register
* [legacy-boids](../reading/legacy-boids.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-developer-reading](../reading/legacy-developer-reading.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-dl](../reading/legacy-dl.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-hundred-page-topics](../reading/legacy-hundred-page-topics.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-metrics](../reading/legacy-metrics.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-ml-additional](../reading/legacy-ml-additional.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-ml-program](../reading/legacy-ml-program.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-ml-topics](../reading/legacy-ml-topics.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-ml](../reading/legacy-ml.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-outline](../reading/legacy-outline.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-python](../reading/legacy-python.html) — historical handout retained in full, superseded by the current syllabus
* [legacy-shape-rendering](../reading/legacy-shape-rendering.html) — historical handout retained in full, superseded by the current syllabus
* [ml](../reading/ml.html) — navigation, syllabus or source register
* [sources](../reading/sources.html) — navigation, syllabus or source register
