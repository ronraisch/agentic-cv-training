# Illustrated readings

Choose your stage and open the topic you’re studying. Each article links to its original and keeps the author’s wording. The number beside it is the median of three independent reviewer scores out of 100. The scored selection starts at 85. Required skills and the ML primer carry their own labels.

[Development](#development) · [Computer vision](#computer-vision) · [Machine learning](#machine-learning) · [Deep learning](#deep-learning)

See [coverage and remaining gaps](COVERAGE.md) for topics that still need the course notes. The [missing materials list](MISSING.md) records candidates and scores for the remaining topics. The [review log](REVIEWS.md) includes all three scores, the evidence and the candidates that didn’t qualify.

## Development

[Stage syllabus](../docs/syllabi/development.md)

### Shell and version control

- [Navigating files and directories](02-filedir.md) · 88
- [Pipes and filters](04-pipefilter.md) · 89
- [Tracking changes in Git](04-changes.md) · 87
- [CS50 · Git](cs50-web-2020-1.md) · 86

### Python and arrays

- [A visual introduction to NumPy](visual-numpy.md) · 88
- [Analyzing patient data](02-numpy.md) · 85
- [Broadcasting arrays](computation-on-arrays-broadcasting.md) · 94
- [Defensive programming](10-defensive.md) · 86

### Code design, decorators and concurrency

- [Contingent: A Fully Dynamic Build System](contingent.md) · 95
- [A Web Crawler With asyncio Coroutines](crawler.md) · 91

### HTTP, services and SQL

- [A Simple Web Server](web-server.md) · 87
- [CS50 · HTTP and Django](cs50-web-2020-3.md) · 92
- [CS50 · Relating tables with SQL](cs50-sql-1.md) · 95

### Working with coding agents

- [AI Coding Dictionary](ai-coding-dictionary.md) · Required
- [Matt Pocock’s skills for coding agents](matt-pocock-skills.md) · Required

## Computer vision

[Stage syllabus](../docs/syllabi/cv.md)

### How a computer represents an image

- [Image basics · pixels, arrays and color](image-basics.md) · 92

### Pixels and filters

- [Filtering images, gradients and convolution](1-image-filters.md) · 96
- [Image thresholding](thresholding.md) · 93
- [Fourier transforms](fourier-transform.md) · 85

### Edges and line detection

- [Hough line detection](houghlines.md) · 86
- [Lane Detection with Python OpenCV](finding-lane-lines-on-the-road.md) · 92

### Cameras, warping and motion

- [Camera calibration](calibration.md) · 86
- [Basic concepts of the homography explained with code](homography.md) · 93
- [Measuring distance with a stereo camera](3d-measurements-stereo-vision.md) · 93
- [Optical flow](optical-flow.md) · 85

## Machine learning

[Stage syllabus](../docs/syllabi/ml.md)

### Datasets and ways to learn from them

- [Datasets and kinds of machine learning](ml-datasets-and-paradigms.md) · Primer

### Data, regression and validation

- [Exploring tabular data](01-tabular-data-exploration.md) · 89
- [Building a numerical pipeline](02-numerical-pipeline-introduction.md) · 87
- [In Depth: Linear Regression](linear-regression-examples.md) · 97
- [Logistic regression](logistic-regression.md) · 89
- [Hyperparameters and model validation](hyperparameters-and-model-validation.md) · 97
- [Cross-validation with groups](cross-validation-grouping.md) · 90

### Classification and evaluation

- [Image classification and nearest neighbors](cs231n-classification.md) · 97
- [Naive Bayes](naive-bayes.md) · 89
- [Support vector machines](support-vector-machines.md) · 96
- [Classification metrics](metrics-classification.md) · 93
- [A Comparative Analysis of Object Detection Metrics with a Companion Open-Source Toolkit](detection-metrics.md) · 88
- [Object Detection: mean Average Precision (mAP)](object-detection-mean-average-precision.md) · 86
- [Offline evaluation](offline-evaluation.md) · 98

### Trees and ensembles

- [Decision trees for classification](trees-classification.md) · 89
- [Bagging](ensemble-bagging.md) · 91
- [Random forests](random-forests.md) · 95
- [Adaptive Boosting (AdaBoost)](ensemble-adaboost.md) · 90
- [Gradient boosting](ensemble-gradient-boosting.md) · 93

### Clustering and dimensionality reduction

- [K-means in scikit-learn](clustering-kmeans.md) · 89
- [K-means in depth](k-means.md) · 98
- [Dimensionality reduction](dimred-intuitions.md) · 96
- [Principal component analysis](principal-component-analysis.md) · 96
- [Manifold learning](manifold-learning.md) · 99
- [How UMAP Works](how-umap-works.md) · 92

## Deep learning

[Stage syllabus](../docs/syllabi/deep.md)

### Training a neural network

- [Linear classification](cs231n-linear-classify.md) · 97
- [Optimization and gradient descent](cs231n-optimization-1.md) · 96
- [Backpropagation and computational graphs](cs231n-optimization-2.md) · 95
- [Neural networks and architectures](cs231n-neural-networks-1.md) · 91
- [Monitoring and improving training](cs231n-neural-networks-3.md) · 94

### CNNs, feature maps and transfer

- [Image convolutions](conv-layer.md) · 91
- [Padding and stride](padding-and-strides.md) · 89
- [Input and output channels](channels.md) · 87
- [Convolutional networks](cs231n-convolutional-networks.md) · 93
- [Residual networks](resnet.md) · 91
- [Inception, ResNet and DenseNet](uva-inception-resnet-densenet.md) · 92
- [Grad-CAM class activation maps](grad-cam.md) · 86
- [Image classification via fine-tuning with EfficientNet](image-classification-efficientnet-fine-tuning.md) · 88

### Sequences, attention and vision transformers

- [Long short-term memory](lstm.md) · 85
- [Temporal Convolutional Networks](temporal-convolutional-networks.md) · 85
- [The Illustrated Word2vec](illustrated-word2vec.md) · 93
- [The Illustrated Transformer](illustrated-transformer.md) · 90
- [The Illustrated BERT](illustrated-bert.md) · 85
- [Investigating Vision Transformer representations](probing-vits.md) · 89

### Detection and localization

- [Anchor boxes](anchor.md) · 86
- [Region-based CNNs](rcnn.md) · 89
- [YOLO: You Look Only Once (The 1st Version)](yolo-version-1.md) · 91
- [Object Detection: Non-Maximum Suppression (NMS)](object-detection-non-maximum-suppression.md) · 92
- [RetinaNet: One-stage Detector + Focal Loss (2017)](retinanet-focal-loss.md) · 85
- [Fine-tuning YOLOv5 on dogs and cats](yolov5-transfer-learning-dogs-cats.md) · 85

### Self-supervision and segmentation

- [Semi-supervised image classification using contrastive pretraining with SimCLR](semisupervised-simclr.md) · 90
- [Self-supervised contrastive learning with SimCLR](uva-simclr.md) · 95
- [DINOv2 patch features and a linear segmentation head](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md) · 87
- [Transposed convolution](transposed-conv.md) · 90
- [Inference with Mask2Former](tutorial-inference-with-mask2former.md) · 85

### OCR, depth and image generation

- [Sequence Modeling with CTC — handwritten text and alignment](sequence-modeling-with-ctc.md) · 98
- [Metric and Relative Monocular Depth Estimation: An Overview. Fine-Tuning Depth Anything V2 👐 📚](monocular-depth-estimation.md) · 85
- [Deep autoencoders](uva-ae-cifar10.md) · 87
- [VAE: Variational Auto-Encoder (2013)](vae-2013.md) · 86
- [The Illustrated Stable Diffusion](illustrated-stable-diffusion.md) · 88

### Vision-language models and retrieval

- [CLIP and zero-shot classification](clip-2103.md) · 85
- [Searching product reviews with text and images](multimodal-retrieval-amazon-reviews.md) · 86
- [Evaluating multimodal RAG](multi-modal-rag-evaluation.md) · 88

### Adaptation and inference

- [Fine-tuning GPT-2 with LoRA](lora-gpt2.md) · 88
- [Knowledge distillation](knowledge-distillation.md) · 89
- [INT8 quantization, rounding and saturation](int8-grid.md) · 96
- [Extending TinyTorch — LoRA and compilation](tinytorch-extensions.md) · 92

## Reading offline

The order above drives the Previous and Next links. After changing the list locally, run `python tools/render_reading_navigation.py`. GitHub Actions runs the same command when this index changes on `offline-textbook`.

Keep the entire repository together. An offline Markdown viewer that supports math and HTML can display the local text, figures, formulas and expandable sections. The coding glossary and skill instructions are included locally. The CTC article includes its static figures and links to the author’s interactive demo. The two WebM animations in the diffusion article open as local video links. Source citations, hosted demos, and downloads outside the repository require a connection. The image basics lesson includes the two sample image files locally. Running code examples can require preinstalled dependencies and datasets. For a local HTML preview with Pandoc, open a shell in `readings/` and run `pandoc -f gfm+tex_math_dollars --mathml -s image-basics.md -o image-basics.html`. Open the result from the same folder so the local image paths resolve.

This collection is for noncommercial training. Each source keeps its own terms, including restrictions on adaptations and commercial use. See the header on each reading and the [license files](licenses/). Third-party credits still apply, including [Git by Randall Munroe](https://xkcd.com/1597/) under [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/).

[Sources and revisions](sources.json) · [Web snapshots and hashes](web.json) · [Linked assets](linked.json) · [Verification records](checksums.json) · [Reproduction instructions](REVIEWS.md#checking-the-copies)
