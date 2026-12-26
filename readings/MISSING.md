# Reading gaps and candidate scores

[Reading order](README.md) · [Syllabus coverage](COVERAGE.md) · [Full review log](REVIEWS.md)

The [reading order](README.md) lists assigned material. This page tracks gaps in offline coverage. Each score is the median of three reviews. The cutoff is **88**, or **90** for receptive fields and the architecture lesson. A passing score alone does not establish permission to redistribute a complete article.

## Passing candidates still outside the syllabus

The [MIT Vision Book terms](https://visionbook.mit.edu/copyright.html) apply to the complete work. The five individual chapters below remain external. The [microscopy book license](https://bioimagebook.github.io/chapters/0-preamble/license.html) excludes third-party microscopy images. The remaining articles lack verified redistribution permission.

| Candidate | Median | Coverage or blocker |
|---|---:|---|
| [MIT · Fourier analysis](https://visionbook.mit.edu/image_processing_fourier.html) | 89 | Covered by the interactive Fourier guide |
| [MIT · Stereo vision](https://visionbook.mit.edu/3d_scene_understanding_stereo.html) | 91 | Covered by Multiple View Geometry |
| [MIT · Optical flow estimation](https://visionbook.mit.edu/optical_flow.html) | 91 | Optical flow remains in the course notes |
| [MIT Vision Book on convolutional networks](https://visionbook.mit.edu/convolutional_neural_nets.html) | 95 | Efficient blocks and channel mixing |
| [MIT Vision Book on learning 3D](https://visionbook.mit.edu/3d_learning.html) | 89 | Monocular depth |
| [Morphological operations](https://bioimagebook.github.io/chapters/2-processing/5-morph/morph.html) | 92 | Third-party microscopy images and a missing first figure in the source |
| [Canva’s depth map walkthrough](https://www.canva.dev/blog/engineering/going-deeper-with-depth-maps/) | 88 | Monocular depth |
| [Across the CNNVerse](https://srini-anirudh.github.io/blogs/across-the-cnnverse/) | 92 | Influence within the receptive field |
| [Understanding LSTM networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) | 89 | Sequence models |
| [Detection Transformer](https://blogs.mayankpratapsingh.in/chapters/detection-transformer) | 89 | DETR and matching |
| [Hierarchical navigable small worlds](https://www.pinecone.io/learn/series/faiss/hnsw/) | 89 | Approximate nearest neighbors |

## Introductory development readings

- **Basic Linux commands.** [Working with Files and Directories](https://swcarpentry.github.io/shell-novice/03-create.html) scored **86**. [MDN’s command line crash course](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line) scored **76**. [GPU monitoring](https://scicomp.aalto.fi/triton/tut/gpu/#monitoring-efficient-use-of-gpus) scored **65** and does not teach filesystem commands. [Offline exercise](research-shell.html)
- **FastAPI for ML.** [Yan Lin’s classification endpoint](https://blog.yanlincs.com/ai-system/ai-api-server/#plugging-ai-models-into-endpoints) scored **87**. It assumes prior client and server setup. [JetBrains](https://blog.jetbrains.com/pycharm/2024/09/how-to-use-fastapi-for-machine-learning/) scored **81** and [DTU’s Creating APIs](https://github.com/SkafteNicki/dtu_mlops/blob/main/s7_deployment/apis.md#creating-apis) scored **74**. [Offline exercise with Python requests](research-api.html)

## Remaining topics and candidates

The [coverage table](COVERAGE.md) links to course notes and assigned readings. These candidates address remaining topics or parts of them. A dash means the article could not be reviewed. Earlier attempts and all three scores remain in the [review log](REVIEWS.md).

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
| NumPy data analysis | [Jake VanderPlas · Counting rainy days](https://jakevdp.github.io/PythonDataScienceHandbook/02.06-boolean-arrays-and-masks.html) **85** | Below 88 |
| Defensive programming | [CS50P · Unit tests](https://cs50.harvard.edu/python/notes/5/) **76** | Below 88 |
| Defensive programming | [MIT · Debugging and profiling](https://missing.csail.mit.edu/2026/debugging-profiling/) **78** | Below 88 |
| Normalized cross-correlation | [scikit-image · Template matching](https://scikit-image.org/docs/stable/auto_examples/features_detection/plot_template.html) **70** | Below 88 |
| Keypoints and robust matching | [scikit-image · Robust matching using RANSAC](https://scikit-image.org/docs/stable/auto_examples/transform/plot_matching.html) **75** | Below 88 |
| Keypoints and robust matching | [SIFT detection and matching](https://scikit-image.org/docs/stable/auto_examples/features_detection/plot_sift.html) **62** | Below 88 |
| Optical flow | [scikit-image · Registering images with optical flow](https://scikit-image.org/docs/stable/auto_examples/registration/plot_opticalflow.html) **72** | Below 88 |
| Container images and environments | [Containers](https://book.the-turing-way.org/reproducible-research/renv/renv-containers/) **74** | Below 88 |
| Array shape, indexing and manipulation | [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) **86** | Below 88 |
| HTTP, servers and requests | [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) **83** | Below 88 |

### Machine learning and representation learning

| Topic | Candidate and median | Status |
|---|---|---|
| Numerical pipelines | [Column transformer with mixed types](https://scikit-learn.org/stable/auto_examples/compose/plot_column_transformer_mixed_types.html) **72** | Below 88 |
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
| Autoencoders | [Intro to Autoencoders](https://www.tensorflow.org/tutorials/generative/autoencoder) **86** | Below 88 |
| VAEs | [Convolutional Variational Autoencoder](https://www.tensorflow.org/tutorials/generative/cvae) **64** | Below 88 |
| Probability calibration | [Probability Calibration curves](https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html) **84** | Below 88 |
| Ensemble stacking | [Combine predictors using stacking](https://scikit-learn.org/stable/auto_examples/ensemble/plot_stack_predictors.html) **78** | Below 88 |

### Deep learning

| Topic | Candidate and median | Status |
|---|---|---|
| Efficient blocks and channel mixing | [MobileNetV2 and inverted residuals](https://research.google/blog/mobilenetv2-the-next-generation-of-on-device-computer-vision-networks/) **65** | Below 88 |
| Stride and small-object detection | [EfficientDet and BiFPN](https://research.google/blog/efficientdet-towards-scalable-and-efficient-object-detection/) **74** | Below 88 |
| LSTMs and video sequences | [Video classification with a CNN–RNN](https://keras.io/examples/vision/video_classification/) **66** | Below 88 |
| LSTMs and video sequences | [Convolutional LSTM](https://keras.io/examples/vision/conv_lstm/) **74** | Below 88 |
| Temporal convolutions | [Keras TCN and dilated receptive fields](https://github.com/philipperemy/keras-tcn/blob/master/README.md) **80** | Below 88 |
| DETR and matching | [DETR from scratch](https://github.com/jpoberhauser/vision-transformers-and-ssl/blob/main/module2_detection_segmentation_tracking/001_detr_from_scratch.ipynb) **82** | Matching explanation needs correction |
| RetinaNet, FPN and focal loss | [Jonathan Hui on single-shot detectors](https://jonathan-hui.medium.com/what-do-we-learn-from-single-shot-object-detectors-ssd-yolo-fpn-focal-loss-3888677c5f4d) — | Full article unavailable |
| YOLO fine-tuning | [Ultralytics fine-tuning guide](https://github.com/ultralytics/ultralytics/blob/main/docs/en/guides/finetuning-guide.md) **71** | Below 88 |
| Face embeddings | [FaceNet and triplet loss](https://medium.com/analytics-vidhya/introduction-to-facenet-a-unified-embedding-for-face-recognition-and-clustering-dbdac8e6f02) — | Full article unavailable |
| DINO and DINOv2 patch features | [DINOv2 explained](https://storrs.io/dinov2-explained/) **54** | Incorrect masked-patch explanation |
| DINO and DINOv2 patch features | [Emerging properties of self-supervised vision transformers](https://mchromiak.github.io/articles/2021/May/03/DINO-Emerging-Properties-in-Self-Supervised-Vision-Transformers/) **78** | Below 88 |
| Mask2Former | [From pixels to masks](https://medium.com/data-science-collective/from-pixels-to-masks-understanding-mask2former-step-by-step-a1e2bc1ecca1) — | Full article unavailable |
| Open-vocabulary localization | [F-VLM and frozen encoders](https://research.google/blog/f-vlm-open-vocabulary-object-detection-upon-frozen-vision-and-language-models/) **79** | Below 88 |
| Inference latency, model size and deployment | [PyTorch Model Deployment](https://github.com/mrdbourke/pytorch-deep-learning/blob/a16552001d963d078390d5bbdfc321e7e7c94bd1/09_pytorch_model_deployment.ipynb) **84** | Below 88 |
| Grad-CAM attribution metrics and tuning | [May the best explanation win](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb) **85** | Below 88 |
| Triplet loss, face embeddings and negative mining | [Siamese and triplet learning with online pair/triplet mining](https://github.com/adambielski/siamese-triplet/blob/0c719f9e8f59fa386e8c59d10b2ddde9fac46276/README.md) **78** | Below 88 |
| CLIP, text and image search | [OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP/blob/b91c86b94911a14ac3309f1fcd3e1953616e8da3/README.md) **65** | Below 88 |
