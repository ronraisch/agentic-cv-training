# Reading gaps and candidate scores

[Reading order](README.md) · [Syllabus coverage](COVERAGE.md) · [Full review log](REVIEWS.md)

Each score is the median of three reviews out of 100. The reading order uses a cutoff of **88** for scored selections. Receptive fields require **90**. The Fourier and CNN demos need the live websites. The LSTM, HNSW and DETR articles that clear the cutoff still lack verified redistribution permission. Course references can also appear below the cutoff.

Open a topic for the course notes. The tables include newly filled gaps for comparison and link to candidate readings, which may cover only part of a topic. The lists below each table link to offline readings from the previous selection that scored below 88.

## Development

| Topic and course notes | Earlier candidates | Newly reviewed |
|---|---|---|
| [Branching and merging](../docs/reading/development-foundations.md) | — | [Basic branching and merging](git-branching.md) ([source](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)) **96** |
| [Containers, OpenShift devboxes and Python environments](../docs/reading/development-foundations.md) | [Docker for beginners](https://github.com/prakhar1989/docker-curriculum/blob/4e253f70b27a6cd0740411dd1c4197b0af9e8857/tutorial/src/index.md) **83** · [Multi-container apps](https://github.com/docker/getting-started/blob/2fc666a7bcdcf7b80624926413bdc2013849e728/docs/tutorial/multi-container-apps/index.md) **79** | — |
| [Packaging and distribution](../docs/syllabi/development.md) | [Create a pure Python package](https://www.pyopensci.org/python-package-guide/tutorials/create-python-package.html) **82** · [Learn about Building a Python Package](https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-distribution-files-sdist-wheel.html) **80** | [Packaging and shipping code](https://missing.csail.mit.edu/2026/shipping-code/) **67** · [Building and publishing a package with uv](https://docs.astral.sh/uv/guides/package/) **62** |
| [Code review and the rendering project](../docs/reading/good-code.md) | — | [Writing good code](writing-good-code.md) **84** |
| [Python typing and timing decorators](../docs/reading/python-tools.md) | [Python Types Intro](https://fastapi.tiangolo.com/python-types/) **80** · [CS50 · Python and decorators](https://cs50.harvard.edu/web/2020/notes/2/) **78** · [Decorators](https://book.pythontips.com/en/latest/decorators.html) **74** | — |
| [CI/CD and service deployment](../docs/reading/development-interfaces.md) | [CS50 · Testing, CI/CD and Docker](https://cs50.harvard.edu/web/2020/notes/7/) **78** | — |

### Earlier offline readings in development

- [Tracking changes in Git](04-changes.md) · 87
- [CS50 · Git](cs50-web-2020-1.md) · 86
- [Analyzing patient data](02-numpy.md) · 85
- [Defensive programming](10-defensive.md) · 86
- [A Simple Web Server](web-server.md) · 87

## Computer vision

| Topic and course notes | Earlier candidates | Newly reviewed |
|---|---|---|
| [Fourier transforms](../docs/reading/cv-filtering.md) | — | [An interactive guide to the Fourier transform](https://betterexplained.com/articles/an-interactive-guide-to-the-fourier-transform/) **90** |
| [Normalized correlation and morphology](../docs/reading/cv-filtering.md) | [Morphological operations (scikit-image)](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/3_morphological_operations.ipynb) **83** · [Morphological operations (OpenCV)](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_imgproc/py_morphological_ops/py_morphological_ops.markdown) **82** | — |
| [Epipolar geometry and homographies](../docs/reading/cv-geometry.md) | [Epipolar geometry](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_calib3d/py_epipolar_geometry/py_epipolar_geometry.markdown) **82** | [Homography examples using OpenCV](https://learnopencv.com/homography-examples-using-opencv-python-c/) **87** |
| [Harris, SIFT and robust matching](../docs/reading/cv-matching-motion.md) | [Image registration and stitching with ORB and RANSAC](https://peerj.com/articles/453/) **84** · [Introduction to SIFT](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_features/py_sift_intro/py_sift_intro.markdown) **83** · [Harris corners](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_features/py_features_harris/py_features_harris.markdown) **81** · [Panoramic image stitcher with SIFT](https://github.com/guilhermetiaki/panorama) **73** | — |

### Earlier offline readings in computer vision

- [Fourier transforms](fourier-transform.md) · 85
- [Hough line detection](houghlines.md) · 86
- [Camera calibration](calibration.md) · 86
- [Optical flow](optical-flow.md) · 85

## Machine learning

| Topic and course notes | Earlier candidates | Newly reviewed |
|---|---|---|
| [Datasets and learning paradigms](../docs/reading/ml-foundations.md) · [Offline primer](ml-datasets-and-paradigms.md) | [Datasets and kinds of machine learning](https://classic.d2l.ai/chapter_introduction/index.html#data) **76** | [What is machine learning?](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) **72** |
| [MLE and MAP](../docs/reading/ml-foundations.md) | — | [Full explanation of MLE, MAP and Bayesian inference](https://medium.com/data-science/full-explanation-of-mle-map-and-bayesian-inference-1db9a7fb1d2b) **86** |
| [Dataset bias and drift audits](../docs/reading/ml-bias-validation.md) | [Distribution shift](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_linear-classification/environment-and-distribution-shift.md) **83** | [Types of bias](types-of-bias.md) ([source](https://developers.google.com/machine-learning/crash-course/fairness/types-of-bias)) **58** |
| [Regression loss, metrics and calibration](../docs/reading/ml-metrics.md) | [Regression metrics](https://inria.github.io/scikit-learn-mooc/python_scripts/metrics_regression.html) **82** | [Linear regression loss](regression-loss.md) ([source](https://developers.google.com/machine-learning/crash-course/linear-regression/loss)) **88** · [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html) **80** |
| [Gaussian discriminants and kernel regression](../docs/reading/ml-generative-neighbors.md) | — | [Linear and quadratic discriminant analysis with covariance ellipsoids](https://scikit-learn.org/stable/auto_examples/classification/plot_lda_qda.html) **82** |
| [Boosting libraries, voting and stacking](../docs/reading/ml-trees-ensembles.md) | — | [Ensemble learning with stacking, blending and voting](https://medium.com/data-science/ensemble-learning-stacking-blending-voting-b37737c4f483) **80** |
| [Density, hierarchical and spectral clustering](../docs/reading/ml-unsupervised.md) | — | [Clustering in scikit-learn](https://scikit-learn.org/stable/modules/clustering.html) **80** |

### Earlier offline readings in machine learning

- [Building a numerical pipeline](02-numerical-pipeline-introduction.md) · 87
- [Object Detection: mean Average Precision (mAP)](object-detection-mean-average-precision.md) · 86

## Deep learning

| Topic and course notes | Earlier candidates | Newly reviewed |
|---|---|---|
| [Efficient models, receptive fields and stride for small objects](../docs/reading/dl-feature-maps.md) · [CNNs](../docs/reading/dl-cnns.md) | — | [Computing receptive fields of convolutional neural networks](receptive-fields.md) ([source](https://distill.pub/2019/computing-receptive-fields/)) **90** · [Across the CNNVerse](https://srini-anirudh.github.io/blogs/across-the-cnnverse/) **92** · [What is the receptive field in deep learning?](https://theaisummer.com/receptive-field/) **80** |
| [LSTMs and video sequences](../docs/reading/dl-sequences.md) | — | [Understanding LSTM networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) **89** |
| [ViT patch sequences](../docs/reading/dl-vit.md) | [Vision Transformers (UvA)](https://github.com/phlippe/uvadlc_notebooks/blob/c7d9e18f42fee53bc8925f08ec2358371b1e9200/docs/tutorial_notebooks/tutorial15/Vision_Transformer.ipynb) **83** · [ViT image classifier](https://naokishibuya.github.io/blog/2022-11-02-vit-vision-transformer-image-classifier-2020/) **76** | [Image classification with Vision Transformer](https://keras.io/examples/vision/image_classification_with_vision_transformer/) **80** |
| [DETR, set prediction, matching and query bottlenecks](../docs/reading/dl-detection-head.md) | [Detection Transformer](https://blogs.mayankpratapsingh.in/chapters/detection-transformer) **89** · [The Annotated DETR](https://amaarora.github.io/posts/2021-07-26-annotateddetr.html) **86** · [DETR (Shibuya)](https://naokishibuya.github.io/blog/2022-10-30-detr-object-detection-with-transformers-2020/) **84** | [DETR (Transformers for Object Detection)](https://medium.com/data-science/detr-transformers-for-object-detection-a8b3327b737a) **77** |
| [Face embeddings, triplet loss and DINO pretraining](../docs/reading/dl-self-supervision.md) · [Detection](../docs/reading/dl-detection.md) | [Image similarity with a triplet loss](https://keras.io/examples/vision/siamese_network/) **79** | — |
| [GANs](../docs/reading/dl-generative.md) | [Generative models (CS231n)](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/generative-models.md) **82** | [Overview of GAN structure](https://developers.google.com/machine-learning/gan/gan_structure) **73** |
| [Optional camera pose](../docs/reading/dl-3d.md) | — | — |
| [Open-vocabulary localization](../docs/reading/dl-vision-language.md) | [YOLOE-26](https://github.com/openvinotoolkit/openvino_notebooks/blob/bc29c38ca6443a097ca8c98ced4013710c880165/notebooks/yolov26-optimization/yoloe-26-open-vocabulary.ipynb) **79** · [OWL-ViT](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/chapters/en/unit4/multimodal-models/clip-and-relatives/owl_vit.mdx) **66** | [Zero-shot object detection](https://huggingface.co/docs/transformers/v4.38.1/en/tasks/zero_shot_object_detection) **77** |
| [Approximate nearest-neighbor indexes](../docs/reading/dl-retrieval.md) | [HNSW in Faiss](https://github.com/pinecone-io/examples/blob/22ceec40536f29bbe192625493b6ad2474d0a423/learn/search/faiss-ebook/hnsw-faiss/hnsw_faiss.ipynb) **76** | [Hierarchical navigable small worlds](https://www.pinecone.io/learn/series/faiss/hnsw/) **89** |
| [Standalone inference and handover](../docs/reading/dl-deployment.md) | — | [Introduction to ONNX](https://docs.pytorch.org/tutorials/beginner/onnx/intro_onnx.html) **41** |

Redistribution permission remains unverified for *Detection Transformer* and *The Annotated DETR*.

### Earlier offline readings in deep learning

- [Input and output channels](channels.md) · 87
- [Grad-CAM class activation maps](grad-cam.md) · 86
- [Long short-term memory](lstm.md) · 85
- [Temporal Convolutional Networks](temporal-convolutional-networks.md) · 85
- [The Illustrated BERT](illustrated-bert.md) · 85
- [Anchor boxes](anchor.md) · 86
- [RetinaNet: One-stage Detector + Focal Loss (2017)](retinanet-focal-loss.md) · 85
- [Fine-tuning YOLOv5 on dogs and cats](yolov5-transfer-learning-dogs-cats.md) · 85
- [DINOv2 patch features and a linear segmentation head](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md) · 87
- [Inference with Mask2Former](tutorial-inference-with-mask2former.md) · 85
- [Metric and Relative Monocular Depth Estimation: An Overview. Fine-Tuning Depth Anything V2 👐 📚](monocular-depth-estimation.md) · 85
- [Deep autoencoders](uva-ae-cifar10.md) · 87
- [VAE: Variational Auto-Encoder (2013)](vae-2013.md) · 86
- [CLIP and zero-shot classification](clip-2103.md) · 85
- [Searching product reviews with text and images](multimodal-retrieval-amazon-reviews.md) · 86

The [AI Coding Dictionary](ai-coding-dictionary.md) includes a local glossary and links to the original entries. Permission to redistribute the full dictionary text remains unverified.
