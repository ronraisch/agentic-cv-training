# Reading gaps and candidate scores

[Assigned readings](README.md) · [Syllabus coverage](COVERAGE.md) · [Review history](REVIEWS.md)

Four topics from the previous list still lack a full explanation. A topic counts as covered when an existing chapter teaches it, even if that chapter is outside the assigned sequence. The audit below records where to find the material. It does not add readings to the syllabus.

| Remaining gap | Candidate and three-reviewer median | Review status |
|---|---|---|
| Building a distributable Python package | [PyPA · Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) **76** | Below 88 |
| From a CI check to a deployed service | [The Turing Way · Continuous integration](https://book.the-turing-way.org/reproducible-research/ci/) **56** | Below 88 |
| From a CI check to a deployed service | [FastAPI · Deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/) **77** | Below 88 |
| Face verification and choosing a match threshold | [FaceNet and triplet loss](https://medium.com/analytics-vidhya/introduction-to-facenet-a-unified-embedding-for-face-recognition-and-clustering-dbdac8e6f02) — | Full article unavailable |
| Measuring attribution quality beyond inspecting a heatmap | [May the best explanation win](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb) **85** | Below 88 |

The [environment guide](../docs/reading/development-foundations.md) explains dependencies and mounts. [Deployment notes](../docs/reading/dl-deployment.md) cover runtime tradeoffs. Neither walks through publishing a package or moving from CI to a deployed service. [Triplet training](../docs/reading/dl-self-supervision.md) covers negative mining, and [Grad-CAM](grad-cam.html) builds a heatmap. The remaining questions concern verification thresholds and quantitative explanations.

## Coverage found during the audit

Links here are evidence of coverage. Some point to archived examples, exercises or chapters in the full MIT book.

| Previously flagged topics | Existing material |
|---|---|
| Linux commands, OpenShift, virtual environments and containers | [Shell exercise](research-shell.html), [workspace setup](../labs/research/00-installations.md), [environments and mounts](../docs/reading/development-foundations.md), [offline setup](../docs/setup/OFFLINE_SETUP.md) |
| Implementation review, testing and defensive programming | [Review through the caller and saved output](writing-good-code.md), [defensive programming](10-defensive.md) |
| Type hints and decorators | [Python tools](../docs/reading/python-tools.md), [typing examples](../docs/reading/legacy-python.md) |
| Array shapes, indexing and numerical analysis | [NumPy](visual-numpy.html), [broadcasting](computation-on-arrays-broadcasting.md) |
| HTTP, FastAPI, requests and SQLite | [Model endpoint and database](fastapi-ml.html), [local client exercise](research-api.html#requests) |
| Normalized cross-correlation | [MIT linear image filtering](visionbook/linear_image_filtering.html) |
| Keypoints, descriptors, matching and optical flow | [Harris and SIFT](../docs/reading/cv-matching-motion.md), [RANSAC](part2-reconstruction-and-estimation.md), [optical flow](mit-flow.md) |
| Numerical pipelines and drift | [Pipeline example](02-numerical-pipeline-introduction.md), [distribution shift](environment-and-distribution-shift.md) |
| Probability calibration, error metrics and detection metrics | [Reliability diagrams, Brier score and matching](../docs/reading/ml-metrics.md), [detection metrics](detection-metrics.md) |
| Discriminants and nonlinear regression | [Gaussian classifiers and kernel regression](../docs/reading/ml-generative-neighbors.md) |
| Boosting, voting and stacking | [Ensemble decisions and out-of-fold predictions](../docs/reading/ml-trees-ensembles.md) |
| Hierarchical and spectral clustering | [Clustering assumptions](../docs/reading/ml-unsupervised.md) |
| GANs, autoencoders and VAEs | [Generative models](../docs/reading/dl-generative.md), [CS231n](cs231n-generative-models.md) |
| Efficient blocks, channel mixing and stride | [Architecture tradeoffs](architecture-choices.md), [small objects and feature maps](../docs/reading/dl-feature-maps.md) |
| LSTM gates, video and temporal convolution | [Sequence models](../docs/reading/dl-sequences.md), [LSTM](lstm.html), [temporal convolutions](temporal-convolutional-networks.html) |
| DETR matching, RetinaNet, FPN and focal loss | [Detection heads](../docs/reading/dl-detection-head.md), [RetinaNet](retinanet-focal-loss.html), [feature fusion](architecture-choices.md) |
| YOLO fine-tuning and Mask2Former | [Transfer learning](yolov5-transfer-learning-dogs-cats.md), [Mask2Former inference](tutorial-inference-with-mask2former.html) |
| DINO, DINOv2 patch features, triplets and negative mining | [Self-supervision](../docs/reading/dl-self-supervision.md), [DINOv2 patch classifier](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md) |
| Open-vocabulary localization, CLIP and text–image search | [Vision-language models](../docs/reading/dl-vision-language.md), [retrieval](../docs/reading/dl-retrieval.md) |
| Latency, model size and deployment | [Timing, memory, quantization and replay](../docs/reading/dl-deployment.md) |
