# Reading gaps and candidate scores

[Assigned readings](README.md) · [Syllabus coverage](COVERAGE.md) · [Review history](REVIEWS.md)

Packaging, deployment and face verification now have assigned offline readings. The scores are medians of three independent reviews. [Review results](REVIEWS.md) · [Individual evidence](source-reviews.json)

| Topic | Offline reading | Median | Originals |
|---|---|---:|---|
| Build and distribute a Python package | [Python Packaging Guide](packaging-path.html) | 91 | [Distribution files](https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-distribution-files-sdist-wheel.html) · [Create](https://www.pyopensci.org/python-package-guide/tutorials/create-python-package.html) · [Publish](https://www.pyopensci.org/python-package-guide/tutorials/publish-pypi.html) |
| From passing CI checks to a deployed service | [GitLab CI/CD for a FastAPI vision service](ci-deployment.md) | 90 | [First pipeline](https://docs.gitlab.com/ci/quick_start/) · [Architecture](https://docs.gitlab.com/ci/pipelines/pipeline_architectures/) · [FastAPI project](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/README.md) · [YAML](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/.gitlab-ci.yml) |
| Choose a face verification threshold | [Deep face recognition](face-verification.md) | 97 | [Krasser’s notebook](https://github.com/krasserm/face-recognition/blob/363e4ec0f700e74b2ea7abceba289390d29dd43f/face-recognition.ipynb) |

The packaging path was reviewed as a unit. The CI/CD score covers the GitLab tutorials and the FastAPI deployment example together. Krasser selects and reports the threshold on the same pairs, so the reported accuracy is a tuning result.

## Replacements still under review

The [January comparison list](../docs/decisions/reading-candidates.md#fourth-export) tracks SVM kernels, XGBoost and LightGBM, density clustering, supervised projection, a standalone CNN introduction, PyTorch fine-tuning and general RAG. All seven need a qualified panel. The [review desk](../docs/decisions/reading-review.html#handoff) keeps them separate from the assigned sources.

## Earlier candidates

| Topic | Candidate | Median | What is missing |
|---|---|---:|---|
| Building a distributable Python package | [PyPA · Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) | 79 | The steps work as a reference, but the visuals do not show how files become an installable package. |
| From a CI check to a deployed service | [The Turing Way · Continuous integration](https://book.the-turing-way.org/reproducible-research/ci/) | 66 | Stops at continuous integration. |
| From a CI check to a deployed service | [FastAPI · Deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/) | 85 | Covers deployment decisions without taking a passing build through release. |
| Choosing a face verification threshold | [FaceNet and triplet loss](https://medium.com/analytics-vidhya/introduction-to-facenet-a-unified-embedding-for-face-recognition-and-clustering-dbdac8e6f02) | Unscored | The text describes verification rates at a threshold. It does not walk through choosing one. Reviewers could not inspect the figures. |

The [environment guide](../docs/reading/development-foundations.md) covers dependencies and mounts, [deployment notes](../docs/reading/dl-deployment.md) cover runtime tradeoffs, and [triplet training](../docs/reading/dl-self-supervision.md) covers negative mining.

## Earlier gap closed

[Grad-CAM](grad-cam.html) (**93**, [original](https://keras.io/examples/vision/grad_cam/)) builds a heatmap. [May the best explanation win](cam-metrics.md) (**99**, [original notebook](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb)) tests whether it identifies important pixels and shows how masking can distort a score. Both are now assigned.

## Removed from the reading order

| Source | Median | Coverage after removal |
|---|---:|---|
| [Cross-validation with groups](https://inria.github.io/scikit-learn-mooc/python_scripts/cross_validation_grouping.html) | 91 | The visual sequence scored 7/10 against a minimum of 8. [The three-camera split](../docs/reading/ml-bias-validation.md#what-the-split-knows-about-the-deployment) shows the leakage and tests for shared cameras. |
| [Explainable AI cheat sheet and video](https://jalammar.github.io/explainable-ai/) | 61 | The short video introduction relies on an online player. The two offline attribution readings above cover the hands-on objective. |
| [Evaluating multimodal RAG](https://github.com/run-llama/llama_index/blob/84453fa82764fb8053e4ab9e32d68be486f1230d/docs/examples/evaluation/multi_modal/multi_modal_rag_evaluation.ipynb) | 87 | [Retrieval notes](../docs/reading/dl-retrieval.md#locating-the-source-of-a-retrieval-error) cover evaluation and failure analysis. Optional course exercise · [Trace a wrong answer from search to image to generator](retrieval-check.md). The original notebook remains excluded. |

## Instructor assignments below the selection criteria

These remain in the sequence by prior request. Their scores are shown separately from qualifying readings.

| Source | Median | Role and limitation |
|---|---:|---|
| [Plugging AI Models into Endpoints](https://blog.yanlincs.com/ai-system/ai-api-server/#plugging-ai-models-into-endpoints) | 86 | Connects the model endpoint to the offline requests exercise. The later sections rely more on prose. |
| [AI Coding Dictionary](https://github.com/mattpocock/dictionary-of-ai-coding/tree/8a56b8ae80dd184f83a958e898516bff52653633) | 57 | Defines the team’s coding vocabulary. It lacks a worked example from start to finish. |
| [Matt Pocock’s skills for coding agents](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194) | 64 | Documents the skills used in the lab. Few examples show the result of running a skill. |
| [Multiple View Geometry — Part 1: Basics and Two View Geometry](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf) | 86 | Establishes camera geometry for Part 2. The slides leave much of the numerical work to the reader. |
| [From fully connected layers to convolutions](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/why-conv.md) | 85 | Derives local weight sharing from a dense layer. The key reduction relies mostly on equations. |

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
