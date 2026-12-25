<a name="browse-the-reading-shelf"></a>

# Chapter index

<!-- trainee-navigation -->
[← Previous — Practical work and exercise index](../training/EXERCISE_INDEX.md) · [Next → — Stage 0 · Set up your workspace](../../labs/research/00-installations.md)
<!-- /trainee-navigation -->

[Source coverage](sources.md)

Start with the [illustrated readings by topic](../../readings/README.md). Use the course notes below for the remaining topics and exercises.

Find the chapter for the topic you're studying. Each section follows its syllabus. For
assignments and course videos, see the [training index](../TRAINING_INDEX.md).

## Development

[Development syllabus](../syllabi/development.md)

| Topic | Chapters |
| --- | --- |
| Environment, Linux, Git and containers | [Linux, Git, containers and Python foundations](development-foundations.md) |
| Python, modularity and data contracts | [Linux, Git, containers and Python foundations](development-foundations.md) · [NumPy, Pandas, data contracts and visual exploration](arrays-data.md) |
| Readable code and verification | [Writing good code](good-code.md) |
| Advanced Python and concurrency | [Types, decorators, concurrency and interactive experiments](python-tools.md) |
| Services, HTTP, SQL and integration | [HTTP, SQL, services and application boundaries](development-interfaces.md) |
| Agent workflows and evidence | [HTTP, SQL, services and application boundaries](development-interfaces.md) |

## Computer Vision

[Computer Vision syllabus](../syllabi/cv.md)

| Topic | Chapters |
| --- | --- |
| Images, convolution, correlation and filters | [Signals, filters, edges and Fourier analysis](cv-filtering.md) |
| Hough and Fourier | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md) · [Signals, filters, edges and Fourier analysis](cv-filtering.md) |
| Cameras, perspective and stereo | [Hough voting, cameras, stereo and projective geometry](cv-geometry.md) |
| Corners, descriptors and robust matching | [Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md) |
| Warping, pyramids, flow and tracking | [Features, RANSAC, warping, optical flow and tracking](cv-matching-motion.md) · [Signals, filters, edges and Fourier analysis](cv-filtering.md) |

## Machine Learning

[Machine Learning syllabus](../syllabi/ml.md)

| Topic | Chapters |
| --- | --- |
| Paradigms, estimation and linear models | [Learning paradigms, probability, estimation and linear models](ml-foundations.md) |
| Bias, validation and shift | [Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) |
| Evaluation across task types | [Classification, detection, regression, ranking and selective prediction](ml-metrics.md) |
| Generative classifiers, neighbors and SVM | [Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) |
| Trees and ensembles | [Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) |
| Unsupervised learning and visualization | [PCA, clustering, t-SNE and UMAP](ml-unsupervised.md) · [NumPy, Pandas, data contracts and visual exploration](arrays-data.md) |

## Deep Learning

[Deep Learning syllabus](../syllabi/deep.md)

| Topic | Chapters |
| --- | --- |
| Classification, loss and training | [Neural networks, backpropagation, optimization and reliable training](dl-training.md) · [Learning paradigms, probability, estimation and linear models](ml-foundations.md) |
| CNNs, training practice and architectures | [CNNs, receptive fields and efficient architecture families](dl-cnns.md) · [Neural networks, backpropagation, optimization and reliable training](dl-training.md) |
| Feature maps and transfer | [Feature maps: what the backbone keeps](dl-feature-maps.md) |
| Detection and segmentation survey | [Detection, segmentation, OCR and the retained paper families](dl-detection.md) |
| Sequences | [RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) |
| Transformers and ViT | [The Transformer: from translation to self-attention](dl-attention.md) · [Vision Transformers: from image patches to features](dl-vit.md) |
| Task heads on visual embeddings | [Classification heads on CNN and Transformer embeddings](dl-classification-head.md) · [Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md) · [Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) |
| Architecture and training intuition | [Deep learning intuition: find the bottleneck](dl-intuition.md) |
| Self-supervision and embeddings | [Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) |
| Generative models and depth | [Autoencoders, VAEs, GANs and diffusion](dl-generative.md) · [Depth maps and optional camera pose](dl-3d.md) |
| Vision-language and retrieval | [CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md) · [Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md) |
| Adaptation, optimization and handover | [Transfer learning, LoRA, quantization, compilation and inference](dl-deployment.md) |

## When a familiar example stops working

Try one change before opening the answer. Say what you expect, what you would measure and what would prove you wrong. If the example feels obvious, change the input again.

- Two files with the same number of rows produce too many detections. [Trace the join](../lessons/01-development.md).

- A correct crop lands in the wrong place. [Undo the coordinate changes](../lessons/02-classical-cv.md).

- The reader gets just as many plates right but needs more editing. [Compare the same plates](../lessons/03-metrics-ml.md).

- Loss fell but the new layer may have stayed frozen. [Follow one weight](../lessons/04-torch.md).

- A cloudy tile still contains a visible truck. [Price the skipped detection](../lessons/05-clouds.md).

- The camera saw an event the model missed. [Shift the sampling clock](../lessons/06-video.md).

- A crop reverses a search result. [Check which evidence changed](../lessons/07-open-models.md).

## Three extension readings

For a buffer that disappears during inference, follow [ownership in C++](development-cpp.md). For a limited annotation budget, try [choosing examples to label](ml-advanced-learning.md). For a missing observation, try [reasoning about possible routes](ml-probabilistic-survey.md).

Try the [offline playgrounds](../playgrounds/README.md) for code design, image
filters, decision boundaries and attention.

<!-- trainee-navigation -->
[← Previous — Practical work and exercise index](../training/EXERCISE_INDEX.md) · [Next → — Stage 0 · Set up your workspace](../../labs/research/00-installations.md)
<!-- /trainee-navigation -->
