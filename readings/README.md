# Illustrated readings

**Offline:** Open [README.html](README.html) in a browser from your local copy of the repository. GitHub displays HTML as source. The browser version keeps the interactive lessons, diagrams and navigation together. See the [comparison sheets and original articles](source-catalog.md) and [verification limits](FIDELITY.md).

Every reading in this list is part of the syllabus. The number is the median of three reviews out of 100. The selection threshold is 88, or 90 for receptive fields and the architecture lesson. Five instructor assignments fall below those criteria. See [their scores and reasons for keeping them](MISSING.md#instructor-assignments-below-the-selection-criteria). Source links open the original material online. Optional background appears inside individual readings.

[Development](#development) · [Computer vision](#computer-vision) · [Machine learning](#machine-learning) · [Deep learning](#deep-learning)

See [coverage and remaining gaps](COVERAGE.md) for topics that still need the course notes. The [missing materials list](MISSING.md) records resolved gaps, rejected candidates and instructor exceptions. The [review log](REVIEWS.md) includes all three scores, the evidence and the candidates that didn’t qualify.

## Development

[Stage syllabus](../docs/syllabi/development.md)

### Git for collaboration

- [Visualizing Git Concepts with D3](visual-git.html) · 91 · [Source](https://onlywei.github.io/explain-git-with-d3/)

### Python and arrays

- [A visual introduction to NumPy](visual-numpy.html) · 92 · [Source](https://jalammar.github.io/visual-numpy/)
- [A gentle visual introduction to pandas](gentle-visual-intro-to-data-analysis-python-pandas.html) · 91 · [Source](https://jalammar.github.io/gentle-visual-intro-to-data-analysis-python-pandas/)
- [Broadcasting arrays](computation-on-arrays-broadcasting.md) · 98 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/02.05-Computation-on-arrays-broadcasting.ipynb)

### Code design, decorators and concurrency

- [Writing good code](writing-good-code.md) · 94 · [Source](https://github.com/ronraisch/agentic-cv-training/blob/f72832e320109c67bd1ff294fc13d75916575ddf/docs/reading/good-code.md)
- [Contingent: A Fully Dynamic Build System](contingent.md) · 94 · [Source](https://aosabook.org/en/500L/contingent-a-fully-dynamic-build-system.html)
- [A Web Crawler With asyncio Coroutines](crawler.md) · 91 · [Source](https://aosabook.org/en/500L/a-web-crawler-with-asyncio-coroutines.html)

### Packaging Python projects

- [Python Packaging Guide · build, create and publish](packaging-path.html) · 91 · [Source](https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-distribution-files-sdist-wheel.html)

### FastAPI and SQLite

- [Plugging AI Models into Endpoints](fastapi-ml.html) · 86 · [Source](https://blog.yanlincs.com/ai-system/ai-api-server/#plugging-ai-models-into-endpoints)

Try [the offline FastAPI exercise with Python requests](research-api.html#requests) after the article.

### Continuous integration and deployment

- [GitLab CI/CD for a FastAPI vision service](ci-deployment.md) · 90 · [Source](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/README.md)

### Working with coding agents

- [AI Coding Dictionary](ai-coding-dictionary.md) · 57 · [Source](https://github.com/mattpocock/dictionary-of-ai-coding/tree/8a56b8ae80dd184f83a958e898516bff52653633)
- [Matt Pocock’s skills for coding agents](matt-pocock-skills.md) · 64 · [Source](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

## Computer vision

[Stage syllabus](../docs/syllabi/cv.md)

### How a computer represents an image

- [Introduction to Digital Images](image-basics.md) · 89 · [Source](https://web.stanford.edu/class/cs101/image-1-introduction.html)

- [Vision tasks · what goes in and what comes out](vision-tasks.html) · 97 · [Source](https://d2l.ai/chapter_computer-vision/bounding-box.html)

The MIT readings open chapters of the [complete offline edition of Foundations of Computer Vision](visionbook/index.html) by Antonio Torralba, Phillip Isola and William T. Freeman. [Copyright and license](visionbook/copyright.html).

### Pixels and filters

Recommended first (optional) · 3Blue1Brown · [Fourier transforms](intuition/fourier-transforms.html) and [Fourier series](intuition/fourier-series.html). Follow one frequency as it winds around a circle. Then start MIT’s chapter and look for the same idea along two image axes.

- [Filtering images, gradients and convolution](1-image-filters.md) · 96 · [Source](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/1_image_filters.ipynb)
- [MIT · Fourier analysis](mit-fourier.md) · 95 · [Source](https://visionbook.mit.edu/image_processing_fourier.html)
- [An Interactive Guide to the Fourier Transform](interactive-fourier.html) · 97 · [Source](https://betterexplained.com/articles/an-interactive-guide-to-the-fourier-transform/)
- [Image thresholding](thresholding.md) · 100 · [Source](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_imgproc/py_thresholding/py_thresholding.markdown)
- [Morphological filtering](morphological-filtering.html) · 94 · [Source](https://scikit-image.org/docs/stable/auto_examples/applications/plot_morphology.html)

### Edges and line detection

- [Hough lines, intuitively](hough-lines.md) · 100 · [Source](https://github.com/ronraisch/agentic-cv-training/blob/offline-textbook/readings/hough-lines.md)
- [Finding Lane Lines on the Road](finding-lane-lines-on-the-road.md) · 99 · [Source](https://github.com/naokishibuya/car-finding-lane-lines/blob/master/README.md)

### Cameras, warping and motion

- [Multiple View Geometry — Part 1: Basics and Two View Geometry](part1-basics-and-two-view-geometry.md) · 86 · [Source](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf)
- [Multiple View Geometry — Part 2: Reconstruction and Estimation](part2-reconstruction-and-estimation.md) · 90 · [Source](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf)
- [MIT · Optical flow estimation](mit-flow.md) · 95 · [Source](https://visionbook.mit.edu/optical_flow.html)

## Machine learning

[Stage syllabus](../docs/syllabi/ml.md)

### Datasets, regression and validation

- [What is machine learning? Examples, features and labels](ml-introduction.html) · 99 · [Source](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml)
- [Introducing scikit-learn](introducing-sklearn.md) · 94 · [Source](https://jakevdp.github.io/PythonDataScienceHandbook/05.02-introducing-scikit-learn.html)
- [Exploring tabular data](01-tabular-data-exploration.md) · 97 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/01_tabular_data_exploration.html)
- [Importance of Feature Scaling](ml-scaling.md) · 100 · [Source](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html)
- [Linear regression · from loss to gradient descent and the quiz](regression-course.html) · 97 · [Source](https://developers.google.com/machine-learning/crash-course/linear-regression)
- [Gradient descent · from one weight to many](gradient-descent.html) · 100 · [Source](https://classic.d2l.ai/chapter_optimization/gd.html)
- [In Depth: Linear Regression](linear-regression-examples.md) · 98 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.06-Linear-Regression.ipynb)
- [Maximum likelihood and regularization](maximum-likelihood.md) · 95 · [Source](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/maximum-likelihood.html)
- [Logistic regression](logistic-regression.md) · 93 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/logistic_regression.html)

Try [checking the penguin boundary](logistic-regression.html). The article drops a minus sign. For nonzero coef1, use x1 = −(coef0 × x0 + intercept) / coef1. On the line 2x0 + 4x1 − 8 = 0, setting x0 to 2 gives x1 = 1. Substitute it back to check.

- [Fairness · from identifying bias to counterfactual fairness](fairness-course.html) · 96 · [Source](https://developers.google.com/machine-learning/crash-course/fairness)
- [Hyperparameters and model validation](hyperparameters-and-model-validation.md) · 99 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.03-Hyperparameters-and-Model-Validation.ipynb)

### Classification and evaluation

- [Image classification and nearest neighbors](cs231n-classification.md) · 97 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/classification.md)
- [Naive Bayes](naive-bayes.md) · 93 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.05-Naive-Bayes.ipynb)
- [Support vector machines](support-vector-machines.md) · 98 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.07-Support-Vector-Machines.ipynb)
- [Classification metrics](metrics-classification.md) · 100 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/metrics_classification.html)
Try [matching two boxes to one truck](../docs/reading/ml-metrics.html#detection-and-segmentation) first. Predict which box gets credit when the overlap cutoff rises from 0.50 to 0.75. Can average precision change while final precision and recall stay the same? Use the toolkit below to look up benchmark conventions. Watch for a reversed comparison in its cat example. Raising the IoU cutoff from 0.50 to 0.75 lowers all-point AP from 89.58% to 50.97%.

- [A Comparative Analysis of Object Detection Metrics with a Companion Open-Source Toolkit](detection-metrics.md) · 91 · [Source](https://github.com/rafaelpadilla/review_object_detection_metrics/blob/789d3cb56b4a0694b9ff401921d1c19b4df15e4a/README.md)
- [Offline evaluation](offline-evaluation.md) · 96 · [Source](https://github.com/pinecone-io/examples/blob/22ceec40536f29bbe192625493b6ad2474d0a423/learn/experimental/algos-and-libraries/offline-evaluation/offline-evaluation.ipynb)

### Trees and ensembles

- [Decision trees for classification](trees-classification.md) · 93 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/trees_classification.html)
- [Bagging](ensemble-bagging.md) · 98 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/ensemble_bagging.html)
- [Random forests](random-forests.md) · 95 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.08-Random-Forests.ipynb)

Try [tracing one split in a forest](random-forests.html). In a standard random forest classifier, each tree gets a bootstrap sample of rows. At each split, the tree draws a random subset of features and looks for the best split among them.

- [Adaptive Boosting (AdaBoost)](ensemble-adaboost.md) · 95 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/ensemble_adaboost.html)
- [Gradient boosting](ensemble-gradient-boosting.md) · 95 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/ensemble_gradient_boosting.html)

### Clustering and dimensionality reduction

- [K-means in scikit-learn](clustering-kmeans.md) · 94 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/clustering_kmeans.html)
- [K-means in depth](k-means.md) · 97 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.11-K-Means.ipynb)

Try [counting bytes for the 16-color image](k-means.html). The million-fold reduction describes the number of possible colors. For 1,024 pixels, raw RGB takes 3,072 bytes. Packed four-bit indices take 512 bytes plus 48 for the palette. That saves a factor of about 5.5 before headers or file compression.

- [Demo of HDBSCAN clustering algorithm](ml-hdbscan.md) · 98 · [Source](https://scikit-learn.org/stable/auto_examples/cluster/plot_hdbscan.html)
- [Dimensionality reduction](dimred-intuitions.md) · 100 · [Source](https://inria.github.io/scikit-learn-mooc/python_scripts/dimred_intuitions.html)
- [Principal component analysis](principal-component-analysis.md) · 95 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.09-Principal-Component-Analysis.ipynb)
- [Manifold learning](manifold-learning.md) · 97 · [Source](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.10-Manifold-Learning.ipynb)
- [How UMAP Works](how-umap-works.md) · 91 · [Source](https://umap-learn.readthedocs.io/en/latest/how_umap_works.html)

## Deep learning

[Stage syllabus](../docs/syllabi/deep.md)

### Training a neural network

Recommended first (optional) · 3Blue1Brown · Start with [Neural networks](intuition/neural-networks.html). Before optimization, try [Gradient descent](intuition/gradient-descent.html). Inspect [what a trained network learns](intuition/neural-network-analysis.html), then use [Backpropagation calculus](intuition/backpropagation-calculus.html) before the CS231n derivation.

- [A visual and interactive guide to neural networks](basics.html) · 97 · [Source](https://jalammar.github.io/visual-interactive-guide-basics-neural-networks/)
- [Feedforward networks and activations](feedforward.html) · 92 · [Source](https://jalammar.github.io/feedforward-neural-networks-visual-interactive/)
- [PyTorch · A 60 Minute Blitz](pytorch-blitz.html) · 92 · [Source](https://docs.pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html)
- [Linear classification](cs231n-linear-classify.html) · 96 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/linear-classify.md)
- [Optimization and gradient descent](cs231n-optimization-1.md) · 98 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/optimization-1.md)
- [Backpropagation and computational graphs](cs231n-optimization-2.md) · 97 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/optimization-2.md)
- [Neural networks and architectures](cs231n-neural-networks-1.md) · 94 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/neural-networks-1.md)
- [Setting up the data, weights, regularization and loss](cs231n-neural-networks-2.html) · 94 · [Source](https://cs231n.github.io/neural-networks-2/)
- [Batch, layer and group normalization](normalization.html) · 100 · [Source](https://nn.labml.ai/normalization/batch_norm/index.html)
- [Monitoring and improving training](cs231n-neural-networks-3.md) · 97 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/neural-networks-3.md)

### CNNs, feature maps and transfer

Try [one 5×5 filter versus two 3×3 filters](../docs/reading/dl-cnns.md#pixel-paths) alongside the Distill reading. Move one bright pixel from the corner to the centre and predict which output changes.

- [From fully connected layers to convolutions](why-conv.html) · 85 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/why-conv.md)

Try [shifting Waldo](why-conv.html) one pixel to the right. Away from the edges, a stride-one convolution shifts its output by one pixel too. This is equivariance. Invariance would mean the output stayed the same.

- [Image convolutions](conv-layer.md) · 94 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/conv-layer.md)
- [Padding and stride](padding-and-strides.md) · 94 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/padding-and-strides.md)
- [Pooling](pooling.html) · 91 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/pooling.md)
- [Computing receptive fields of convolutional neural networks](receptive-fields.html) · 100 · [Source](https://distill.pub/2019/computing-receptive-fields/)
- [Masked convolutions and receptive fields](visual-receptive-field.html) · 95 · [Source](https://uvadlc-notebooks.readthedocs.io/en/latest/tutorial_notebooks/tutorial12/Autoregressive_Image_Modeling.html#Masked-autoregressive-convolutions)
- [Convolutional networks](cs231n-convolutional-networks.html) · 96 · [Source](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/convolutional-networks.md)
- [Why build a network this way?](architecture-choices.md) · 98 · [Source](https://github.com/ronraisch/agentic-cv-training/blob/f72832e320109c67bd1ff294fc13d75916575ddf/readings/architecture-choices.md)
- [MIT · Convolutional neural networks](mit-cnn.md) · 95 · [Source](https://visionbook.mit.edu/convolutional_neural_nets.html)
- [Residual networks](resnet.md) · 97 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-modern/resnet.md)
- [Inception, ResNet and DenseNet](uva-inception-resnet-densenet.md) · 94 · [Source](https://github.com/phlippe/uvadlc_notebooks/blob/c7d9e18f42fee53bc8925f08ec2358371b1e9200/docs/tutorial_notebooks/tutorial5/Inception_ResNet_DenseNet.ipynb)
- [Image classification via fine-tuning with EfficientNet](image-classification-efficientnet-fine-tuning.md) · 92 · [Source](https://keras.io/examples/vision/image_classification_efficientnet_fine_tuning/)

### Interpreting predictions

- [Grad-CAM class activation visualization](grad-cam.html) · 93 · [Source](https://keras.io/examples/vision/grad_cam/)
- [May the best explanation win](cam-metrics.md) · 99 · [Source](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb)

### Attention and vision transformers

Recommended first (optional) · 3Blue1Brown · Read [Transformers](intuition/gpt.html), [Attention](intuition/attention.html) and [MLPs](intuition/mlp.html). When you return to vision, ask which operations mix information across patches and which act on a single patch.

- [Sequence-to-sequence translation and attention](attention.html) · 93 · [Source](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/)
- [The Illustrated Transformer](illustrated-transformer.html) · 97 · [Source](https://jalammar.github.io/illustrated-transformer/)
- [Replicating a vision transformer in PyTorch](dl-vit.md) · 96 · [Source](https://github.com/mrdbourke/pytorch-deep-learning/blob/a16552001d963d078390d5bbdfc321e7e7c94bd1/08_pytorch_paper_replicating.ipynb)
- [Investigating Vision Transformer representations](probing-vits.md) · 93 · [Source](https://keras.io/examples/vision/probing_vits/)

### Detection and localization

- [Region-based CNNs](rcnn.md) · 92 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_computer-vision/rcnn.md)
- [YOLO: You Look Only Once (The 1st Version)](yolo-version-1.md) · 97 · [Source](https://naokishibuya.github.io/blog/2022-07-26-yolo-version-1/)
- [A PyTorch tutorial to object detection](dl-ssd.md) · 97 · [Source](https://github.com/sgrvinod/a-PyTorch-Tutorial-to-Object-Detection/blob/5d5b75968c3cf1ffd2718bf828a7560b7ee8e8b5/README.md)
- [Object Detection: Non-Maximum Suppression (NMS)](object-detection-non-maximum-suppression.md) · 98 · [Source](https://naokishibuya.github.io/blog/2022-06-01-object-detection-non-maximum-suppression/)

### Self-supervision and segmentation

- [Semi-supervised image classification using contrastive pretraining with SimCLR](semisupervised-simclr.md) · 93 · [Source](https://keras.io/examples/vision/semisupervised_simclr/)
- [Self-supervised contrastive learning with SimCLR](uva-simclr.md) · 98 · [Source](https://github.com/phlippe/uvadlc_notebooks/blob/c7d9e18f42fee53bc8925f08ec2358371b1e9200/docs/tutorial_notebooks/tutorial17/SimCLR.ipynb)
- [Deep face recognition with Keras, Dlib and OpenCV](face-verification.md) · 97 · [Source](https://github.com/krasserm/face-recognition/blob/363e4ec0f700e74b2ea7abceba289390d29dd43f/face-recognition.ipynb)
- [Transposed convolution](transposed-conv.md) · 96 · [Source](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_computer-vision/transposed-conv.md)

### OCR and image generation

- [Sequence Modeling with CTC — handwritten text and alignment](sequence-modeling-with-ctc.html) · 99 · [Source](https://distill.pub/2017/ctc/)
- [The Illustrated Stable Diffusion](illustrated-stable-diffusion.html) · 94 · [Source](https://jalammar.github.io/illustrated-stable-diffusion/)
- [MIT · Learning 3D](mit-depth.md) · 92 · [Source](https://visionbook.mit.edu/3d_learning.html)

### Vision-language models and retrieval

- [HNSW Lab](hnsw-lab.html) · 94 · [Source](https://github.com/sushantlokhande14/hnsw-lab)

Try [the optional exercise on tracing a wrong answer from search to image to generator](retrieval-check.html).

### Adaptation and inference

- [Knowledge distillation](knowledge-distillation.md) · 96 · [Source](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html)
- [INT8 quantization, rounding and saturation](int8-grid.md) · 99 · [Source](https://github.com/harvard-edge/cs249r_book/blob/2454307e28cac6e78189e0f48d5a18b1a91fe1d1/tinytorch/book/15_quantization.qmd)
- [Extending TinyTorch — LoRA and compilation](tinytorch-extensions.md) · 89 · [Source](https://github.com/harvard-edge/cs249r_book/blob/2454307e28cac6e78189e0f48d5a18b1a91fe1d1/tinytorch/book/21_extensions.qmd)

## Reading offline

The order above drives the Previous and Next links. After changing the list locally, run `python tools/render_reading_navigation.py`. GitHub Actions runs the same command when this index changes on `offline-textbook`.

Keep the entire repository together. An offline Markdown viewer that supports math and HTML can display the local text, figures, formulas and expandable sections. The coding glossary and skill instructions are included locally. The CTC, receptive field and Stanford CNN lessons link to local interactive demos. YouTube embeds require a connection and include searchable titles. Animations in the diffusion, SSD and ViT readings open as local WebM files. The [architecture experiment](architecture/experiment.py) runs offline with standard Python 3.10 or later. Source citations, hosted demos, and downloads outside the repository require a connection. The image basics lesson includes the two sample image files locally. Running code examples can require preinstalled dependencies and datasets. Open the supplied HTML files directly in Chrome. Regenerating them from Markdown can discard interactive content and figures.

This collection is for noncommercial training. Each source keeps its own terms, including restrictions on adaptations and commercial use. See the header on each reading and the [license files](licenses/).

[Sources and revisions](sources.json) · [Web snapshots and hashes](web.json) · [Linked assets](linked.json) · [Verification records](checksums.json) · [Additional editions](editions.json) · [Reproduction instructions](REVIEWS.md#checking-the-copies)
