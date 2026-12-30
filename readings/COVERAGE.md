# Coverage by syllabus topic

[Reading index](README.md) · [Individual scores and evidence](REVIEWS.md) · [Training index](../docs/TRAINING_INDEX.md)

The middle column points to scored readings and required course material. See [remaining materials and candidate scores](MISSING.md). The last column lists topics that still depend on course notes, exercises or videos. A reading on one part of a topic does not qualify the rest of it.

## Development

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Environment, Linux, Git and containers | [Visualizing Git](visual-git.html), [Linux exercise](research-shell.html), [GitLab exercise](research-git.html) | [Containers, devbox and Python environments](../docs/reading/development-foundations.md) |
| Python, modularity and data contracts | [NumPy](visual-numpy.md), [packaging](packaging-path.html) | [The rendering project](../docs/syllabi/development.md) |
| Readable code and verification | [Writing good code](writing-good-code.md) | [Team review practices](../docs/reading/good-code.md) |
| Advanced Python and concurrency | [Function decorators](../docs/reading/python-tools.md#decorators-and-descriptors), [async requests](../docs/reading/python-tools.md#two-requests) | [Typing and the timing decorator exercise](../docs/reading/python-tools.md) |
| Services, HTTP and integration | [FastAPI and model startup](fastapi-ml.html), [requests exercise](research-api.html#requests), [GitLab CI/CD for FastAPI](ci-deployment.md) | [CI/CD and service deployment](../docs/reading/development-interfaces.md) |
| Working with coding agents | [Dictionary](ai-coding-dictionary.md), [Matt Pocock skills](matt-pocock-skills.md) | [Team practice](../docs/reference/SKILLS_STAGE1.md) |

## Computer vision

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Images, correlation, convolution and filters | [Image basics](image-basics.md), [Vision tasks](vision-tasks.html), [image filtering](1-image-filters.md), [thresholding](thresholding.md), [Morphological filtering](morphological-filtering.html) | [Normalized correlation](../docs/reading/cv-filtering.md) |
| Hough and Fourier | [Lane detection](finding-lane-lines-on-the-road.md), [interactive Fourier guide](interactive-fourier.html), [MIT · Fourier analysis](mit-fourier.md), [Hough lines, intuitively](hough-lines.md) | FFT filtering stays optional |
| Cameras, perspective and stereo | [Cameras and two-view geometry](part1-basics-and-two-view-geometry.md), [reconstruction and estimation](part2-reconstruction-and-estimation.md) | [Practical epipolar checks](../docs/reading/cv-geometry.md) |
| Corners, descriptors and robust matching | [Matching and RANSAC](part2-reconstruction-and-estimation.md) | [Harris, SIFT, ambiguous matches and RANSAC](../docs/reading/cv-matching-motion.md) |
| Warping and optical flow | [Planar warps](part1-basics-and-two-view-geometry.md), [MIT · Optical flow estimation](mit-flow.md) | [Optical flow under parallax and occlusion](../docs/reading/cv-matching-motion.md) |

## Machine learning

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Paradigms, estimation and linear models | [ML tasks and datasets](ml-introduction.html), [scikit-learn](introducing-sklearn.md), [feature scaling](ml-scaling.md), [maximum likelihood](maximum-likelihood.md), [regression](linear-regression-examples.md), [logistic regression](logistic-regression.md) | [MAP and priors](../docs/reading/ml-foundations.md) |
| Bias, validation and shift | [Fairness and bias](fairness-course.html), [Model selection](hyperparameters-and-model-validation.md), [group splits](../docs/reading/ml-bias-validation.md#what-the-split-knows-about-the-deployment) | [Data bias and drift audits](../docs/reading/ml-bias-validation.md) |
| Evaluation across tasks | [Regression, loss and training](regression-course.html), [Gradient descent](gradient-descent.html), [Classification](metrics-classification.md), [detection](detection-metrics.md), [ranking and MRR](offline-evaluation.md) | [Regression metrics and calibration](../docs/reading/ml-metrics.md) |
| Generative classifiers, neighbors and SVM | [Naive Bayes](naive-bayes.md), [nearest neighbors](cs231n-classification.md), [SVM](support-vector-machines.md) | [Gaussian discriminants and kernel regression](../docs/reading/ml-generative-neighbors.md) |
| Trees and ensembles | [Forests](random-forests.md), [AdaBoost](ensemble-adaboost.md), [gradient boosting](ensemble-gradient-boosting.md) | [Boosting libraries, voting and stacking](../docs/reading/ml-trees-ensembles.md) |
| Unsupervised learning and visualization | [PCA](principal-component-analysis.md), [K-means](k-means.md), [HDBSCAN](ml-hdbscan.md), [UMAP](how-umap-works.md) | [Hierarchical and spectral clustering](../docs/reading/ml-unsupervised.md) |

## Deep learning

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Classification, loss and training | [Linear classifiers](cs231n-linear-classify.md), [backpropagation](cs231n-optimization-2.md) | [Training exercises](../docs/syllabi/deep.md) |
| CNNs, training and architectures | [Architecture decisions](architecture-choices.md), [Receptive fields](receptive-fields.md), [Convolutions](cs231n-convolutional-networks.md), [architecture families](uva-inception-resnet-densenet.md), [MIT · Convolutional neural networks](mit-cnn.md), [Masked convolutions and receptive fields](visual-receptive-field.html) | [Efficient model families](../docs/reading/dl-cnns.md) |
| Feature maps and transfer | [EfficientNet](image-classification-efficientnet-fine-tuning.md) | [Choosing a stride for small objects](../docs/reading/dl-feature-maps.md) |
| Interpreting predictions | [Grad-CAM](grad-cam.html), [testing attribution maps](cam-metrics.md) | Compare masking methods and diagnose changes in confidence. |
| Sequences | [Recurrent networks](lstm.html) | [Video-specific assumptions](../docs/reading/dl-sequences.md) |
| Transformers and ViT | [Translation and attention](illustrated-transformer.md), [Patch embeddings](dl-vit.md), [ViT representations](probing-vits.md) | [ViT course exercises](../docs/reading/dl-vit.md) |
| Task heads on visual embeddings | [Set prediction](../docs/reading/dl-detection-head.md) | [DETR set prediction and matching](../docs/reading/dl-detection-head.md) |
| Architecture and training intuition | [ResNet and detector tradeoffs](architecture-choices.md) | [Query limits and bottlenecks](../docs/reading/dl-intuition.md) |
| Detection and segmentation survey | [SSD and anchors](dl-ssd.md), [YOLO](yolo-version-1.md), [region-based CNNs](rcnn.md), [OCR alignment and decoding](sequence-modeling-with-ctc.md) | [Face embeddings and other detector families](../docs/reading/dl-detection.md) |
| Self-supervision and embeddings | [SimCLR](uva-simclr.md), [verification thresholds](face-verification.md) | [Triplet loss and DINO pretraining](../docs/reading/dl-self-supervision.md) |
| Generative models and depth | [diffusion](illustrated-stable-diffusion.md), [MIT · Learning 3D](mit-depth.md) | [GANs](../docs/reading/dl-generative.md) and [optional camera pose](../docs/reading/dl-3d.md) |
| Vision-language and retrieval | [RAG evaluation](../docs/reading/dl-retrieval.md), [HNSW Lab](hnsw-lab.html) | [Open-vocabulary localization](../docs/reading/dl-vision-language.md) and [ANN indexes](../docs/reading/dl-retrieval.md) |
| Adaptation, optimization and handover | [LoRA and compiler tracing](tinytorch-extensions.md), [INT8](int8-grid.md) | [Standalone inference and handover](../docs/reading/dl-deployment.md) |
