# Illustrated readings

**Offline:** Open [README.html](README.html) in a browser from your local copy of the repository. GitHub displays HTML as source. The browser version keeps the interactive lessons, diagrams and navigation together. See the [source comparison](FIDELITY.md).

Choose your stage and open the topic you’re studying. The course lesson on architecture decisions includes its own experiment. Imported articles link to their sources and keep the authors’ wording. The number beside it is the median of three independent reviewer scores out of 100. The cutoff is 88, or 90 for receptive fields. Required course references sit outside this ranking. The requested references include Writing good code (84), Types of bias (58), pandas (80), feedforward networks (81), the explainability chart (52) and both coding-agent references.

[Development](#development) · [Computer vision](#computer-vision) · [Machine learning](#machine-learning) · [Deep learning](#deep-learning)

See [coverage and remaining gaps](COVERAGE.md) for topics that still need the course notes. The [missing materials list](MISSING.md) records candidates and scores for the remaining topics. The [review log](REVIEWS.md) includes all three scores, the evidence and the candidates that didn’t qualify.

## Development

[Stage syllabus](../docs/syllabi/development.md)

### Shell and version control

- [Navigating files and directories](02-filedir.md) · 88
- [Pipes and filters](04-pipefilter.md) · 89
- [Pro Git · Recording changes](git-recording.md) · 89
- [Basic branching and merging](git-branching.md) · 96

### Python and arrays

- [A visual introduction to NumPy](visual-numpy.html) · 88
- [A gentle visual introduction to pandas](gentle-visual-intro-to-data-analysis-python-pandas.html) · Required
- [Broadcasting arrays](computation-on-arrays-broadcasting.md) · 94

### Code design, decorators and concurrency

- [Writing good code](writing-good-code.md) · Required
- [Contingent: A Fully Dynamic Build System](contingent.md) · 95
- [A Web Crawler With asyncio Coroutines](crawler.md) · 91

### HTTP, services and SQL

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

### Edges and line detection

- [Lane Detection with Python OpenCV](finding-lane-lines-on-the-road.html) · 92

### Cameras, warping and motion

- [Basic concepts of the homography explained with code](homography.md) · 93
- [Measuring distance with a stereo camera](3d-measurements-stereo-vision.md) · 93

## Machine learning

[Stage syllabus](../docs/syllabi/ml.md)

### Datasets, regression and validation

- [Introducing scikit-learn](introducing-sklearn.md) · 92
- [Exploring tabular data](01-tabular-data-exploration.md) · 89
- [Importance of Feature Scaling](ml-scaling.md) · 91
- [In Depth: Linear Regression](linear-regression-examples.md) · 97
- [Linear regression · Loss](regression-loss.md) · 88
- [Maximum likelihood and regularization](maximum-likelihood.md) · 88
- [Logistic regression](logistic-regression.md) · 89
- [Types of bias](types-of-bias.md) · Required
- [Hyperparameters and model validation](hyperparameters-and-model-validation.md) · 97
- [Cross-validation with groups](cross-validation-grouping.md) · 90

### Classification and evaluation

- [Image classification and nearest neighbors](cs231n-classification.md) · 97
- [Naive Bayes](naive-bayes.md) · 89
- [Support vector machines](support-vector-machines.md) · 96
- [Classification metrics](metrics-classification.md) · 93
- [A Comparative Analysis of Object Detection Metrics with a Companion Open-Source Toolkit](detection-metrics.md) · 88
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
- [Demo of HDBSCAN clustering algorithm](ml-hdbscan.md) · 88
- [Dimensionality reduction](dimred-intuitions.md) · 96
- [Principal component analysis](principal-component-analysis.md) · 96
- [Manifold learning](manifold-learning.md) · 99
- [How UMAP Works](how-umap-works.md) · 92

## Deep learning

[Stage syllabus](../docs/syllabi/deep.md)

### Training a neural network

- [A visual and interactive guide to neural networks](basics.html) · 93
- [Feedforward networks and activations](feedforward.html) · Required
- [Linear classification](cs231n-linear-classify.html) · 97
- [Optimization and gradient descent](cs231n-optimization-1.md) · 96
- [Backpropagation and computational graphs](cs231n-optimization-2.md) · 95
- [Neural networks and architectures](cs231n-neural-networks-1.md) · 91
- [Monitoring and improving training](cs231n-neural-networks-3.md) · 94

### CNNs, feature maps and transfer

Try [one 5×5 filter versus two 3×3 filters](../docs/reading/dl-cnns.md#pixel-paths) alongside the Distill reading. Move one bright pixel from the corner to the centre and predict which output changes.

- [Image convolutions](conv-layer.md) · 91
- [Padding and stride](padding-and-strides.md) · 89
- [Computing receptive fields of convolutional neural networks](receptive-fields.html) · 90
- [Convolutional networks](cs231n-convolutional-networks.html) · 93
- [Why build a network this way?](architecture-choices.md) · 93
- [Residual networks](resnet.md) · 91
- [Inception, ResNet and DenseNet](uva-inception-resnet-densenet.md) · 92
- [Image classification via fine-tuning with EfficientNet](image-classification-efficientnet-fine-tuning.md) · 88

- [Explainable AI cheat sheet and video](explainable-ai.html) · Required

### Attention and vision transformers

- [The Illustrated Word2vec](illustrated-word2vec.html) · 93
- [Sequence-to-sequence translation and attention](attention.html) · 90
- [The Illustrated Transformer](illustrated-transformer.html) · 90
- [The Illustrated GPT-2](illustrated-gpt2.html) · 92
- [Replicating a vision transformer in PyTorch](dl-vit.md) · 88
- [Investigating Vision Transformer representations](probing-vits.md) · 89

### Detection and localization

- [Region-based CNNs](rcnn.md) · 89
- [YOLO: You Look Only Once (The 1st Version)](yolo-version-1.md) · 91
- [A PyTorch tutorial to object detection](dl-ssd.md) · 92
- [Object Detection: Non-Maximum Suppression (NMS)](object-detection-non-maximum-suppression.md) · 92

### Self-supervision and segmentation

- [Semi-supervised image classification using contrastive pretraining with SimCLR](semisupervised-simclr.md) · 90
- [Self-supervised contrastive learning with SimCLR](uva-simclr.md) · 95
- [Transposed convolution](transposed-conv.md) · 90

### OCR and image generation

- [Sequence Modeling with CTC — handwritten text and alignment](sequence-modeling-with-ctc.html) · 98
- [The Illustrated Stable Diffusion](illustrated-stable-diffusion.html) · 88

### Vision-language models and retrieval

- [Evaluating multimodal RAG](multi-modal-rag-evaluation.md) · 88

### Adaptation and inference

- [Fine-tuning GPT-2 with LoRA](lora-gpt2.md) · 88
- [Knowledge distillation](knowledge-distillation.md) · 89
- [INT8 quantization, rounding and saturation](int8-grid.md) · 96
- [Extending TinyTorch — LoRA and compilation](tinytorch-extensions.md) · 92

## More from Jay Alammar

[The Illustrated BERT](illustrated-bert.html) and [The Illustrated Retrieval Transformer](illustrated-retrieval-transformer.html) are available for reference outside the scored sequence.

## Reading offline

The order above drives the Previous and Next links. After changing the list locally, run `python tools/render_reading_navigation.py`. GitHub Actions runs the same command when this index changes on `offline-textbook`.

Keep the entire repository together. An offline Markdown viewer that supports math and HTML can display the local text, figures, formulas and expandable sections. The coding glossary and skill instructions are included locally. The CTC, receptive field and Stanford CNN lessons link to local interactive demos. YouTube embeds require a connection and include searchable titles. Animations in the diffusion, SSD and ViT readings open as local WebM files. The [architecture experiment](architecture/experiment.py) runs offline with standard Python 3.10 or later. Source citations, hosted demos, and downloads outside the repository require a connection. The image basics lesson includes the two sample image files locally. Running code examples can require preinstalled dependencies and datasets. For a local HTML preview with Pandoc, open a shell in `readings/` and run `pandoc -f gfm+tex_math_dollars --mathml -s image-basics.md -o image-basics.html`. Open the result from the same folder so the local image paths resolve.

This collection is for noncommercial training. Each source keeps its own terms, including restrictions on adaptations and commercial use. See the header on each reading and the [license files](licenses/). Third-party credits still apply, including [Git by Randall Munroe](https://xkcd.com/1597/) under [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/).

[Sources and revisions](sources.json) · [Web snapshots and hashes](web.json) · [Linked assets](linked.json) · [Verification records](checksums.json) · [Additional editions](editions.json) · [Reproduction instructions](REVIEWS.md#checking-the-copies)
