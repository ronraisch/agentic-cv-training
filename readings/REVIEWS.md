# Reading reviews

[Reading index](README.md) · [Syllabus coverage](COVERAGE.md) · [How the four examples shaped the rubric](../docs/decisions/illustrated-reading.md)

Three independent AI reviewers examined the headings and images first, then assessed the reading and its examples. For the original audit, scores apply to the linked reading’s **offline edition** at the [reviewed revision](https://github.com/ronraisch/agentic-cv-training/tree/da356832d990eed796c5b9d61dd56402ab7de008/readings), including course adaptations. For the five gap candidates the panel reviewed the linked originals. The review measures teaching quality. It does not certify every technical claim or reproduce every experiment.

[Scope, component scores and individual observations](source-reviews.json) · [Earlier reviews](https://github.com/ronraisch/agentic-cv-training/blob/da356832d990eed796c5b9d61dd56402ab7de008/readings/REVIEWS.md) · [Earlier source panels](https://github.com/ronraisch/agentic-cv-training/blob/da356832d990eed796c5b9d61dd56402ab7de008/readings/source-reviews.json)

Use the median of three totals. The cutoff is 88, raised to 90 for receptive fields and architecture choices. At least two reviewers must confirm topic fit. Median minimums are 16/20 each for intuition and visual teaching, 12/15 for rigor and 8/10 for following the sequence from headings and visuals alone. An incomplete panel receives no median.

| Criterion | Points |
|---|---:|
| Intuition | 20 |
| Visual teaching | 20 |
| Narrative | 15 |
| Technical rigor | 15 |
| Speed scrolling | 10 |
| Worked examples | 10 |
| Implementation | 5 |
| Limitations | 5 |

## Review of published alternatives

The same three calibrated reviewers assessed the original sources independently. The three accepted readings appear under Qualified assignments. This table records the rejected alternatives. The packaging score applies to the complete three-chapter path. The separate scores below show how each chapter fared on its own.

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [Jenkins · Multibranch pipeline](https://www.jenkins.io/doc/tutorials/build-a-multibranch-pipeline-project/) | 88 / 89 / 94 | 89 | visuals |
| [Microsoft Learn · Build and deploy Python web apps](https://learn.microsoft.com/en-us/azure/devops/pipelines/ecosystems/python-webapp?view=azure-devops) | 76 / 74 / 71 | 74 | total, topic fit, visuals, rigor, visual sequence |
| [How to package a Python](https://py-pkgs.org/03-how-to-package-a-python) | 84 / 88 / 89 | 88 | visuals |
| [Create a pure Python package](https://www.pyopensci.org/python-package-guide/tutorials/create-python-package.html) | 91 / 88 / 87 | 88 | visuals |
| [Learn about building a Python package](https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-distribution-files-sdist-wheel.html) | 81 / 88 / 87 | 87 | total |
| [Publish your Python package to PyPI](https://www.pyopensci.org/python-package-guide/tutorials/publish-pypi.html) | 82 / 78 / 82 | 82 | total, visuals |

## Python CI/CD review

Three fresh reviewers scored the lane walkthrough at 99 each, the text-heavy API tutorial at 78, 78 and 79, and the GPU page at 71, 73 and 72. All three rejected the GPU page for teaching Linux file commands. The [individual reviews](source-reviews.json) record the calibration and seven candidate paths.

The selected reading pairs GitLab’s first pipeline and dependency diagrams with Mortazavi’s FastAPI project and its pipeline file. Both image builds require the Python tests to pass. The diagnostic job tolerates failed probes. The Lambda alternative also cleared the rubric. GitLab was the preferred platform.

| Alternative | A / B / C | Median | Gates missed or disposition |
|---|---|---:|---|
| [Hands-On GitLab CI/CD](https://agfianf.github.io/blog/2025/04/13/hands-on-gitlab-cicd/) | 83 / 85 / 88 | 85 | total, rigor |
| [Building a Secure CI/CD Pipeline](https://dghostninja.github.io/posts/CI-CD/) | 60 / 63 / 61 | 61 | total, intuition, visuals, rigor |
| [AI Singapore · GitLab CI and FastAPI deployment](https://aisingapore.github.io/ml-project-cookiecutter-gcp/guide-for-user/10-cicd/) | 72 / 70 / 73 | 72 | total, visuals, rigor, visual sequence |
| [DTU · Python CI, Cloud Run and API tests](https://skaftenicki.github.io/dtu_mlops/dev/s5_continuous_integration/github_actions/) | 84 / 86 / 88 | 86 | total |
| [Production GenAI MLOps Platform](https://github.com/TechySan031/Production-GenAI-MLOps-Platform) | 87 / 87 / 91 | 87 | total |
| [Breast Cancer MLOps](https://github.com/Pragyan127/Breast_Cancer_MLOps) | 87 / 88 / 91 | 88 | Pass · alternate platform |

The [previous reading](https://github.com/ronraisch/agentic-cv-training/blob/cd922f815e40cef6ba68cb06b75c6fe75dd86733/readings/ci-deployment.md) used a JavaScript application and is retired.

## Technical caveats

In *The Illustrated Transformer*, the current token need not get the largest attention weight. For a one-hot target, cross-entropy is the negative logarithm of the target probability. TinyTorch’s loop-fusion example estimates memory traffic savings separately from measured runtime. In the regression lesson, a signed residual can be negative, while absolute and squared losses are nonnegative.

## Blind calibration (3)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [Finding Lane Lines on the Road](https://github.com/naokishibuya/car-finding-lane-lines/blob/master/README.md) | 99 / 99 / 99 | 99 | Pass |
| [JetBrains · How to Use FastAPI for Machine Learning](https://blog.jetbrains.com/pycharm/2024/09/how-to-use-fastapi-for-machine-learning/) | 79 / 81 / 78 | 79 | total, visuals, visual sequence |
| [Aalto · Monitoring efficient use of GPUs](https://scicomp.aalto.fi/triton/tut/gpu/#monitoring-efficient-use-of-gpus) | 73 / 74 / 73 | 73 | total, topic fit, visuals, visual sequence |

## Qualified assignments (89)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [Visualizing Git Concepts with D3](https://onlywei.github.io/explain-git-with-d3/) | 90 / 92 / 91 | 91 | Pass |
| [A visual introduction to NumPy](https://jalammar.github.io/visual-numpy/) | 93 / 91 / 92 | 92 | Pass |
| [A gentle visual introduction to pandas](https://jalammar.github.io/gentle-visual-intro-to-data-analysis-python-pandas/) | 91 / 92 / 91 | 91 | Pass |
| [Broadcasting arrays](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/02.05-Computation-on-arrays-broadcasting.ipynb) | 98 / 99 / 96 | 98 | Pass |
| [Writing good code](https://github.com/ronraisch/agentic-cv-training/blob/f72832e320109c67bd1ff294fc13d75916575ddf/docs/reading/good-code.md) | 96 / 89 / 94 | 94 | Pass |
| [Introduction to Digital Images](https://web.stanford.edu/class/cs101/image-1-introduction.html) | 93 / 84 / 89 | 89 | Pass |
| [Vision tasks · what goes in and what comes out](https://d2l.ai/chapter_computer-vision/bounding-box.html) | 97 / 100 / 96 | 97 | Pass |
| [Filtering images, gradients and convolution](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/1_image_filters.ipynb) | 99 / 93 / 96 | 96 | Pass |
| [MIT · Fourier analysis](https://visionbook.mit.edu/image_processing_fourier.html) | 95 / 92 / 95 | 95 | Pass |
| [An Interactive Guide to the Fourier Transform](https://betterexplained.com/articles/an-interactive-guide-to-the-fourier-transform/) | 97 / 97 / 98 | 97 | Pass |
| [Image thresholding](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_imgproc/py_thresholding/py_thresholding.markdown) | 100 / 99 / 100 | 100 | Pass |
| [Morphological filtering](https://scikit-image.org/docs/stable/auto_examples/applications/plot_morphology.html) | 94 / 94 / 97 | 94 | Pass |
| [Hough lines, intuitively](https://github.com/ronraisch/agentic-cv-training/blob/offline-textbook/readings/hough-lines.md) | 100 / 100 / 98 | 100 | Pass |
| [Finding Lane Lines on the Road](https://github.com/naokishibuya/car-finding-lane-lines/blob/master/README.md) | 99 / 99 / 99 | 99 | Pass |
| [Multiple View Geometry — Part 2: Reconstruction and Estimation](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf) | 90 / 88 / 90 | 90 | Pass |
| [MIT · Optical flow estimation](https://visionbook.mit.edu/optical_flow.html) | 98 / 92 / 95 | 95 | Pass |
| [What is machine learning? Examples, features and labels](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) | 96 / 99 / 99 | 99 | Pass |
| [Introducing scikit-learn](https://jakevdp.github.io/PythonDataScienceHandbook/05.02-introducing-scikit-learn.html) | 93 / 94 / 94 | 94 | Pass |
| [Exploring tabular data](https://inria.github.io/scikit-learn-mooc/python_scripts/01_tabular_data_exploration.html) | 97 / 95 / 97 | 97 | Pass |
| [Importance of Feature Scaling](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html) | 99 / 100 / 100 | 100 | Pass |
| [Linear regression · from loss to gradient descent and the quiz](https://developers.google.com/machine-learning/crash-course/linear-regression) | 97 / 95 / 99 | 97 | Pass |
| [Gradient descent · from one weight to many](https://classic.d2l.ai/chapter_optimization/gd.html) | 100 / 100 / 100 | 100 | Pass |
| [In Depth: Linear Regression](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.06-Linear-Regression.ipynb) | 99 / 97 / 98 | 98 | Pass |
| [Maximum likelihood and regularization](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/maximum-likelihood.html) | 95 / 92 / 98 | 95 | Pass |
| [Logistic regression](https://inria.github.io/scikit-learn-mooc/python_scripts/logistic_regression.html) | 93 / 90 / 93 | 93 | Pass |
| [Fairness · from identifying bias to counterfactual fairness](https://developers.google.com/machine-learning/crash-course/fairness) | 98 / 96 / 94 | 96 | Pass |
| [Hyperparameters and model validation](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.03-Hyperparameters-and-Model-Validation.ipynb) | 100 / 97 / 99 | 99 | Pass |
| [Image classification and nearest neighbors](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/classification.md) | 98 / 97 / 97 | 97 | Pass |
| [Naive Bayes](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.05-Naive-Bayes.ipynb) | 93 / 91 / 93 | 93 | Pass |
| [Support vector machines](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.07-Support-Vector-Machines.ipynb) | 100 / 98 / 98 | 98 | Pass |
| [Classification metrics](https://inria.github.io/scikit-learn-mooc/python_scripts/metrics_classification.html) | 100 / 97 / 100 | 100 | Pass |
| [A Comparative Analysis of Object Detection Metrics with a Companion Open-Source Toolkit](https://github.com/rafaelpadilla/review_object_detection_metrics/blob/789d3cb56b4a0694b9ff401921d1c19b4df15e4a/README.md) | 91 / 91 / 87 | 91 | Pass |
| [Offline evaluation](https://github.com/pinecone-io/examples/blob/22ceec40536f29bbe192625493b6ad2474d0a423/learn/experimental/algos-and-libraries/offline-evaluation/offline-evaluation.ipynb) | 96 / 93 / 98 | 96 | Pass |
| [Decision trees for classification](https://inria.github.io/scikit-learn-mooc/python_scripts/trees_classification.html) | 93 / 93 / 96 | 93 | Pass |
| [Bagging](https://inria.github.io/scikit-learn-mooc/python_scripts/ensemble_bagging.html) | 98 / 98 / 99 | 98 | Pass |
| [Random forests](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.08-Random-Forests.ipynb) | 97 / 95 / 95 | 95 | Pass |
| [Adaptive Boosting (AdaBoost)](https://inria.github.io/scikit-learn-mooc/python_scripts/ensemble_adaboost.html) | 95 / 92 / 95 | 95 | Pass |
| [Gradient boosting](https://inria.github.io/scikit-learn-mooc/python_scripts/ensemble_gradient_boosting.html) | 95 / 95 / 94 | 95 | Pass |
| [K-means in scikit-learn](https://inria.github.io/scikit-learn-mooc/python_scripts/clustering_kmeans.html) | 97 / 94 / 93 | 94 | Pass |
| [K-means in depth](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.11-K-Means.ipynb) | 99 / 97 / 96 | 97 | Pass |
| [Demo of HDBSCAN clustering algorithm](https://scikit-learn.org/stable/auto_examples/cluster/plot_hdbscan.html) | 98 / 96 / 99 | 98 | Pass |
| [Dimensionality reduction](https://inria.github.io/scikit-learn-mooc/python_scripts/dimred_intuitions.html) | 100 / 99 / 100 | 100 | Pass |
| [Principal component analysis](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.09-Principal-Component-Analysis.ipynb) | 96 / 95 / 95 | 95 | Pass |
| [Manifold learning](https://github.com/jakevdp/PythonDataScienceHandbook/blob/d66231454ef753818dc9213c9b5942e067266966/notebooks_v1/05.10-Manifold-Learning.ipynb) | 99 / 91 / 97 | 97 | Pass |
| [How UMAP Works](https://umap-learn.readthedocs.io/en/latest/how_umap_works.html) | 93 / 87 / 91 | 91 | Pass |
| [A visual and interactive guide to neural networks](https://jalammar.github.io/visual-interactive-guide-basics-neural-networks/) | 97 / 98 / 97 | 97 | Pass |
| [Feedforward networks and activations](https://jalammar.github.io/feedforward-neural-networks-visual-interactive/) | 92 / 94 / 92 | 92 | Pass |
| [PyTorch · A 60 Minute Blitz](https://docs.pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html) | 92 / 91 / 92 | 92 | Pass |
| [Linear classification](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/linear-classify.md) | 98 / 94 / 96 | 96 | Pass |
| [Optimization and gradient descent](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/optimization-1.md) | 99 / 93 / 98 | 98 | Pass |
| [Backpropagation and computational graphs](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/optimization-2.md) | 97 / 96 / 99 | 97 | Pass |
| [Neural networks and architectures](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/neural-networks-1.md) | 94 / 93 / 96 | 94 | Pass |
| [Setting up the data, weights, regularization and loss](https://cs231n.github.io/neural-networks-2/) | 94 / 93 / 94 | 94 | Pass |
| [Batch, layer and group normalization](https://nn.labml.ai/normalization/batch_norm/index.html) | 100 / 100 / 99 | 100 | Pass |
| [Monitoring and improving training](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/neural-networks-3.md) | 95 / 97 / 97 | 97 | Pass |
| [Image convolutions](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/conv-layer.md) | 93 / 94 / 96 | 94 | Pass |
| [Padding and stride](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/padding-and-strides.md) | 95 / 92 / 94 | 94 | Pass |
| [Pooling](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/pooling.md) | 91 / 89 / 91 | 91 | Pass |
| [Computing receptive fields of convolutional neural networks](https://distill.pub/2019/computing-receptive-fields/) | 99 / 100 / 100 | 100 | Pass |
| [Masked convolutions and receptive fields](https://uvadlc-notebooks.readthedocs.io/en/latest/tutorial_notebooks/tutorial12/Autoregressive_Image_Modeling.html#Masked-autoregressive-convolutions) | 95 / 95 / 99 | 95 | Pass |
| [Convolutional networks](https://github.com/cs231n/cs231n.github.io/blob/8ec57ccfc32379ae4b37c45de949af359673f92f/convolutional-networks.md) | 97 / 94 / 96 | 96 | Pass |
| [Why build a network this way?](https://github.com/ronraisch/agentic-cv-training/blob/f72832e320109c67bd1ff294fc13d75916575ddf/readings/architecture-choices.md) | 100 / 98 / 98 | 98 | Pass |
| [MIT · Convolutional neural networks](https://visionbook.mit.edu/convolutional_neural_nets.html) | 95 / 92 / 95 | 95 | Pass |
| [Residual networks](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-modern/resnet.md) | 98 / 93 / 97 | 97 | Pass |
| [Inception, ResNet and DenseNet](https://github.com/phlippe/uvadlc_notebooks/blob/c7d9e18f42fee53bc8925f08ec2358371b1e9200/docs/tutorial_notebooks/tutorial5/Inception_ResNet_DenseNet.ipynb) | 94 / 94 / 96 | 94 | Pass |
| [Image classification via fine-tuning with EfficientNet](https://keras.io/examples/vision/image_classification_efficientnet_fine_tuning/) | 90 / 96 / 92 | 92 | Pass |
| [Sequence-to-sequence translation and attention](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/) | 93 / 92 / 95 | 93 | Pass |
| [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | 97 / 94 / 98 | 97 | Pass |
| [Replicating a vision transformer in PyTorch](https://github.com/mrdbourke/pytorch-deep-learning/blob/a16552001d963d078390d5bbdfc321e7e7c94bd1/08_pytorch_paper_replicating.ipynb) | 96 / 95 / 98 | 96 | Pass |
| [Investigating Vision Transformer representations](https://keras.io/examples/vision/probing_vits/) | 93 / 91 / 95 | 93 | Pass |
| [Region-based CNNs](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_computer-vision/rcnn.md) | 96 / 90 / 92 | 92 | Pass |
| [YOLO: You Look Only Once (The 1st Version)](https://naokishibuya.github.io/blog/2022-07-26-yolo-version-1/) | 97 / 91 / 97 | 97 | Pass |
| [A PyTorch tutorial to object detection](https://github.com/sgrvinod/a-PyTorch-Tutorial-to-Object-Detection/blob/5d5b75968c3cf1ffd2718bf828a7560b7ee8e8b5/README.md) | 98 / 95 / 97 | 97 | Pass |
| [Object Detection: Non-Maximum Suppression (NMS)](https://naokishibuya.github.io/blog/2022-06-01-object-detection-non-maximum-suppression/) | 98 / 94 / 100 | 98 | Pass |
| [Semi-supervised image classification using contrastive pretraining with SimCLR](https://keras.io/examples/vision/semisupervised_simclr/) | 93 / 88 / 97 | 93 | Pass |
| [Self-supervised contrastive learning with SimCLR](https://github.com/phlippe/uvadlc_notebooks/blob/c7d9e18f42fee53bc8925f08ec2358371b1e9200/docs/tutorial_notebooks/tutorial17/SimCLR.ipynb) | 95 / 98 / 100 | 98 | Pass |
| [Transposed convolution](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_computer-vision/transposed-conv.md) | 97 / 94 / 96 | 96 | Pass |
| [Sequence Modeling with CTC — handwritten text and alignment](https://distill.pub/2017/ctc/) | 99 / 95 / 100 | 99 | Pass |
| [The Illustrated Stable Diffusion](https://jalammar.github.io/illustrated-stable-diffusion/) | 95 / 92 / 94 | 94 | Pass |
| [MIT · Learning 3D](https://visionbook.mit.edu/3d_learning.html) | 93 / 92 / 92 | 92 | Pass |
| [HNSW Lab](https://github.com/sushantlokhande14/hnsw-lab) | 95 / 90 / 94 | 94 | Pass |
| [Knowledge distillation](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html) | 96 / 95 / 96 | 96 | Pass |
| [INT8 quantization, rounding and saturation](https://github.com/harvard-edge/cs249r_book/blob/2454307e28cac6e78189e0f48d5a18b1a91fe1d1/tinytorch/book/15_quantization.qmd) | 99 / 99 / 98 | 99 | Pass |
| [Extending TinyTorch — LoRA and compilation](https://github.com/harvard-edge/cs249r_book/blob/2454307e28cac6e78189e0f48d5a18b1a91fe1d1/tinytorch/book/21_extensions.qmd) | 91 / 85 / 89 | 89 | Pass |
| [May the best explanation win](https://github.com/jacobgil/pytorch-grad-cam/blob/1be7f1c9622aae430c970921377eea569b159100/tutorials/CAM%20Metrics%20And%20Tuning%20Tutorial.ipynb) | 99 / 99 / 100 | 99 | Pass |
| [Grad-CAM class activation visualization](https://keras.io/examples/vision/grad_cam/) | 91 / 93 / 93 | 93 | Pass |
| [Python Packaging Guide · build, create and publish](https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-distribution-files-sdist-wheel.html) | 88 / 91 / 92 | 91 | Pass |
| [GitLab CI/CD for a FastAPI vision service](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/README.md) | 88 / 92 / 90 | 90 | Pass |
| [Deep face recognition with Keras, Dlib and OpenCV](https://github.com/krasserm/face-recognition/blob/363e4ec0f700e74b2ea7abceba289390d29dd43f/face-recognition.ipynb) | 97 / 97 / 98 | 97 | Pass |

## Instructor assignments below the cutoff (5)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [Plugging AI Models into Endpoints](https://blog.yanlincs.com/ai-system/ai-api-server/#plugging-ai-models-into-endpoints) | 86 / 85 / 89 | 86 | total |
| [AI Coding Dictionary](https://github.com/mattpocock/dictionary-of-ai-coding/tree/8a56b8ae80dd184f83a958e898516bff52653633) | 57 / 53 / 60 | 57 | total, intuition, visuals, visual sequence |
| [Matt Pocock’s skills for coding agents](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194) | 65 / 59 / 64 | 64 | total, visuals, visual sequence |
| [Multiple View Geometry — Part 1: Basics and Two View Geometry](https://www.robots.ox.ac.uk/~az/tutorials/cvpr03_part1.pdf) | 85 / 87 / 86 | 86 | total |
| [From fully connected layers to convolutions](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_convolutional-neural-networks/why-conv.md) | 85 / 83 / 87 | 85 | total, visuals |

## Removed from the sequence (5)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [Contingent: A Fully Dynamic Build System](https://aosabook.org/en/500L/contingent-a-fully-dynamic-build-system.html) | 94 / 96 / 94 | 94 | Pass |
| [A Web Crawler With asyncio Coroutines](https://aosabook.org/en/500L/a-web-crawler-with-asyncio-coroutines.html) | 91 / 92 / 91 | 91 | Pass |
| [Cross-validation with groups](https://inria.github.io/scikit-learn-mooc/python_scripts/cross_validation_grouping.html) | 90 / 93 / 91 | 91 | visual sequence |
| [Explainable AI cheat sheet and video](https://jalammar.github.io/explainable-ai/) | 59 / 61 / 69 | 61 | total, intuition, visuals |
| [Evaluating multimodal RAG](https://github.com/run-llama/llama_index/blob/84453fa82764fb8053e4ab9e32d68be486f1230d/docs/examples/evaluation/multi_modal/multi_modal_rag_evaluation.ipynb) | 87 / 87 / 89 | 87 | total, visuals |

## Optional background (13)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [attention](https://www.3blue1brown.com/lessons/attention) | 96 / 93 / 99 | 96 | Pass |
| [backpropagation-calculus](https://www.3blue1brown.com/lessons/backpropagation-calculus) | 97 / 93 / 95 | 95 | Pass |
| [fourier-series](https://www.3blue1brown.com/lessons/fourier-series) | 99 / 94 / 99 | 99 | Pass |
| [fourier-transforms](https://www.3blue1brown.com/lessons/fourier-transforms) | 99 / 95 / 98 | 98 | Pass |
| [gpt](https://www.3blue1brown.com/lessons/gpt) | 94 / 91 / 95 | 94 | Pass |
| [gradient-descent](https://www.3blue1brown.com/lessons/gradient-descent) | 98 / 95 / 99 | 98 | Pass |
| [mlp](https://www.3blue1brown.com/lessons/mlp) | 95 / 92 / 96 | 95 | Pass |
| [neural-network-analysis](https://www.3blue1brown.com/lessons/neural-network-analysis) | 94 / 89 / 97 | 94 | Pass |
| [neural-networks](https://www.3blue1brown.com/lessons/neural-networks) | 96 / 91 / 97 | 96 | Pass |
| [Statistics](https://d2l.ai/chapter_mdl-probability-statistics/mdl-statistics.html) | 99 / 94 / 96 | 96 | Pass |
| [Object detection and bounding boxes](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_computer-vision/bounding-box.md) | 61 / 58 / 63 | 61 | total, visuals, visual sequence |
| [Semantic segmentation and the dataset](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_computer-vision/semantic-segmentation-and-dataset.md) | 80 / 77 / 79 | 79 | total, visuals, visual sequence |
| [yolov5-pytorch](https://naokishibuya.github.io/blog/2022-05-08-yolov5-pytorch/) | 91 / 83 / 90 | 90 | Pass |

## Supporting exercises and coverage examples (13)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [First model with scikit-learn](https://inria.github.io/scikit-learn-mooc/python_scripts/02_numerical_pipeline_introduction.html) | 95 / 92 / 94 | 94 | Pass |
| [Defensive Programming](https://github.com/swcarpentry/python-novice-inflammation/blob/c3708dae3c6db02d0a6b59c8edd8548737413aa2/episodes/10-defensive.md) | 89 / 84 / 87 | 87 | total, visuals, visual sequence |
| [Generative Modeling](https://cs231n.github.io/generative-models/) | 90 / 90 / 92 | 90 | Pass |
| [Environment and Distribution Shift](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_linear-classification/environment-and-distribution-shift.md) | 92 / 86 / 90 | 90 | visuals |
| [Long Short-Term Memory (LSTM)](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_recurrent-modern/lstm.md) | 96 / 89 / 96 | 96 | Pass |
| [How does an app ask a model for a result?](https://github.com/ronraisch/agentic-cv-training/blob/da356832d990eed796c5b9d61dd56402ab7de008/readings/research-api.html) | 100 / 100 / 96 | 100 | Pass |
| [Which version made this prediction?](https://github.com/ronraisch/agentic-cv-training/blob/da356832d990eed796c5b9d61dd56402ab7de008/readings/research-git.html) | 100 / 100 / 97 | 100 | Pass |
| [Where did my experiment go?](https://github.com/ronraisch/agentic-cv-training/blob/da356832d990eed796c5b9d61dd56402ab7de008/readings/research-shell.html) | 98 / 97 / 92 | 97 | Pass |
| [RetinaNet: One-stage Detector + Focal Loss (2017)](https://naokishibuya.github.io/blog/2022-10-22-retinanet-focal-loss/) | 93 / 91 / 96 | 93 | Pass |
| [Temporal Convolutional Networks](https://naokishibuya.github.io/blog/2021-09-13-temporal-convolutional-networks/) | 95 / 91 / 92 | 92 | Pass |
| [Linear probing of DINOv2 for semantic segmentation](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/DINOv2/Train_a_linear_classifier_on_top_of_DINOv2_for_semantic_segmentation.ipynb) | 88 / 86 / 83 | 86 | total |
| [Inference with Mask2Former](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/Mask2Former/Inference_with_Mask2Former.ipynb) | 90 / 92 / 91 | 91 | Pass |
| [YOLOv5 Transfer Learning](https://naokishibuya.github.io/blog/2022-05-10-yolov5-transfer-learning-dogs-cats/) | 90 / 91 / 93 | 91 | Pass |

## Earlier gap candidates (3)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [PyPA · Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) | 79 / 79 / 78 | 79 | total, visuals, visual sequence |
| [The Turing Way · Continuous integration](https://book.the-turing-way.org/reproducible-research/ci/) | 63 / 67 / 66 | 66 | total, topic fit, intuition, visuals, visual sequence |
| [FastAPI · Deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/) | 87 / 85 / 84 | 85 | total, topic fit |

## Incomplete reviews (1)

| Source | A / B / C | Median | Gates missed |
|---|---|---:|---|
| [Face verification and choosing a match threshold](https://medium.com/analytics-vidhya/introduction-to-facenet-a-unified-embedding-for-face-recognition-and-clustering-dbdac8e6f02) | — / — / — | — | Visual review incomplete |
