# Coverage by syllabus topic

[Reading index](README.md) · [Individual scores and evidence](REVIEWS.md) · [Training index](../docs/TRAINING_INDEX.md)

The middle column points to scored readings and required course material. See [remaining materials and candidate scores](MISSING.md). The last column lists topics that still depend on course notes, exercises or videos. A reading on one part of a topic does not qualify the rest of it.

## Development

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Environment, Linux, Git and containers | [Shell](02-filedir.md), [Git](cs50-web-2020-1.md) | [Containers, devbox and Python environments](../docs/reading/development-foundations.md) |
| Python, modularity and data contracts | [NumPy](02-numpy.md), [defensive programming](10-defensive.md) | [Packaging and the rendering project](../docs/syllabi/development.md) |
| Readable code and verification | [Build a dependency graph](contingent.md), [test invariants](10-defensive.md) | [Team review practices](../docs/reading/good-code.md) |
| Advanced Python and concurrency | [Function decorators](contingent.md), [async crawler](crawler.md) | [Typing and the timing decorator exercise](../docs/reading/python-tools.md) |
| Services, HTTP, SQL and integration | [Web server](web-server.md), [Django](cs50-web-2020-3.md), [SQL relations](cs50-sql-1.md) | [CI/CD and service deployment](../docs/reading/development-interfaces.md) |
| Working with coding agents | [Dictionary](ai-coding-dictionary.md), [Matt Pocock skills](matt-pocock-skills.md) | [Team practice](../docs/reference/SKILLS_STAGE1.md) |

## Computer vision

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Images, correlation, convolution and filters | [Image basics](image-basics.md), [image filtering](1-image-filters.md), [lane detection](finding-lane-lines-on-the-road.md) | [Normalized correlation and morphology](../docs/reading/cv-filtering.md) |
| Hough and Fourier | [Hough voting](houghlines.md), [Fourier transforms](fourier-transform.md) | FFT filtering stays optional |
| Cameras, perspective and stereo | [Homography](homography.md), [stereo measurements](3d-measurements-stereo-vision.md) | [Practical epipolar checks](../docs/reading/cv-geometry.md) |
| Corners, descriptors and robust matching | No qualifying full treatment | [Harris, SIFT, ambiguous matches and RANSAC](../docs/reading/cv-matching-motion.md) |
| Warping, pyramids, flow and tracking | [Homography](homography.md), [optical flow](optical-flow.md) | [Pyramids, tracking and independent checks under parallax and occlusion](../docs/reading/cv-matching-motion.md) |

## Machine learning

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Paradigms, estimation and linear models | [Datasets and paradigms primer](ml-datasets-and-paradigms.md), [regression](linear-regression-examples.md), [logistic regression](logistic-regression.md) | [MLE and MAP](../docs/reading/ml-foundations.md) |
| Bias, validation and shift | [Model selection](hyperparameters-and-model-validation.md), [groups](cross-validation-grouping.md) | [Data bias and drift audits](../docs/reading/ml-bias-validation.md) |
| Evaluation across tasks | [Classification](metrics-classification.md), [detection](detection-metrics.md), [ranking and MRR](offline-evaluation.md) | [Regression metrics and calibration](../docs/reading/ml-metrics.md) |
| Generative classifiers, neighbors and SVM | [Naive Bayes](naive-bayes.md), [nearest neighbors](cs231n-classification.md), [SVM](support-vector-machines.md) | [Gaussian discriminants and kernel regression](../docs/reading/ml-generative-neighbors.md) |
| Trees and ensembles | [Forests](random-forests.md), [AdaBoost](ensemble-adaboost.md), [gradient boosting](ensemble-gradient-boosting.md) | [Boosting libraries, voting and stacking](../docs/reading/ml-trees-ensembles.md) |
| Unsupervised learning and visualization | [PCA](principal-component-analysis.md), [K-means](k-means.md), [UMAP](how-umap-works.md) | [Density, hierarchical and spectral clustering](../docs/reading/ml-unsupervised.md) |

## Deep learning

| Syllabus topic | Start with | Still needs course material |
|---|---|---|
| Classification, loss and training | [Linear classifiers](cs231n-linear-classify.md), [backpropagation](cs231n-optimization-2.md) | [Training exercises](../docs/syllabi/deep.md) |
| CNNs, training and architectures | [Convolutions](cs231n-convolutional-networks.md), [architecture families](uva-inception-resnet-densenet.md) | [Efficient model families](../docs/reading/dl-cnns.md) |
| Feature maps and transfer | [Grad-CAM](grad-cam.md), [EfficientNet](image-classification-efficientnet-fine-tuning.md) | [Choosing a stride for small objects](../docs/reading/dl-feature-maps.md) |
| Sequences | [LSTMs](lstm.md), [temporal convolutions](temporal-convolutional-networks.md) | [Video-specific assumptions](../docs/reading/dl-sequences.md) |
| Transformers and ViT | [Translation and attention](illustrated-transformer.md), [ViT representations](probing-vits.md) | [Building the patch sequence](../docs/reading/dl-vit.md) |
| Task heads on visual embeddings | [Classification and masks](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md), [Mask2Former](tutorial-inference-with-mask2former.md) | [DETR set prediction and matching](../docs/reading/dl-detection-head.md) |
| Architecture and training intuition | [Anchor assignment](anchor.md), [focal loss](retinanet-focal-loss.md) | [Query limits and bottlenecks](../docs/reading/dl-intuition.md) |
| Detection and segmentation survey | [YOLO](yolo-version-1.md), [region-based CNNs](rcnn.md), [OCR alignment and decoding](sequence-modeling-with-ctc.md) | [Face embeddings and other detector families](../docs/reading/dl-detection.md) |
| Self-supervision and embeddings | [SimCLR](uva-simclr.md), [DINOv2 linear probe](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md) | [Triplet loss and DINO pretraining](../docs/reading/dl-self-supervision.md) |
| Generative models and depth | [Autoencoders](uva-ae-cifar10.md), [VAE](vae-2013.md), [diffusion](illustrated-stable-diffusion.md), [monocular depth](monocular-depth-estimation.md) | [GANs](../docs/reading/dl-generative.md) and [optional camera pose](../docs/reading/dl-3d.md) |
| Vision-language and retrieval | [CLIP](clip-2103.md), [image search](multimodal-retrieval-amazon-reviews.md), [RAG evaluation](multi-modal-rag-evaluation.md) | [Open-vocabulary localization](../docs/reading/dl-vision-language.md) and [ANN indexes](../docs/reading/dl-retrieval.md) |
| Adaptation, optimization and handover | [LoRA](lora-gpt2.md), [INT8](int8-grid.md), [compiler tracing](tinytorch-extensions.md) | [Standalone inference and handover](../docs/reading/dl-deployment.md) |
