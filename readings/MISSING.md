# Reading gaps and candidate scores

[Reading order](README.md) · [Syllabus coverage](COVERAGE.md) · [Full review log](REVIEWS.md)

Each score is the median of three reviews out of 100. The reading order uses a cutoff of **88** for scored selections. Receptive fields require **90**. The Fourier and CNN demos need the live websites. The LSTM, HNSW and DETR articles that clear the cutoff still lack verified redistribution permission. Course references can also appear below the cutoff.

Open a topic for the course notes. The tables include newly filled gaps for comparison and link to candidate readings, which may cover only part of a topic. The lists below each table link to offline readings from the previous selection that scored below 88.

## Jay Alammar follow-up

[Neural networks](basics.html) **93** → [feedforward networks](feedforward.html) **81** · [Attention](attention.html) **90** → [Transformer](illustrated-transformer.html) **90** → [GPT-2](illustrated-gpt2.html) **92** · [Pandas](gentle-visual-intro-to-data-analysis-python-pandas.html) **80** · [Explainable AI](explainable-ai.html) **52** · [GPT-3](https://jalammar.github.io/how-gpt3-works-visualizations-animations/) **82** (external).

## Newly available offline

[Pro Git · Recording changes](git-recording.md) **89** · [Introducing scikit-learn](introducing-sklearn.md) **92** · [Maximum likelihood and regularization](maximum-likelihood.md) **88** · [Importance of Feature Scaling](ml-scaling.md) **91** · [Demo of HDBSCAN clustering algorithm](ml-hdbscan.md) **88** · [A PyTorch tutorial to object detection](dl-ssd.md) **92** · [Replicating a vision transformer in PyTorch](dl-vit.md) **88** · [Why build a network this way?](architecture-choices.md) **93**

[Latest candidate links and scores](#latest-candidate-links-and-scores) · [All three reviews](REVIEWS.md#other-candidates-from-the-replacement-search)

The earlier tables below preserve the search history. A replacement may teach only part of the former reading. For example, feature scaling explains one pipeline step, and the SSD reading covers anchor matching without demonstrating YOLO fine-tuning.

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

- [Tracking changes in Git](04-changes.md) · 87 → [Pro Git · Recording changes](git-recording.md) **89**
- [CS50 · Git](cs50-web-2020-1.md) · 86 → [Pro Git · Recording changes](git-recording.md) **89**
- [Analyzing patient data](02-numpy.md) · 85 → [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) **86** · [Jake VanderPlas · Counting rainy days](https://jakevdp.github.io/PythonDataScienceHandbook/02.06-boolean-arrays-and-masks.html) **85**
- [Defensive programming](10-defensive.md) · 86 → [CS50P · Unit tests](https://cs50.harvard.edu/python/notes/5/) **76**
- [A Simple Web Server](web-server.md) · 87 → [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) **83**

## Computer vision

| Topic and course notes | Earlier candidates | Newly reviewed |
|---|---|---|
| [Fourier transforms](../docs/reading/cv-filtering.md) | — | [An interactive guide to the Fourier transform](https://betterexplained.com/articles/an-interactive-guide-to-the-fourier-transform/) **90** |
| [Normalized correlation and morphology](../docs/reading/cv-filtering.md) | [Morphological operations (scikit-image)](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/3_morphological_operations.ipynb) **83** · [Morphological operations (OpenCV)](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_imgproc/py_morphological_ops/py_morphological_ops.markdown) **82** | — |
| [Epipolar geometry and homographies](../docs/reading/cv-geometry.md) | [Epipolar geometry](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_calib3d/py_epipolar_geometry/py_epipolar_geometry.markdown) **82** | [Homography examples using OpenCV](https://learnopencv.com/homography-examples-using-opencv-python-c/) **87** |
| [Harris, SIFT and robust matching](../docs/reading/cv-matching-motion.md) | [Image registration and stitching with ORB and RANSAC](https://peerj.com/articles/453/) **84** · [Introduction to SIFT](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_features/py_sift_intro/py_sift_intro.markdown) **83** · [Harris corners](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_features/py_features_harris/py_features_harris.markdown) **81** · [Panoramic image stitcher with SIFT](https://github.com/guilhermetiaki/panorama) **73** | — |

### Earlier offline readings in computer vision

- [Fourier transforms](fourier-transform.md) · 85 → [MIT · Fourier analysis](https://visionbook.mit.edu/image_processing_fourier.html) **89**
- [Hough line detection](houghlines.md) · 86 → [Straight line Hough transform](https://scikit-image.org/docs/stable/auto_examples/edges/plot_line_hough_transform.html) **73**
- [Camera calibration](calibration.md) · 86 → [MIT · Camera modeling and calibration](https://visionbook.mit.edu/imaging_geometry.html) **86**
- [Optical flow](optical-flow.md) · 85 → [MIT · Optical flow estimation](https://visionbook.mit.edu/optical_flow.html) **91**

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

- [Building a numerical pipeline](02-numerical-pipeline-introduction.md) · 87 → [Importance of Feature Scaling](ml-scaling.md) **91** · [Column transformer with mixed types](https://scikit-learn.org/stable/auto_examples/compose/plot_column_transformer_mixed_types.html) **72**
- [Object Detection: mean Average Precision (mAP)](object-detection-mean-average-precision.md) · 86 → [mAP at one IoU threshold versus ten](https://blog.roboflow.com/map-0-5-vs-map-0-5-0-95/) **82**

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

- [Input and output channels](channels.md) · 87 → [Why build a network this way?](architecture-choices.md) **93**
- [Grad-CAM class activation maps](grad-cam.md) · 86 → [May the best explanation win](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb) **85**
- [Long short-term memory](lstm.md) · 85 → [Video classification with a CNN–RNN](https://keras.io/examples/vision/video_classification/) **66** · [Convolutional LSTM](https://keras.io/examples/vision/conv_lstm/) **74**
- [Temporal Convolutional Networks](temporal-convolutional-networks.md) · 85 → [Keras TCN and dilated receptive fields](https://github.com/philipperemy/keras-tcn/blob/master/README.md) **80**
- [The Illustrated BERT](illustrated-bert.md) · 85 → [BertViz attention heads and neurons](https://github.com/jessevig/bertviz/blob/master/README.md) **80**
- [Anchor boxes](anchor.md) · 86 → [A PyTorch tutorial to object detection](dl-ssd.md) **92**
- [RetinaNet: One-stage Detector + Focal Loss (2017)](retinanet-focal-loss.md) · 85 → [EfficientDet and BiFPN](https://research.google/blog/efficientdet-towards-scalable-and-efficient-object-detection/) **74**
- [Fine-tuning YOLOv5 on dogs and cats](yolov5-transfer-learning-dogs-cats.md) · 85 → [Ultralytics fine-tuning guide](https://github.com/ultralytics/ultralytics/blob/main/docs/en/guides/finetuning-guide.md) **71**
- [DINOv2 patch features and a linear segmentation head](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md) · 87 → [DINOv2 explained](https://storrs.io/dinov2-explained/) **54** · [Emerging properties of self-supervised vision transformers](https://mchromiak.github.io/articles/2021/May/03/DINO-Emerging-Properties-in-Self-Supervised-Vision-Transformers/) **78**
- [Inference with Mask2Former](tutorial-inference-with-mask2former.md) · 85 → [From pixels to masks](https://medium.com/data-science-collective/from-pixels-to-masks-understanding-mask2former-step-by-step-a1e2bc1ecca1) (unscored, access blocked)
- [Metric and Relative Monocular Depth Estimation: An Overview. Fine-Tuning Depth Anything V2 👐 📚](monocular-depth-estimation.md) · 85 → [Canva’s depth map walkthrough](https://www.canva.dev/blog/engineering/going-deeper-with-depth-maps/) **88** · [MIT Vision Book on learning 3D](https://visionbook.mit.edu/3d_learning.html) **89**
- [Deep autoencoders](uva-ae-cifar10.md) · 87 → [Intro to Autoencoders](https://www.tensorflow.org/tutorials/generative/autoencoder) **86**
- [VAE: Variational Auto-Encoder (2013)](vae-2013.md) · 86 → [Convolutional Variational Autoencoder](https://www.tensorflow.org/tutorials/generative/cvae) **64** · [From Autoencoder to Beta-VAE](https://lilianweng.github.io/posts/2018-08-12-vae/) **82**
- [CLIP and zero-shot classification](clip-2103.md) · 85 → [OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP/blob/b91c86b94911a14ac3309f1fcd3e1953616e8da3/README.md) **65**
- [Searching product reviews with text and images](multimodal-retrieval-amazon-reviews.md) · 86 → [OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP/blob/b91c86b94911a14ac3309f1fcd3e1953616e8da3/README.md) **65**

The [AI Coding Dictionary](ai-coding-dictionary.md) includes a local glossary and links to the original entries. Permission to redistribute the full dictionary text remains unverified.

## Latest candidate links and scores

Every scored item has three reviews. A link to a local reading identifies an accepted edition. External links are for source review only. A blank score means the page was inaccessible or only an index.

The [MIT Vision Book terms](https://visionbook.mit.edu/copyright.html) cover the complete work and exclude some third-party material. Individual chapters remain external. The [microscopy book](https://bioimagebook.github.io/chapters/0-preamble/license.html) excludes source images from its blanket grant. Redistribution of the Canva article also remains unverified.

### Development and computer vision

| Topic | Candidate and median | Status |
|---|---|---|
| OpenShift workspace and virtual environments | [Red Hat OpenShift Dev Spaces user guide](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.28/pdf/user_guide/Red_Hat_OpenShift_Dev_Spaces-3.28-User_guide-en-US.pdf#page=10) — | Full article unavailable |
| OpenShift workspace and virtual environments | [Python virtual environments](https://docs.python.org/3/tutorial/venv.html) **72** | Below 88 |
| Packaging and distribution | [PyPA · Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) **76** | Below 88 |
| Reviewing implementation and tests | [Google · What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) **59** | Below 88 |
| Type hints and decorators | [Real Python · Type checking](https://realpython.com/python-type-checking/) — | Full article unavailable |
| Type hints and decorators | [Primer on Python decorators](https://realpython.com/primer-on-python-decorators/) — | Full article unavailable |
| Type hints and decorators | [Mike Huls · Turning a function into a decorator](https://medium.com/data-science/turn-your-python-function-into-a-decorator-with-one-line-of-code-1ebd738f31c0) — | Full article unavailable |
| CI/CD and deployment | [The Turing Way · Continuous integration](https://book.the-turing-way.org/reproducible-research/ci/) **56** | Below 88 |
| CI/CD and deployment | [FastAPI · Deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/) **77** | Below 88 |
| Git workflow | [Pro Git · Recording changes](git-recording.md) **89** | Offline |
| NumPy data analysis | [Jake VanderPlas · Counting rainy days](https://jakevdp.github.io/PythonDataScienceHandbook/02.06-boolean-arrays-and-masks.html) **85** | Below 88 |
| Defensive programming | [CS50P · Unit tests](https://cs50.harvard.edu/python/notes/5/) **76** | Below 88 |
| Defensive programming | [MIT · Debugging and profiling](https://missing.csail.mit.edu/2026/debugging-profiling/) **78** | Below 88 |
| Implementing a web server | [MDN · Django web application framework](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django) — | Index only |
| Fourier analysis | [MIT · Fourier analysis](https://visionbook.mit.edu/image_processing_fourier.html) **89** | External only |
| Normalized cross-correlation | [scikit-image · Template matching](https://scikit-image.org/docs/stable/auto_examples/features_detection/plot_template.html) **70** | Below 88 |
| Epipolar geometry | [MIT · Stereo vision](https://visionbook.mit.edu/3d_scene_understanding_stereo.html) **91** | External only |
| Keypoints and robust matching | [scikit-image · Robust matching using RANSAC](https://scikit-image.org/docs/stable/auto_examples/transform/plot_matching.html) **75** | Below 88 |
| Keypoints and robust matching | [SIFT detection and matching](https://scikit-image.org/docs/stable/auto_examples/features_detection/plot_sift.html) **62** | Below 88 |
| Camera calibration | [MIT · Camera modeling and calibration](https://visionbook.mit.edu/imaging_geometry.html) **86** | Below 88 |
| Optical flow | [MIT · Optical flow estimation](https://visionbook.mit.edu/optical_flow.html) **91** | External only |
| Optical flow | [scikit-image · Registering images with optical flow](https://scikit-image.org/docs/stable/auto_examples/registration/plot_opticalflow.html) **72** | Below 88 |
| Git snapshots and staging | [What is Git?](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F) **84** | Below 88 |
| Container images and environments | [Containers](https://book.the-turing-way.org/reproducible-research/renv/renv-containers/) **74** | Below 88 |
| Array shape, indexing and manipulation | [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) **86** | Below 88 |
| Erosion, dilation and morphology | [Morphological operations](https://bioimagebook.github.io/chapters/2-processing/5-morph/morph.html) **92** | External only |
| Hough line detection | [Straight line Hough transform](https://scikit-image.org/docs/stable/auto_examples/edges/plot_line_hough_transform.html) **73** | Below 88 |
| HTTP, servers and requests | [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) **83** | Below 88 |

### Machine learning and representation learning

| Topic | Candidate and median | Status |
|---|---|---|
| Datasets and machine learning tasks | [Introducing scikit-learn](introducing-sklearn.md) **92** | Offline |
| Datasets and machine learning tasks | [Self-supervised learning](https://ai.meta.com/blog/self-supervised-learning-the-dark-matter-of-intelligence/) **79** | Below 88 |
| Datasets and machine learning tasks | [Reinforcement learning](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) **75** | Below 88 |
| Numerical pipelines | [Column transformer with mixed types](https://scikit-learn.org/stable/auto_examples/compose/plot_column_transformer_mixed_types.html) **72** | Below 88 |
| MLE and MAP | [Maximum likelihood and regularization](maximum-likelihood.md) **88** | Offline |
| Dataset drift | [Monitoring ML pipelines](https://developers.google.com/machine-learning/crash-course/production-ml-systems/monitoring) **78** | Below 88 |
| Calibration and error metrics | [Calibration with isotonic and sigmoid regression](https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration.html) **70** | Below 88 |
| Detection metrics | [mAP at one IoU threshold versus ten](https://blog.roboflow.com/map-0-5-vs-map-0-5-0-95/) **82** | Below 88 |
| Discriminants and nonlinear regression | [Linear discriminant analysis in high dimensions](https://scikit-learn.org/stable/auto_examples/classification/plot_lda.html) **59** | Below 88 |
| Discriminants and nonlinear regression | [Kernel regression](https://opencaml.github.io/descriptions/kernelRegression.html) — | Index only |
| Boosting and voting | [Histogram gradient boosting in practice](https://scikit-learn.org/stable/auto_examples/ensemble/plot_hgbt_regression.html) **84** | Below 88 |
| Boosting and voting | [Voting decision regions](https://scikit-learn.org/stable/auto_examples/ensemble/plot_voting_decision_regions.html) **81** | Below 88 |
| Hierarchical and spectral clustering | [Ward clustering on coins](https://scikit-learn.org/stable/auto_examples/cluster/plot_coin_ward_segmentation.html) **62** | Below 88 |
| Hierarchical and spectral clustering | [Spectral clustering on coins](https://scikit-learn.org/stable/auto_examples/cluster/plot_coin_segmentation.html) **64** | Below 88 |
| GANs | [PyTorch DCGAN tutorial](https://docs.pytorch.org/tutorials/beginner/dcgan_faces_tutorial.html) **86** | Below 88 |
| Autoencoders and VAEs | [From Autoencoder to Beta-VAE](https://lilianweng.github.io/posts/2018-08-12-vae/) **82** | Below 88 |
| Approximate nearest neighbors | [Elasticsearch HNSW graph performance](https://www.elastic.co/search-labs/blog/hnsw-graph) **83** | Below 88 |
| Learning paradigms | [What Is Machine Learning?](https://jakevdp.github.io/PythonDataScienceHandbook/05.01-what-is-machine-learning.html) **87** | Below 88 |
| Autoencoders | [Intro to Autoencoders](https://www.tensorflow.org/tutorials/generative/autoencoder) **86** | Below 88 |
| VAEs | [Convolutional Variational Autoencoder](https://www.tensorflow.org/tutorials/generative/cvae) **64** | Below 88 |
| Density and hierarchical clustering | [Demo of HDBSCAN clustering algorithm](ml-hdbscan.md) **88** | Offline |
| Numerical pipelines | [Importance of Feature Scaling](ml-scaling.md) **91** | Offline |
| Probability calibration | [Probability Calibration curves](https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html) **84** | Below 88 |
| Ensemble stacking | [Combine predictors using stacking](https://scikit-learn.org/stable/auto_examples/ensemble/plot_stack_predictors.html) **78** | Below 88 |

### Deep learning

| Topic | Candidate and median | Status |
|---|---|---|
| Efficient blocks and channel mixing | [MobileNetV2 and inverted residuals](https://research.google/blog/mobilenetv2-the-next-generation-of-on-device-computer-vision-networks/) **65** | Below 88 |
| Efficient blocks and channel mixing | [MIT Vision Book on convolutional networks](https://visionbook.mit.edu/convolutional_neural_nets.html) **95** | External only |
| Stride and small-object detection | [EfficientDet and BiFPN](https://research.google/blog/efficientdet-towards-scalable-and-efficient-object-detection/) **74** | Below 88 |
| LSTMs and video sequences | [Video classification with a CNN–RNN](https://keras.io/examples/vision/video_classification/) **66** | Below 88 |
| LSTMs and video sequences | [Convolutional LSTM](https://keras.io/examples/vision/conv_lstm/) **74** | Below 88 |
| Temporal convolutions | [Keras TCN and dilated receptive fields](https://github.com/philipperemy/keras-tcn/blob/master/README.md) **80** | Below 88 |
| BERT | [BertViz attention heads and neurons](https://github.com/jessevig/bertviz/blob/master/README.md) **80** | Below 88 |
| DETR and matching | [DETR from scratch](https://github.com/jpoberhauser/vision-transformers-and-ssl/blob/main/module2_detection_segmentation_tracking/001_detr_from_scratch.ipynb) **82** | Matching explanation needs correction |
| RetinaNet, FPN and focal loss | [Jonathan Hui on single-shot detectors](https://jonathan-hui.medium.com/what-do-we-learn-from-single-shot-object-detectors-ssd-yolo-fpn-focal-loss-3888677c5f4d) — | Full article unavailable |
| YOLO fine-tuning | [Ultralytics fine-tuning guide](https://github.com/ultralytics/ultralytics/blob/main/docs/en/guides/finetuning-guide.md) **71** | Below 88 |
| Face embeddings | [FaceNet and triplet loss](https://medium.com/analytics-vidhya/introduction-to-facenet-a-unified-embedding-for-face-recognition-and-clustering-dbdac8e6f02) — | Full article unavailable |
| DINO and DINOv2 patch features | [DINOv2 explained](https://storrs.io/dinov2-explained/) **54** | Incorrect masked-patch explanation |
| DINO and DINOv2 patch features | [Emerging properties of self-supervised vision transformers](https://mchromiak.github.io/articles/2021/May/03/DINO-Emerging-Properties-in-Self-Supervised-Vision-Transformers/) **78** | Below 88 |
| Mask2Former | [From pixels to masks](https://medium.com/data-science-collective/from-pixels-to-masks-understanding-mask2former-step-by-step-a1e2bc1ecca1) — | Full article unavailable |
| Monocular depth | [Canva’s depth map walkthrough](https://www.canva.dev/blog/engineering/going-deeper-with-depth-maps/) **88** | External only |
| Monocular depth | [MIT Vision Book on learning 3D](https://visionbook.mit.edu/3d_learning.html) **89** | External only |
| Open-vocabulary localization | [F-VLM and frozen encoders](https://research.google/blog/f-vlm-open-vocabulary-object-detection-upon-frozen-vision-and-language-models/) **79** | Below 88 |
| SSD, anchor boxes, fine-scale objects and detection tradeoffs | [A PyTorch tutorial to object detection](dl-ssd.md) **92** | Offline |
| ViT patch embeddings and channels | [Replicating a vision transformer in PyTorch](dl-vit.md) **88** | Offline |
| Inference latency, model size and deployment | [PyTorch Model Deployment](https://github.com/mrdbourke/pytorch-deep-learning/blob/a16552001d963d078390d5bbdfc321e7e7c94bd1/09_pytorch_model_deployment.ipynb) **84** | Below 88 |
| Grad-CAM attribution metrics and tuning | [May the best explanation win](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb) **85** | Below 88 |
| Triplet loss, face embeddings and negative mining | [Siamese and triplet learning with online pair/triplet mining](https://github.com/adambielski/siamese-triplet/blob/0c719f9e8f59fa386e8c59d10b2ddde9fac46276/README.md) **78** | Below 88 |
| CLIP, text and image search | [OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP/blob/b91c86b94911a14ac3309f1fcd3e1953616e8da3/README.md) **65** | Below 88 |
