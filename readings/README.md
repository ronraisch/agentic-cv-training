# Illustrated readings

Follow your [stage syllabus](../docs/TRAINING_INDEX.md) for assignments and videos. Choose the topic you’re working on below. Each link opens the author’s article, lesson or notebook in Markdown. The header links back to the source.

[Development](#development) · [Computer vision](#computer-vision) · [Machine learning](#machine-learning) · [Deep learning](#deep-learning)

The scores measure teaching quality out of 100. **Optional** readings scored 80–84 and cover topics with fewer strong options. The [review log](REVIEWS.md) explains the scores and flags technical caveats. The course notes linked after each stage cover gaps in this collection.

## Development

[Stage syllabus](../docs/syllabi/development.md)

### Shell and version control

- [Navigating files and directories](02-filedir.md) · 90
- [Pipes and filters](04-pipefilter.md) · 94
- [Tracking changes in Git](04-changes.md) · 93
- [Git’s version history and branches](version-control.md) · 88

### Python and array operations

- [Creating functions](08-func.md) · 81 · Optional
- [Defensive programming](10-defensive.md) · 85
- [A visual introduction to NumPy](visual-numpy.md) · 94
- [Analyzing patient data](02-numpy.md) · 92
- [Broadcasting arrays](computation-on-arrays-broadcasting.md) · 94

### Tables and services

- [A visual introduction to pandas](gentle-visual-intro-to-data-analysis-python-pandas.md) · 85
- [Combining tables with SQL joins](07-join.md) · 88
- [Concurrency and async / await](async.md) · 87

For the team workflow, use [containers and packaging](../docs/reading/development-foundations.md), [code design](../docs/reading/good-code.md), [typing and decorators](../docs/reading/python-tools.md) and [HTTP and agent workflows](../docs/reading/development-interfaces.md).

## Computer vision

[Stage syllabus](../docs/syllabi/cv.md)

### Pixels, filters and edges

- [Image filtering](filtering.md) · 81 · Optional
- [Image thresholding](thresholding.md) · 91
- [Morphological operations](morphological-ops.md) · 86
- [Canny edge detection](canny.md) · 85
- [Fourier transforms](fourier-transform.md) · 82 · Optional
- [Hough line detection](houghlines.md) · 90

### Cameras, motion and tracking

- [Geometric transformations](geometric-transformations.md) · 81 · Optional
- [Camera calibration](calibration.md) · 85
- [Epipolar geometry](epipolar-geometry.md) · 84 · Optional
- [Harris corners](features-harris.md) · 81 · Optional
- [Optical flow](optical-flow.md) · 86
- [MeanShift and CamShift](meanshift.md) · 88

Continue with [camera models and stereo depth](../docs/reading/cv-geometry.md) and [descriptors, matching, pyramids and RANSAC](../docs/reading/cv-matching-motion.md).

## Machine learning

[Stage syllabus](../docs/syllabi/ml.md)

### Data and model selection

- [Exploring tabular data](01-tabular-data-exploration.md) · 90
- [Building a numerical pipeline](02-numerical-pipeline-introduction.md) · 91
- [Hyperparameters and model validation](hyperparameters-and-model-validation.md) · 95
- [Cross-validation with groups](cross-validation-grouping.md) · 80 · Optional
- [Distribution shift](environment-and-distribution-shift.md) · 81 · Optional

### Classification and evaluation

- [Image classification and nearest neighbors](cs231n-classification.md) · 94
- [Logistic regression](logistic-regression.md) · 83 · Optional
- [Classification metrics](metrics-classification.md) · 93
- [Regression metrics](metrics-regression.md) · 80 · Optional
- [Naive Bayes](naive-bayes.md) · 84 · Optional
- [Support vector machines](support-vector-machines.md) · 95

### Trees and ensembles

- [Decision trees for classification](trees-classification.md) · 87
- [Bagging](ensemble-bagging.md) · 96
- [Random forests](random-forests.md) · 88
- [Gradient boosting](ensemble-gradient-boosting.md) · 89

### Structure in unlabeled data

- [Dimensionality reduction](dimred-intuitions.md) · 97
- [Image compression with SVD](tutorial-svd.md) · 87
- [Principal component analysis](principal-component-analysis.md) · 96
- [Manifold learning](manifold-learning.md) · 94
- [K-means in scikit-learn](clustering-kmeans.md) · 90
- [K-means in depth](k-means.md) · 96

See [estimation and regression](../docs/reading/ml-foundations.md), [AdaBoost](../docs/reading/ml-trees-ensembles.md), [detection and ranking metrics](../docs/reading/ml-metrics.md) and [UMAP](../docs/reading/ml-unsupervised.md) for additional syllabus topics.

## Deep learning

[Stage syllabus](../docs/syllabi/deep.md)

### Loss, gradients and training

- [Linear classification](cs231n-linear-classify.md) · 93
- [Optimization and gradient descent](cs231n-optimization-1.md) · 90
- [Backpropagation and computational graphs](cs231n-optimization-2.md) · 96
- [Neural networks and architectures](cs231n-neural-networks-1.md) · 87
- [Monitoring and improving training](cs231n-neural-networks-3.md) · 91

### Convolutions and transfer

- [Image convolutions](conv-layer.md) · 93
- [Padding and stride](padding-and-strides.md) · 89
- [Input and output channels](channels.md) · 91
- [Convolutional networks](cs231n-convolutional-networks.md) · 94
- [Residual networks](resnet.md) · 94
- [Image augmentation](image-augmentation.md) · 86
- [Fine-tuning](fine-tuning.md) · 86

### Sequences and attention

- [Recurrent neural networks](rnn.md) · 84 · Optional
- [Long short-term memory](lstm.md) · 95
- [The Illustrated Word2vec](illustrated-word2vec.md) · 93
- [Attention pooling](attention-pooling.md) · 94
- [The Illustrated Transformer](illustrated-transformer.md) · 90
- [The Illustrated BERT](illustrated-bert.md) · 85
- [Bidirectional encoder representations](bert.md) · 87
- [Vision Transformers](vision-transformer.md) · 86

### Detection and segmentation

- [Anchor boxes](anchor.md) · 90
- [Single Shot Multibox Detection](ssd.md) · 82 · Optional
- [Region-based CNNs](rcnn.md) · 89
- [Transposed convolution](transposed-conv.md) · 89
- [Fully convolutional networks](fcn.md) · 82 · Optional
- [Fine-tuning SegFormer](semantic-segmentation-fine-tuning-inference.md) · 86

### Generation and retrieval

- [Generative models](cs231n-generative-models.md) · 88
- [The Illustrated Stable Diffusion](illustrated-stable-diffusion.md) · 86
- [The Illustrated Retrieval Transformer](illustrated-retrieval-transformer.md) · 84 · Optional
- [Advanced retrieval-augmented generation](advanced-rag.md) · 84 · Optional
- [Evaluating retrieval-augmented generation](rag-evaluation.md) · 87

### Vision-language models and inference

- [Document retrieval with a small vision-language model](multimodal-rag-using-document-retrieval-and-smol-vlm.md) · 89
- [Fine-tuning for object grounding](fine-tuning-vlm-object-detection-grounding.md) · 90
- [Knowledge distillation](knowledge-distillation.md) · 92
- [Asynchronous computation](async-computation.md) · 87

Use the course notes for [feature maps](../docs/reading/dl-feature-maps.md), [training bottlenecks](../docs/reading/dl-intuition.md), [classification heads](../docs/reading/dl-classification-head.md), [DETR](../docs/reading/dl-detection-head.md), [mask queries](../docs/reading/dl-segmentation-head.md), [OCR and YOLO](../docs/reading/dl-detection.md), [self-supervision](../docs/reading/dl-self-supervision.md), [depth](../docs/reading/dl-3d.md), [open vocabulary](../docs/reading/dl-vision-language.md), [vector search](../docs/reading/dl-retrieval.md) and [LoRA, quantization and compilation](../docs/reading/dl-deployment.md).

## Reading offline

Keep the entire readings folder together. Open the files in a Markdown viewer with math and HTML support. The two WebM animations in the diffusion article open as local video links. External references, hosted demos and downloadable datasets still need a connection. Code examples use the authors’ environments and versions.

This collection is for noncommercial training. Each source keeps its own terms, including restrictions on adaptations and commercial use. See the header on each reading and the [license files](licenses/). Third-party credits still apply, including [Git by Randall Munroe](https://xkcd.com/1597/) under [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/).

[Sources and revisions](sources.json) · [Linked assets](linked.json) · [Verification records](checksums.json) · [Reproduction instructions](REVIEWS.md#checking-the-copies)
