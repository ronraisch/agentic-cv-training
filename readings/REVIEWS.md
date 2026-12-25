# Reading reviews

[Reading index](README.md) · [Syllabus coverage](COVERAGE.md) · [How the four examples shaped the rubric](../docs/decisions/illustrated-reading.md)

Three AI reviewers scored each reading independently. They examined the explanations, examples and available visual material without running the authors’ code. The [individual assessments](assessments.json) record each reviewer’s observations and eight component scores.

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

The median of the three totals determines whether a reading clears the teaching threshold. The minimum is **88 out of 100**, or **90 for receptive fields**. Applying these thresholds to earlier scores moved 26 readings out of the selection. Three new readings bring the total to **66**. A qualifying article can remain external when redistribution rights are unclear or key demonstrations depend on the live page.

## Blind benchmark

Reviewers received [The Illustrated Transformer](illustrated-transformer.md) as an ordinary candidate without its benchmark label or target score. The original panel gave it **89, 92 and 90**. A fresh panel scored it **90, 90 and 88**. Both medians were **90**. The selected table retains the original assessment. This check measures consistency on one strong example and cannot estimate false positives.

Seven Keras pages initially hid figures or code. The earlier reviewers reassessed the corrected versions, and the tables retain those corrected scores.

## Technical caveats

In *The Illustrated Transformer*, the current token need not get the largest attention weight. For a one-hot target, cross-entropy is the negative logarithm of the target probability. TinyTorch’s loop-fusion example estimates memory traffic savings separately from measured runtime. In the regression lesson, a signed residual can be negative, while absolute and squared losses are nonnegative.

## Selected readings

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [Navigating files and directories](02-filedir.md) | 88 | 92 | 88 | **88** | A changing directory tree grounds relative paths and exercises expose common navigation errors. |
| [Pipes and filters](04-pipefilter.md) | 89 | 90 | 89 | **89** | Replacing intermediate files with pipes makes data flow visible and exposes redirection mistakes. |
| [A visual introduction to NumPy](visual-numpy.md) | 86 | 88 | 88 | **88** | Colored cells carry indexing through loss calculations but invalid shapes receive little treatment. |
| [Broadcasting arrays](computation-on-arrays-broadcasting.md) | 94 | 96 | 93 | **94** | Ghost cells and a failed shape match explain broadcasting before the grid example. |
| [Contingent: A Fully Dynamic Build System](contingent.md) | 92 | 95 | 97 | **95** | Document dependency graphs make stale outputs concrete but the complete scheduler is demanding. |
| [A Web Crawler With asyncio Coroutines](crawler.md) | 91 | 91 | 95 | **91** | Evolving a crawler exposes callback complexity but early coroutine syntax dates the implementation. |
| [CS50 · HTTP and Django](cs50-web-2020-3.md) | 92 | 92 | 86 | **92** | Shared tasks expose the need for sessions after routes and forms build the same app. |
| [CS50 · Relating tables with SQL](cs50-sql-1.md) | 95 | 95 | 94 | **95** | Author relationships lead from diagrams to joins, though duplicate-row pitfalls deserve more emphasis. |
| [Image Basics](image-basics.md) | 92 | 91 | 92 | **92** | Pixel zoom, a single NumPy edit and compression figures explain representation. The BMP storage-order explanation overlooks bottom-up bitmaps. |
| [Filtering images, gradients and convolution](1-image-filters.md) | 94 | 96 | 96 | **96** | Step signals lead to image filters and reveal the cost of smoothing edges. |
| [Image thresholding](thresholding.md) | 87 | 93 | 96 | **93** | Uneven lighting motivates adaptive thresholds and histograms reveal noise effects. |
| [Lane Detection with Python OpenCV](finding-lane-lines-on-the-road.md) | 92 | 92 | 94 | **92** | Repeated road scenes justify masking choices and expose steep-road failure but inline code is sparse. |
| [Basic concepts of the homography explained with code](homography.md) | 93 | 92 | 94 | **93** | Planar rays and chessboard warps support pose derivations, though dense multilingual listings slow the progression. |
| [Measuring distance with a stereo camera](3d-measurements-stereo-vision.md) | 94 | 93 | 93 | **93** | Stereo correspondences lead to measured dimensions and actual percentage errors, with little executable code. |
| [Exploring tabular data](01-tabular-data-exploration.md) | 88 | 89 | 89 | **89** | Annotated income overlaps challenge simple rules but threshold performance stays qualitative. |
| [In Depth: Linear Regression](linear-regression-examples.md) | 97 | 97 | 97 | **97** | Oscillating basis fits motivate regularization before the applied prediction example. |
| [Logistic regression](logistic-regression.md) | 89 | 88 | 91 | **89** | Penguin probability shading connects the sigmoid to a boundary, with limited discussion of calibration. |
| [Hyperparameters and model validation](hyperparameters-and-model-validation.md) | 96 | 98 | 97 | **97** | Misleading training scores motivate held-out tests and polynomial validation curves reveal overfitting. |
| [Cross-validation with groups](cross-validation-grouping.md) | 90 | 90 | 88 | **90** | Writer identities explain unexpectedly optimistic shuffled splits, though the sequence needs clearer headings. |
| [Image classification and nearest neighbors](cs231n-classification.md) | 97 | 96 | 98 | **97** | Pixel differences lead naturally to neighbor selection, validation and examples of misleading visual similarity. |
| [Naive Bayes](naive-bayes.md) | 85 | 89 | 90 | **89** | Gaussian contours ground Bayes predictions but the text model could use a hand calculation. |
| [Support vector machines](support-vector-machines.md) | 95 | 96 | 96 | **96** | Circle lifting makes kernels intuitive and face errors test the approach without deriving the dual. |
| [Classification metrics](metrics-classification.md) | 93 | 93 | 93 | **93** | Donation counts motivate threshold curves and expose the accuracy trap despite verbose output. |
| [A Comparative Analysis of Object Detection Metrics with a Companion Open-Source Toolkit](detection-metrics.md) | 88 | 87 | 89 | **88** | Ranked boxes lead to precision curves, although interface instructions interrupt the calculation. |
| [Offline evaluation](offline-evaluation.md) | 96 | 99 | 98 | **98** | Ranked retrieval examples expose order-blind scores and motivate reciprocal rank and discounted gain. |
| [Decision trees for classification](trees-classification.md) | 89 | 86 | 89 | **89** | Penguin splits link leaf counts to predicted probabilities, with little detail on choosing the split criterion. |
| [Bagging](ensemble-bagging.md) | 90 | 94 | 91 | **91** | Resampled points and averaged curves show variance reduction more clearly than its mathematical conditions. |
| [Random forests](random-forests.md) | 90 | 95 | 95 | **95** | Boundary changes motivate averaging and digits test the result, with limited split mathematics. |
| [Adaptive Boosting (AdaBoost)](ensemble-adaboost.md) | 86 | 90 | 93 | **90** | Reweighted penguins reveal why boundaries move but verbose estimator output disrupts comparison. |
| [Gradient boosting](ensemble-gradient-boosting.md) | 93 | 92 | 93 | **93** | Tracking one residual shows exactly what the next tree fits, with less detail beyond squared loss. |
| [K-means in scikit-learn](clustering-kmeans.md) | 89 | 89 | 89 | **89** | Penguin feature pairs expose scale effects and silhouette limitations despite sparse headings. |
| [K-means in depth](k-means.md) | 96 | 98 | 98 | **98** | Curved clusters expose geometric failure before digit recognition and color compression. |
| [Dimensionality reduction](dimred-intuitions.md) | 97 | 96 | 96 | **96** | Penguin projections connect centered arithmetic to variance, reconstruction and information loss. |
| [Principal component analysis](principal-component-analysis.md) | 95 | 98 | 96 | **96** | Axis plots lead naturally to digit denoising and eigenface reconstruction, with less on scaling. |
| [Manifold learning](manifold-learning.md) | 98 | 99 | 99 | **99** | Bending HELLO reveals the failure of global distances and motivates local reconstruction. |
| [How UMAP Works](how-umap-works.md) | 92 | 90 | 93 | **92** | Repeated point clouds motivate adaptive neighborhoods, though implementation stays conceptual. |
| [Linear classification](cs231n-linear-classify.md) | 97 | 97 | 97 | **97** | Cat scores connect templates to margin loss and reveal limits of one template per class. |
| [Optimization and gradient descent](cs231n-optimization-1.md) | 95 | 96 | 97 | **96** | Loss slices connect random search to gradients and reveal numerical tradeoffs. |
| [Backpropagation and computational graphs](cs231n-optimization-2.md) | 95 | 94 | 97 | **95** | Colored forward values and backward gradients make branching explicit, though matrix derivatives get less practice. |
| [Neural networks and architectures](cs231n-neural-networks-1.md) | 90 | 91 | 91 | **91** | Activation plots and decision regions explain capacity and dying units, with limited training code. |
| [Monitoring and improving training](cs231n-neural-networks-3.md) | 94 | 92 | 95 | **94** | Training curves connect specific pathologies to learning rates and regularization checks. |
| [Image convolutions](conv-layer.md) | 91 | 91 | 94 | **91** | Learning the edge kernel closes the numerical example despite framework clutter. |
| [Padding and stride](padding-and-strides.md) | 91 | 87 | 89 | **89** | Grids connect stride jumps to output shapes but undersampling effects receive little attention. |
| [Convolutional networks](cs231n-convolutional-networks.md) | 93 | 93 | 96 | **93** | Shape calculations and pooling grids expose compute costs with limited executable practice. |
| [Residual networks](resnet.md) | 91 | 90 | 91 | **91** | Nested function classes motivate shortcuts before the projection code, with little direct diagnosis of poor training. |
| [Inception, ResNet and DenseNet](uva-inception-resnet-densenet.md) | 92 | 91 | 92 | **92** | Block diagrams and training logs support a common benchmark, though long setup code delays the first comparison. |
| [Image classification via fine-tuning with EfficientNet](image-classification-efficientnet-fine-tuning.md) | 87 | 88 | 89 | **88** | Augmented dog images and accuracy curves separate training phases despite bulky output. |
| [The Illustrated Word2vec](illustrated-word2vec.md) | 93 | 93 | 93 | **93** | Colored context windows make negative sampling concrete but the training objective stays informal. |
| [The Illustrated Transformer](illustrated-transformer.md) | 89 | 92 | 90 | **90** | Pronoun resolution motivates weighted values beautifully, with little attention to masking bugs. |
| [Investigating Vision Transformer representations](probing-vits.md) | 89 | 88 | 90 | **89** | Toucan attention maps and head distances complement each other, though causal interpretation needs caution. |
| [Region-based CNNs](rcnn.md) | 89 | 89 | 85 | **89** | Repeated detector diagrams isolate each efficiency gain, while implementation centers on ROI pooling. |
| [YOLO: You Look Only Once (The 1st Version)](yolo-version-1.md) | 91 | 94 | 88 | **91** | A gridded dog example links cell assignment and confidence to localization errors. |
| [Object Detection: Non-Maximum Suppression (NMS)](object-detection-non-maximum-suppression.md) | 89 | 94 | 92 | **92** | Scored overlapping boxes make greedy suppression visible before multiclass and speed complications. |
| [Semi-supervised image classification using contrastive pretraining with SimCLR](semisupervised-simclr.md) | 86 | 90 | 92 | **90** | Comparative validation curves test the benefit of pretraining but custom training code is dense. |
| [Self-supervised contrastive learning with SimCLR](uva-simclr.md) | 95 | 95 | 95 | **95** | Dog crops motivate invariance and a linear probe tests it under limited labels. |
| [Transposed convolution](transposed-conv.md) | 90 | 88 | 92 | **90** | Small grids show overlapping contributions before matrix transposition, but image artifacts get little coverage. |
| [Sequence Modeling with CTC — handwritten text and alignment](sequence-modeling-with-ctc.md) | 98 | 98 | 98 | **98** | Repeated letters motivate blanks and path sums expose greedy decoding errors with code linked separately. |
| [The Illustrated Stable Diffusion](illustrated-stable-diffusion.md) | 87 | 88 | 90 | **88** | Staged denoising diagrams connect latent images to text conditioning but omit sampler calculations. |
| [Evaluating multimodal RAG](multi-modal-rag-evaluation.md) | 89 | 84 | 88 | **88** | Sign-language images expose retrieval errors and motivate evaluating each modality separately. |
| [Fine-tuning GPT-2 with LoRA](lora-gpt2.md) | 88 | 88 | 87 | **88** | The adapter diagram and 6,144-parameter calculation explain measured memory savings, with limited quality evaluation. |
| [Knowledge distillation](knowledge-distillation.md) | 89 | 91 | 89 | **89** | CIFAR comparisons extend soft targets to intermediate features and expose representation mismatch. |
| [INT8 quantization, rounding and saturation](int8-grid.md) | 94 | 96 | 97 | **96** | The affine grid connects zero points to code and distinguishes rounding from saturation. |
| [Extending TinyTorch — LoRA and compilation](tinytorch-extensions.md) | 93 | 90 | 92 | **92** | Seven trainable LoRA values replace twelve and the traffic calculation distinguishes symbolic tracing from hypothetical loop fusion. |
| [Basic Branching and Merging](git-branching.md) | 96 | 96 | 96 | **96** | An urgent hotfix gives each commit diagram a purpose, though the conflict example covers only a small text edit. |
| [Linear regression: Loss](regression-loss.md) | 88 | 88 | 86 | **88** | Residual arrows and the car example lead into outlier sensitivity, though calling a signed residual negative loss can confuse beginners. |
| [Computing Receptive Fields of Convolutional Neural Networks](receptive-fields.md) | 90 | 92 | 89 | **90** | Tracing input boundaries into branched graphs exposes alignment failures, but the later recurrences demand careful rereading. |

## Course references

These two readings support specific course exercises. Both fall below 88 and are excluded from the selected total.

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [Writing good code](writing-good-code.md) | 84 | 84 | 85 | **84** | The six-pixel crop and threshold tests make regressions observable, though the long middle section has few visual anchors. |
| [Fairness: Types of bias](types-of-bias.md) | 58 | 62 | 57 | **58** | Résumé screening scenarios distinguish forms of bias, though expandable examples hide the distinctions during a quick scan. |

## ML primer

The linked offline excerpt starts at the data vocabulary and runs through reinforcement learning. The panel scored the full source chapter.

| Reading | A | B | C | Median | Evidence |
|---|---:|---:|---:|---:|---|
| [Datasets and kinds of machine learning](ml-datasets-and-paradigms.md) | 76 | 76 | 79 | **76** | Examples make features and labels concrete. The introduction has no runnable implementation. |

## Qualifying external readings

Use the live pages for the Fourier and CNN demonstrations. The HNSW and LSTM articles remain external because permission to redistribute them has not been verified. The CNN guide was evaluated against the 90-point receptive-field threshold.

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [An Interactive Guide to the Fourier Transform](https://betterexplained.com/articles/an-interactive-guide-to-the-fourier-transform/) | 90 | 91 | 88 | **90** | The smoothie analogy becomes a concrete reconstruction of a spike by rotating vectors, but the formal derivation is brief. |
| [Hierarchical Navigable Small Worlds (HNSW)](https://www.pinecone.io/learn/series/faiss/hnsw/) | 89 | 90 | 88 | **89** | Skip-list traversal leads into graph navigation and measured memory costs, though the later database tuning sections stretch the lesson. |
| [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) | 89 | 89 | 89 | **89** | The repeating cell diagram isolates each gate as the sentence subject changes, though no numeric state update is worked through. |
| [Across the CNNVerse: A Visual Guide to CNN Architectures](https://srini-anirudh.github.io/blogs/across-the-cnnverse/) | 92 | 94 | 90 | **92** | The editable nine-weight filter makes weight sharing tangible, though the architecture history takes considerable scrolling. |

## Earlier selections below 88

The first 26 entries moved here when the threshold rose from 85 to 88. Earlier exclusions follow. Local copies remain available for reference.

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [Tracking changes in Git](04-changes.md) | 87 | 89 | 86 | **87** | Repeated edits and status checks clarify staging, though the diagrams omit detailed diffs. |
| [CS50 · Git](cs50-web-2020-1.md) | 86 | 88 | 86 | **86** | A branching diagram and terminal conflict trace make version divergence actionable. |
| [Analyzing patient data](02-numpy.md) | 84 | 87 | 85 | **85** | Patient-by-day diagrams clarify axis reductions and slicing, with few malformed data cases. |
| [Defensive programming](10-defensive.md) | 86 | 89 | 86 | **86** | Interval diagrams and failing assertions drive tests that clarify ambiguous function behavior. |
| [A Simple Web Server](web-server.md) | 85 | 87 | 90 | **87** | Message layouts anchor progressive request handling but the code depends on obsolete Python interfaces. |
| [Fourier transforms](fourier-transform.md) | 81 | 87 | 85 | **85** | Frequency masks produce visible ringing, though the spatial frequency explanation is brief. |
| [Hough line detection](houghlines.md) | 86 | 87 | 86 | **86** | Parameter-space intersections explain voting before Sudoku line detection, with little threshold sensitivity testing. |
| [Camera calibration](calibration.md) | 86 | 87 | 85 | **86** | Checkerboard corners lead to corrected images and reprojection RMSE, without a poor calibration comparison. |
| [Optical flow](optical-flow.md) | 84 | 85 | 86 | **85** | Motion tracks ground brightness assumptions while the least-squares step moves quickly. |
| [Building a numerical pipeline](02-numerical-pipeline-introduction.md) | 87 | 89 | 86 | **87** | Matched diagrams show how fitting differs from scoring, while neighbor distance remains mostly implicit. |
| [Object Detection: mean Average Precision (mAP)](object-detection-mean-average-precision.md) | 86 | 83 | 87 | **86** | Ranked detections connect overlap to precision steps, though COCO recall sampling needs more precision. |
| [Input and output channels](channels.md) | 88 | 84 | 87 | **87** | Channel stacks and tiny tensors explain pointwise mixing, with few failure examples. |
| [Grad-CAM class activation maps](grad-cam.md) | 84 | 86 | 88 | **86** | The raw heatmap and class-specific overlays reveal spatial weighting but omit misleading cases. |
| [Long short-term memory](lstm.md) | 86 | 84 | 85 | **85** | Diagrams build the gated state equations incrementally but lack a numerical memory trace. |
| [Temporal Convolutional Networks](temporal-convolutional-networks.md) | 85 | 84 | 86 | **85** | Causal links show how dilation extends history, though code is only linked externally. |
| [The Illustrated BERT](illustrated-bert.md) | 83 | 85 | 87 | **85** | Changing the sense of stick motivates contextual embeddings but implementation is light. |
| [Anchor boxes](anchor.md) | 86 | 83 | 90 | **86** | The overlap matrix clarifies anchor assignment, while suppression lacks equally detailed visuals. |
| [RetinaNet: One-stage Detector + Focal Loss (2017)](retinanet-focal-loss.md) | 84 | 85 | 89 | **85** | Loss curves isolate the effect of gamma on easy examples but implementation is absent. |
| [Fine-tuning YOLOv5 on dogs and cats](yolov5-transfer-learning-dogs-cats.md) | 85 | 88 | 82 | **85** | Duplicate image checks expose a real split problem, while detector mechanics receive less attention. |
| [DINOv2 patch features and a linear segmentation head](train-a-linear-classifier-on-top-of-dinov2-for-semantic-segmentation.md) | 87 | 84 | 88 | **87** | Food overlays show patch logits becoming masks, but class-specific mistakes receive limited analysis. |
| [Inference with Mask2Former](tutorial-inference-with-mask2former.md) | 82 | 85 | 85 | **85** | Separate cat masks distinguish instance and panoptic outputs but segmentation errors are barely discussed. |
| [Metric and Relative Monocular Depth Estimation: An Overview. Fine-Tuning Depth Anything V2 👐 📚](monocular-depth-estimation.md) | 88 | 85 | 83 | **85** | Street depth maps distinguish scale from ordering but training assumes a prepared environment. |
| [Deep autoencoders](uva-ae-cifar10.md) | 87 | 87 | 90 | **87** | Bottleneck experiments test compression and unfamiliar images but few reconstructions appear inline. |
| [VAE: Variational Auto-Encoder (2013)](vae-2013.md) | 83 | 86 | 90 | **86** | Digit grids connect latent sampling to posterior approximation but the derivation is long. |
| [CLIP and zero-shot classification](clip-2103.md) | 82 | 85 | 85 | **85** | Matched pairs and symmetric loss lead to zero-shot labels but no complete training run follows. |
| [Searching product reviews with text and images](multimodal-retrieval-amazon-reviews.md) | 86 | 86 | 84 | **86** | Highlighted stages and reordered products reveal reranking, but a single case gives weak performance evidence. |
| [Combining tables with SQL joins](07-join.md) | 80 | 86 | 81 | **81** | Radiation queries build from keys to joins, though intermediate row combinations deserve a diagram. |
| [Creating functions](08-func.md) | 83 | 85 | 80 | **83** | Temperature conversion builds toward scope and return mistakes, though execution flow stays mostly textual. |
| [Advanced retrieval-augmented generation](advanced-rag.md) | 81 | 79 | 78 | **79** | Length plots motivate chunking but the full retrieval stack assumes extensive tooling. |
| [Asynchronous computation](async-computation.md) | 83 | 83 | 78 | **83** | Queue timelines reveal why printing blocks work, though framework-specific synchronization can confuse beginners. |
| [Concurrency and async / await](async.md) | 81 | 85 | 81 | **81** | Burger queues distinguish waiting from parallel work but the analogy outweighs executable examples. |
| [Attention pooling](attention-pooling.md) | 70 | 69 | 75 | **70** | Kernel regression gives attention a concrete meaning, but the weight plots require execution. |
| [Bidirectional encoder representations](bert.md) | 77 | 78 | 77 | **77** | Context-sensitive representations motivate masked prediction but the diagrams barely trace token processing. |
| [Canny edge detection](canny.md) | 74 | 81 | 76 | **76** | The threshold curve explains connected weak edges but alternative thresholds remain an exercise. |
| [Generative models](cs231n-generative-models.md) | 82 | 82 | 80 | **82** | Latent digit grids support a careful variational bound derivation, with no runnable training example. |
| [Distribution shift](environment-and-distribution-shift.md) | 83 | 86 | 83 | **83** | Contrasting cat domains motivate shift assumptions and reweighting, without runnable diagnostics. |
| [Epipolar geometry](epipolar-geometry.md) | 83 | 82 | 82 | **82** | Camera sketches become plotted epilines, but the fundamental matrix relation is compressed. |
| [Fully convolutional networks](fcn.md) | 75 | 73 | 79 | **75** | The segmentation diagram motivates upsampling, though the bilinear kernel implementation lacks a full derivation. |
| [Harris corners](features-harris.md) | 78 | 82 | 81 | **81** | Eigenvalue regions distinguish edges and corners but the local Taylor approximation moves quickly. |
| [Image filtering](filtering.md) | 78 | 82 | 83 | **82** | Impulse noise and texture demonstrate filter choices but correlation and convolution blur together. |
| [Fine-tuning for object grounding](fine-tuning-vlm-object-detection-grounding.md) | 86 | 81 | 78 | **81** | Box overlays connect text tokens to grounding but dense training setup assumes fluency. |
| [Fine-tuning](fine-tuning.md) | 78 | 78 | 81 | **78** | Hot dog classification makes head replacement tangible but transfer failures get little evidence. |
| [A visual introduction to pandas](gentle-visual-intro-to-data-analysis-python-pandas.md) | 74 | 81 | 80 | **80** | The musician table makes filtering and grouping visible but hides index alignment hazards. |
| [Geometric transformations](geometric-transformations.md) | 72 | 73 | 75 | **73** | Sudoku rectification illustrates point correspondences but omits degenerate cases. |
| [The Illustrated Retrieval Transformer](illustrated-retrieval-transformer.md) | 83 | 83 | 77 | **83** | The Dune query carries retrieval into chunked attention, with little exploration of misleading neighbors. |
| [Image augmentation](image-augmentation.md) | 66 | 64 | 69 | **66** | Augmentation code progresses from flips to training, but transformed samples require execution. |
| [MeanShift and CamShift](meanshift.md) | 84 | 82 | 85 | **84** | Car frames expose fixed-window tracking errors but the adaptive moment calculation is brief. |
| [Regression metrics](metrics-regression.md) | 88 | 82 | 80 | **82** | Residual plots and outliers motivate robust metrics but weak headings impede comparison. |
| [Morphological operations](morphological-ops.md) | 79 | 82 | 85 | **82** | Reusing the letter makes noise removal visible but kernel failure gets little attention. |
| [Document retrieval with a small vision-language model](multimodal-rag-using-document-retrieval-and-smol-vlm.md) | 82 | 76 | 76 | **76** | Document retrieval feeds a visual answer pipeline but ranking failure analysis is limited. |
| [Evaluating retrieval-augmented generation](rag-evaluation.md) | 77 | 79 | 78 | **78** | Filtering synthetic questions makes evaluation concrete but judge reliability needs stronger validation. |
| [Recurrent neural networks](rnn.md) | 83 | 82 | 81 | **82** | Unrolled characters clarify state reuse but training failures are mostly left as questions. |
| [Fine-tuning SegFormer](semantic-segmentation-fine-tuning-inference.md) | 81 | 80 | 79 | **80** | Road masks connect training to deployment but external services complicate practice. |
| [Single Shot Multibox Detection](ssd.md) | 74 | 72 | 74 | **74** | TinySSD tensor checks ground multiscale prediction, but the single overview cannot show matching errors. |
| [Image compression with SVD](tutorial-svd.md) | 74 | 72 | 78 | **74** | Image reconstruction connects rank to axis order, but readers must run the plotting code to see it. |
| [Git’s version history and branches](version-control.md) | 71 | 75 | 68 | **71** | Snapshot trees and pseudocode explain Git objects, while branching needs a more sustained worked example. |
| [Vision Transformers](vision-transformer.md) | 79 | 76 | 77 | **77** | Patch dimensions are tested before encoder assembly, while attention itself assumes prior reading. |

## Additional candidates below the threshold

The Medium links may show only previews. The review used full versions of [the inference explanation](https://deepseekpro.org/guide/full-explanation-of-mle-map-and-bayesian-inference/), [the DETR walkthrough](https://www.deepseekpro.org/guide/detr-transformers-for-object-detection/) and [the ensemble tutorial](https://towardsdatascience.com/ensemble-learning-stacking-blending-voting-b37737c4f483). The homography review includes the publisher’s [updated examples](https://learnopencv.com/homography-examples-using-opencv-python-c/).

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [Homography examples using OpenCV (Python / C++)](https://learnopencv.com/homography-examples-using-opencv-python-c/) | 90 | 84 | 87 | **87** | Planar alignment and the billboard make corresponding points tangible, but the corrected code is separated from older snippets. |
| [Full Explanation of MLE, MAP and Bayesian Inference](https://medium.com/data-science/full-explanation-of-mle-map-and-bayesian-inference-1db9a7fb1d2b) | 90 | 84 | 86 | **86** | One unfair coin connects all three estimates and a sampled posterior checks the algebra, though the derivations slow scanning. |
| [Linear and Quadratic Discriminant Analysis with covariance ellipsoid](https://scikit-learn.org/stable/auto_examples/classification/plot_lda_qda.html) | 76 | 82 | 82 | **82** | Covariance ellipses show when the boundaries diverge, though plotting helpers delay the central comparison. |
| [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html) | 83 | 80 | 78 | **80** | The reliability plot and prediction histograms explain overconfidence together, though readers must follow links to reproduce the comparison. |
| [Clustering](https://scikit-learn.org/stable/modules/clustering.html) | 80 | 80 | 80 | **80** | The same toy datasets expose failures across algorithms, though the long metrics catalogue interrupts a first guided reading. |
| [Image classification with Vision Transformer](https://keras.io/examples/vision/image_classification_with_vision_transformer/) | 80 | 80 | 75 | **80** | The CIFAR patch grid connects image slicing to tokens, but the attention blocks arrive mainly as code. |
| [What is the receptive field in deep learning?](https://theaisummer.com/receptive-field/) | 80 | 81 | 80 | **80** | Dilation and pooling illustrations connect depth to context, but the tour of architectures leaves little implementation practice. |
| [Ensemble Learning: Stacking, Blending & Voting](https://medium.com/data-science/ensemble-learning-stacking-blending-voting-b37737c4f483) | 80 | 82 | 77 | **80** | Separate voting diagrams and test accuracies make aggregation concrete, but the soft vote gets little discussion of probability calibration. |
| [DETR (Transformers for Object Detection)](https://medium.com/data-science/detr-transformers-for-object-detection-a8b3327b737a) | 77 | 77 | 74 | **77** | The matching diagram and overlapping objects explain one-to-one detection, but no numerical cost matrix is solved. |
| [Zero-shot object detection](https://huggingface.co/docs/transformers/v4.38.1/en/tasks/zero_shot_object_detection) | 77 | 79 | 77 | **77** | Annotated predictions connect text and image prompts to actual detections, but failure cases receive little attention. |
| [Overview of GAN Structure](https://developers.google.com/machine-learning/gan/gan_structure) | 70 | 73 | 73 | **73** | Successive diagrams build the adversarial loop one component at a time, though they omit a worked training step and failure cases. |
| [What is Machine Learning?](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) | 72 | 72 | 69 | **72** | Weather clusters and short quizzes distinguish learning tasks, but readers never fit a model or investigate a failed prediction. |
| [Packaging and Shipping Code](https://missing.csail.mit.edu/2026/shipping-code/) | 67 | 72 | 65 | **67** | The library versus application dependency example motivates version constraints, but the long sequence of deployment topics lacks a diagram connecting them. |
| [Building and publishing a package](https://docs.astral.sh/uv/guides/package/) | 62 | 66 | 59 | **62** | The isolated installation check catches local imports after publishing, though placeholders leave readers to assemble their own project. |
| [Introduction to ONNX](https://docs.pytorch.org/tutorials/beginner/onnx/intro_onnx.html) | 41 | 44 | 41 | **41** | The exporter overview explains graph capture, but the runnable check stops at dependency imports. |

## Previously reviewed candidates below the threshold

The Keras depth tutorial also lacked a source thumbnail.

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [Monocular depth estimation](https://keras.io/examples/vision/depth_estimation/) | 80 | 85 | 88 | **85** | Depth maps and a point cloud ground the prediction target but scale ambiguity deserves more attention. |
| [Interacting with CLIP](https://github.com/openai/CLIP/blob/d05afc436d78f1c48dc0dbf8e5980a9d471f35f6/notebooks/Interacting_with_CLIP.ipynb) | 84 | 84 | 91 | **84** | The similarity matrix links images to prompts but prompt sensitivity receives little analysis. |
| [Linear Regression](https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_linear-regression/linear-regression.md) | 84 | 87 | 84 | **84** | Least squares connects analytic and minibatch solutions, though figures do little to trace optimization. |
| [DETR: Object Detection with Transformers (2020)](https://naokishibuya.github.io/blog/2022-10-30-detr-object-detection-with-transformers-2020/) | 82 | 84 | 85 | **84** | Query diagrams connect parallel decoding to set loss but lack a numerical matching exercise. |
| [Image classification from scratch](https://keras.io/examples/vision/image_classification_from_scratch/) | 82 | 87 | 84 | **84** | Corrupted files and augmented pet images make preprocessing concrete but the network design is less explained. |
| [Recurrent Neural Networks](https://naokishibuya.github.io/blog/2021-09-20-recurrent-neural-networks/) | 84 | 84 | 78 | **84** | Unfolding recurrent blocks prepares readers for teacher forcing, but numeric state updates are missing. |
| [Time travel](https://github.com/langchain-ai/langchain-academy/blob/c91e13b761d58623e331d4019ede9d24157b342d/module-3/time-travel.ipynb) | 84 | 82 | 84 | **84** | Changing a multiplication by message ID distinguishes replay from forking, but verbose checkpoints obscure the change. |
| [Image registration and stitching with ORB and RANSAC](https://peerj.com/articles/453/) | 84 | 84 | 87 | **84** | Petra matches reveal RANSAC rejection and seam artifacts but missing imports and unmasked background values undermine the merge code. |
| [Self-supervised contrastive learning with SimSiam](https://keras.io/examples/vision/simsiam/) | 86 | 82 | 84 | **84** | Paired CIFAR views and the loss curve anchor self-supervision, though the stop-gradient path lacks a diagram. |
| [FCN: Fully Convolutional Networks (2014)](https://naokishibuya.github.io/blog/2022-09-08-fcn-2014/) | 81 | 84 | 85 | **84** | Cat heatmaps and mask comparisons expose coarse output and explain feature fusion without code. |
| [Efficient Object Detection with YOLOV8 and KerasCV](https://keras.io/examples/vision/yolov8/) | 82 | 85 | 84 | **84** | Box overlays make augmentation and variable object counts concrete but YOLO internals receive less attention. |
| [Docker for beginners](https://github.com/prakhar1989/docker-curriculum/blob/4e253f70b27a6cd0740411dd1c4197b0af9e8857/tutorial/src/index.md) | 81 | 83 | 86 | **83** | A cat app introduces container deployment but lengthy cloud instructions date quickly. |
| [Handwriting recognition](https://keras.io/examples/vision/handwriting_recognition/) | 83 | 83 | 90 | **83** | Word crops and predictions anchor resizing and decoding but alignment mechanics are brief. |
| [3 morphological operations](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/3_morphological_operations.ipynb) | 80 | 83 | 87 | **83** | Binary shapes build toward galaxy extraction but the sparse headings obscure transitions. |
| [Setup Trusted Publishing for secure and automated publishing via GitHub Actions](https://www.pyopensci.org/python-package-guide/tutorials/trusted-publishing.html) | 84 | 83 | 83 | **83** | Release screenshots connect workflow artifacts to publishing permissions with limited recovery examples. |
| [Introduction to SIFT (Scale-Invariant Feature Transform)](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_features/py_sift_intro/py_sift_intro.markdown) | 83 | 83 | 84 | **83** | Scale grids clarify extrema but descriptor matching is deferred. |
| [Vision Transformers](https://github.com/phlippe/uvadlc_notebooks/blob/c7d9e18f42fee53bc8925f08ec2358371b1e9200/docs/tutorial_notebooks/tutorial15/Vision_Transformer.ipynb) | 85 | 83 | 83 | **83** | Patch code and normalization diagrams ground a CIFAR experiment but attention maps are scarce. |
| [Mask R-CNN: Faster R-CNN + Mask Branch (2017)](https://naokishibuya.github.io/blog/2022-10-18-mask-r-cnn-faster-r-cnn-mask-branch-2017/) | 77 | 83 | 86 | **83** | An overlaid grid makes alignment errors tangible but interpolation lacks a numerical calculation. |
| [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) | 85 | 81 | 83 | **83** | Matching diagrams to routing code clarifies control flow but failure handling varies across patterns. |
| [Multimodal Similarity Search on the WikiArt Dataset](https://github.com/milvus-io/bootcamp/blob/b2be8cc8308ec33c0cf957929b4f208d85b758a9/tutorials/quickstart/multimodal_retrieval_wikiart.ipynb) | 83 | 92 | 83 | **83** | Ranked paintings make normalized similarity inspectable but weak matches get little analysis. |
| [Toolformer (2023-02)](https://naokishibuya.github.io/blog/2023-02-19-toolformer-2023/) | 83 | 82 | 77 | **82** | Annotated API calls explain filtering and its limits but benchmarks replace a runnable example. |
| [Create a pure Python package](https://www.pyopensci.org/python-package-guide/tutorials/create-python-package.html) | 82 | 84 | 76 | **82** | A local package installation ties metadata to imports, though troubleshooting remains narrow. |
| [Image Pyramids](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_imgproc/py_pyramids/py_pyramids.markdown) | 80 | 84 | 82 | **82** | The apple-orange seam motivates multiscale blending but the five-pixel description oversimplifies Gaussian reduction. |
| [Ensemble Learning and Random Forests](https://github.com/ageron/handson-ml3/blob/ef1c9f5ab11083584635b9b3a7846f49c58a6084/07_ensemble_learning_and_random_forests.ipynb) | 84 | 81 | 81 | **81** | Voting simulations and decision plots support ensemble comparisons but code often precedes explanation. |
| [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) | 80 | 81 | 83 | **81** | Labeled exchanges clarify message fields but the QUIC discussion is dated. |
| [Learn about Building a Python Package](https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-distribution-files-sdist-wheel.html) | 80 | 80 | 82 | **80** | Project metadata maps to visible PyPI fields but build failures receive little attention. |
| [Python Types Intro](https://fastapi.tiangolo.com/python-types/) | 80 | 83 | 80 | **80** | Editor completions motivate annotations clearly before the lesson becomes a catalog of types. |
| [Multimodal RAG with Milvus 🖼️](https://github.com/milvus-io/bootcamp/blob/b2be8cc8308ec33c0cf957929b4f208d85b758a9/tutorials/quickstart/multimodal_rag_with_milvus.ipynb) | 78 | 79 | 80 | **79** | Product grids connect embedding search to selection but few misses are examined. |
| [Multi-container apps](https://github.com/docker/getting-started/blob/2fc666a7bcdcf7b80624926413bdc2013849e728/docs/tutorial/multi-container-apps/index.md) | 79 | 84 | 78 | **79** | A DNS lookup tests MySQL discovery, though the two-box diagram omits network details. |
| [YOLOE-26 Open-Vocabulary Detection and Segmentation with OpenVINO™](https://github.com/openvinotoolkit/openvino_notebooks/blob/bc29c38ca6443a097ca8c98ced4013710c880165/notebooks/yolov26-optimization/yoloe-26-open-vocabulary.ipynb) | 79 | 81 | 79 | **79** | Repeating a street scene shows prompt effects but model conversion crowds out error analysis. |
| [Image similarity estimation using a Siamese Network with a triplet loss](https://keras.io/examples/vision/siamese_network/) | 78 | 79 | 85 | **79** | Triplets clarify which examples should move together but hard negative selection gets little attention. |
| [Fine tune RT DETR on a custom dataset](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/RT-DETR/Fine_tune_RT_DETR_on_a_custom_dataset.ipynb) | 83 | 79 | 78 | **79** | Protective equipment boxes motivate clipping and format conversion but installation conflicts hinder reproduction. |
| [Visualizing what convnets learn](https://keras.io/examples/vision/visualizing_what_convnets_learn/) | 75 | 79 | 83 | **79** | Filter grids reveal learned textures but intermediate ascent steps remain hidden. |
| [SSD: Single Shot MultiBox Detector](https://naokishibuya.github.io/blog/2022-07-31-ssd-single-shot-multibox-detector/) | 79 | 78 | 88 | **79** | Default box diagrams explain output counts across scales, though training assignments get little detail. |
| [CTC Word Beam Search Decoding Algorithm](https://github.com/githubharald/CTCWordBeamSearch/blob/6ae8c87265245b7d73f723f56560664ea182ddbb/README.md) | 78 | 79 | 78 | **78** | A handwritten number exposes dictionary constraints but the implementation guide skips the full beam recurrence. |
| [CS50 · Testing, CI/CD and Docker](https://cs50.harvard.edu/web/2020/notes/7/) | 71 | 78 | 78 | **78** | Flight tests connect server responses to CI but the jump to containers broadens scope abruptly. |
| [CS50 · File I/O](https://cs50.harvard.edu/python/notes/6/) | 77 | 82 | 78 | **78** | Quoted student fields motivate CSV parsing, while the cat illustrations barely explain file handling. |
| [CS50 · Unit tests](https://cs50.harvard.edu/python/notes/5/) | 75 | 78 | 78 | **78** | A deliberately broken square function motivates separate pytest cases with minimal visual support. |
| [CS50 · Python and decorators](https://cs50.harvard.edu/web/2020/notes/2/) | 78 | 79 | 73 | **78** | Real tracebacks ground exception handling, though rapid topic changes limit continuity. |
| [DEtection TRansformer (DETR)](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/chapters/en/unit3/vision-transformers/detr.mdx) | 74 | 77 | 78 | **77** | Query variants explain convergence concerns but matching lacks a numerical walkthrough. |
| [Our application](https://github.com/docker/getting-started/blob/2fc666a7bcdcf7b80624926413bdc2013849e728/docs/tutorial/our-application/index.md) | 75 | 81 | 77 | **77** | The to-do app gives a visible build target but image layers remain abstract. |
| [Test Types for Python packages](https://www.pyopensci.org/python-package-guide/tests/test-types.html) | 78 | 63 | 77 | **77** | Temperature conversion connects unit and integration tests but puzzle pieces obscure actual test boundaries. |
| [HNSW in Faiss](https://github.com/pinecone-io/examples/blob/22ceec40536f29bbe192625493b6ad2474d0a423/learn/search/faiss-ebook/hnsw-faiss/hnsw_faiss.ipynb) | 65 | 79 | 76 | **76** | Parameter sweeps reveal recall tradeoffs but the graph traversal itself lacks a visual walkthrough. |
| [ViT: Vision Transformer (2020)](https://naokishibuya.github.io/blog/2022-11-02-vit-vision-transformer-image-classifier-2020/) | 74 | 76 | 83 | **76** | Patches lead into attention and dataset comparisons but the walkthrough lacks shape checks. |
| [Document parsing with GLM-OCR and OpenVINO](https://github.com/openvinotoolkit/openvino_notebooks/blob/bc29c38ca6443a097ca8c98ced4013710c880165/notebooks/glm-ocr/glm-ocr.ipynb) | 76 | 77 | 74 | **76** | Invoices and formulas exercise layout parsing, with little quantitative OCR error analysis. |
| [Understanding Features](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/py_tutorials/py_features/py_features_meaning/py_features_meaning.markdown) | 76 | 79 | 76 | **76** | Locating building patches makes corner distinctiveness obvious but no quantitative detector follows. |
| [CS50 · Scalability and security](https://cs50.harvard.edu/web/2020/notes/8/) | 76 | 77 | 76 | **76** | Server diagrams clarify load balancing but coverage broadens before one system is fully tested. |
| [FPN: Feature Pyramid Network (2016)](https://naokishibuya.github.io/blog/2022-08-21-fpn-2016/) | 70 | 75 | 81 | **75** | Pyramid sketches motivate multiscale fusion but the original FPN adds lateral features instead of concatenating. |
| [Fine tuning Conditional DETR on custom dataset (balloon)](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/Conditional%20DETR/Fine_tuning_Conditional_DETR_on_custom_dataset_%28balloon%29.ipynb) | 73 | 77 | 75 | **75** | Balloon annotations lead to scored detections but undefined evaluation entries receive little interpretation. |
| [Understanding AI Agents through the Thought-Action-Observation Cycle](https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure) | 74 | 77 | 75 | **75** | A weather lookup illustrates each agent step but never encounters a failed tool call. |
| [Vanishing Gradient Problem](https://naokishibuya.github.io/blog/2021-08-15-vanishing-gradient-problem/) | 74 | 74 | 73 | **74** | Sigmoid derivatives motivate alternatives, though activation variants displace a full gradient trace. |
| [Understanding DETR: Object Detection with Transformers](https://mseyfi.github.io/posts/DETR.html) | 72 | 74 | 77 | **74** | Attention shapes clarify decoder flow but the proposed negative log matching cost differs from original DETR’s negative probability. |
| [Decorators](https://book.pythontips.com/en/latest/decorators.html) | 70 | 74 | 74 | **74** | Nested functions lead to logging and lost metadata without a call-flow picture. |
| [Panoramic image stitcher with SIFT](https://github.com/guilhermetiaki/panorama) | 69 | 74 | 73 | **73** | Skyline crops reveal false matches before ratio filtering, but the text reduces a homography to a camera angle and ignores visible exposure seams. |
| [DETR](https://imvision12.github.io/ZeroModels/detr/) | 73 | 79 | 69 | **73** | Batched boxes and a segmentation mask illustrate output conversion, though the API reference omits training and matching. |
| [Contrastive Language-Image Pre-training (CLIP)](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/chapters/en/unit4/multimodal-models/clip-and-relatives/clip.mdx) | 73 | 79 | 71 | **73** | A paired similarity matrix introduces contrastive learning, but the loss lacks a numeric example. |
| [Image segmentation with a U-Net-like architecture](https://keras.io/examples/vision/oxford_pets_image_segmentation/) | 72 | 72 | 70 | **72** | Pet masks reveal prediction errors, but the fragmented output receives little diagnosis. |
| [Multimodal RAG for video analytics with LlamaIndex](https://github.com/openvinotoolkit/openvino_notebooks/blob/bc29c38ca6443a097ca8c98ced4013710c880165/notebooks/multimodal-rag/multimodal-rag-llamaindex.ipynb) | 72 | 65 | 73 | **72** | Video indexing leads to a working query workflow, but frame selection errors lack analysis. |
| [Fine-tune TrOCR on the IAM Handwriting Database](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/TrOCR/Fine_tune_TrOCR_on_IAM_Handwriting_Database_using_Seq2SeqTrainer.ipynb) | 71 | 70 | 72 | **71** | Handwritten lines connect encoding to character errors, but random splitting leaves writer overlap unchecked. |
| [YOLO](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/chapters/en/unit2/cnns/yolo.mdx) | 69 | 71 | 83 | **71** | Proposal diagrams motivate one-pass detection but version coverage crowds out implementation. |
| [OneFormer: One Transformer to Rule Universal Image Segmentation](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/chapters/en/unit3/vision-transformers/oneformer.mdx) | 71 | 69 | 73 | **71** | Task diagrams clarify shared segmentation components but the example scarcely probes competing tasks. |
| [PDF converting with olmOCR model and OpenVINO](https://github.com/openvinotoolkit/openvino_notebooks/blob/bc29c38ca6443a097ca8c98ced4013710c880165/notebooks/olmocr-pdf-vlm/olmocr-pdf-vlm.ipynb) | 71 | 70 | 71 | **71** | The annotated paper grounds PDF conversion, but layout failures receive little analysis. |
| [Python packaging 101](https://www.pyopensci.org/python-package-guide/tutorials/intro.html) | 69 | 71 | 71 | **71** | A toolbox and release diagrams orient beginners but defer most installation practice. |
| [Agentic RAG](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/05-agentic-rag/README.md) | 67 | 69 | 72 | **69** | Feedback diagrams show retrieval retries but product planning examples lack runnable traces. |
| [Fine tune TrOCR on IAM Handwriting Database using native PyTorch](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/TrOCR/Fine_tune_TrOCR_on_IAM_Handwriting_Database_using_native_PyTorch.ipynb) | 75 | 67 | 69 | **69** | Handwriting preprocessing leads to character error scoring, though an interrupted validation trace obscures the outcome. |
| [LoRA (Low-Rank Adaptation)](https://huggingface.co/learn/llm-course/en/chapter11/4) | 65 | 69 | 70 | **69** | Adapter swapping is tangible but low rank lacks a small worked matrix. |
| [Building a Convolution/Batch Norm fuser with torch.compile](https://github.com/pytorch/tutorials/blob/1e1809dbe63b5d49531bbf1dd8e58b2876d2bc23/intermediate_source/torch_compile_conv_bn_fuser.py) | 69 | 69 | 71 | **69** | Nested modules motivate graph fusion but graph rewrites need a diagram. |
| [Handwritten Text Recognition with TensorFlow](https://github.com/githubharald/SimpleHTR/blob/bc16124f286b6877d64ea4d435764b252d2a56fd/README.md) | 67 | 68 | 68 | **68** | The filled example reveals dictionary benefits but the vocabulary includes validation words. |
| [Writing tests with GitHub Copilot](https://docs.github.com/en/copilot/tutorials/write-tests) | 70 | 68 | 59 | **68** | Account withdrawals motivate exceptions and mocks but generated coverage is hard to visualize. |
| [AKAZE and ORB planar tracking](https://github.com/opencv/opencv/blob/3b97711e5f3006badbf7a6bd03fc7fc9f192571b/doc/tutorials/features/akaze_tracking/akaze_tracking.markdown) | 67 | 67 | 68 | **67** | Inlier counts ground tracker comparison but the long C++ listing precedes key explanations. |
| [Multimodal Object Detection (OWL-ViT)](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/chapters/en/unit4/multimodal-models/clip-and-relatives/owl_vit.mdx) | 66 | 67 | 65 | **66** | Text queries lead to cat boxes, with little analysis of prompt or threshold sensitivity. |
| [Int8 quantization in Keras](https://keras.io/guides/int8_quantization_in_keras/) | 65 | 67 | 60 | **65** | Scaling and model sizes make compression concrete, with limited accuracy testing. |
| [GPU Quantization with TorchAO](https://github.com/pytorch/tutorials/blob/1e1809dbe63b5d49531bbf1dd8e58b2876d2bc23/unstable_source/gpu_quantization_torchao_tutorial.py) | 63 | 61 | 63 | **63** | End-to-end timing tests challenge layer speedups, though bottlenecks lack visual explanation. |
| [Inference with Deformable DETR (CPU)](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/Deformable-DETR/Inference_with_Deformable_DETR_%28CPU%29.ipynb) | 62 | 67 | 62 | **62** | Annotated cats show postprocessing clearly but deformable attention is never opened up. |
| [DETR](https://github.com/huggingface/computer-vision-course/blob/8569c3cbd2f8960bcb55dec429015620e1a1b129/notebooks/Unit%203%20-%20Vision%20Transformers/DETR.ipynb) | 58 | 64 | 62 | **62** | Cat detections connect output tensor shapes to filtered boxes but leave query assignment unexplained. |
| [5 ransac](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/5_ransac.ipynb) | 58 | 61 | 63 | **61** | A noisy solar rim motivates consensus fitting but no rendered inliers verify the result. |
| [Clean Code Python](https://github.com/zedr/clean-code-python/blob/dfa0f7c24a4f75ddd5763291b498dd2a9cb73db2/README.md) | 56 | 60 | 57 | **57** | Paired Python rewrites clarify naming but disconnected rules give limited help with tradeoffs. |
| [adv4 warping](https://github.com/scikit-image/skimage-tutorials/blob/26e2d4d27113a86b9dd99dc7e559ab25aa782436/lectures/solutions/adv4_warping.ipynb) | 61 | 52 | 50 | **52** | Inverse coordinate code handles boundaries but the tile image lacks a rendered correction. |
| [Adoption Guide: New Projects vs. Established Codebases](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/adoption-guide.md) | 48 | 49 | 45 | **48** | Distinct adoption paths clarify sequencing, but the zero-risk review claim is unsupported. |
| [Skills For Real Engineers](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/README.md) | 45 | 46 | 34 | **45** | A test loop grounds the workflow advice, but the reference list lacks a sustained demonstration. |

## External candidates reviewed for DETR

Redistribution rights remain unverified. The first article clears the teaching threshold.

| Reading | A | B | C | Median | Evidence from the median review |
|---|---:|---:|---:|---:|---|
| [Sreedath Panat and Mayank Pratap Singh — Detection Transformer](https://blogs.mayankpratapsingh.in/chapters/detection-transformer) | 89 | 89 | 91 | **89** | The four-job matrix makes assignment concrete and disjoint horse boxes motivate GIoU but the single-object shortcut overlooks class cost. |
| [Aman Arora — The Annotated DETR](https://amaarora.github.io/posts/2021-07-26-annotateddetr.html) | 86 | 85 | 88 | **86** | Two differently sized images anchor the padding and attention code, but the walkthrough ends before matching and loss. |
| [Sherif Ahmed — DETR](https://sh-31.github.io/blogs/detection-transformer/) | 83 | 84 | 86 | **84** | Worker assignments and colored slots clarify matching but the training section substitutes smooth L1 for original DETR’s L1. |
| [DETR — Data Notes](https://dorzv.github.io/data-notes/posts/detr-end-to-end-object-detection-with-transformers/index.html) | 83 | 83 | 85 | **83** | Query plots and bus boxes ground the matching and GIoU equations but a numerical assignment is missing. |
| [DETR — Eric Wiener](https://ericwiener.github.io/ai-notes/Research-Papers/DETR) | 67 | 70 | 74 | **70** | Code excerpts clarify query placement and distinguish probability from log loss but the expanded formula leaves L1 outside the foreground indicator. |

## Removed agent-workflow readings

These assessments are retained as historical records.

| Reading | A | B | C | Median | Evidence |
|---|---:|---:|---:|---:|---|
| [A support agent that retries, escalates and resumes](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api) | 94 | 88 | 94 | **94** | The same support email connects state design to retries and approval, with some external actions simulated. |
| [Retrieval, grading and query rewriting](https://docs.langchain.com/oss/python/langgraph/agentic-rag) | 85 | 83 | 87 | **85** | Rejected context leads to a visible rewrite loop, though repeated rejection lacks an explicit stopping rule. |
| [Building a research assistant with parallel interviews](https://github.com/langchain-ai/langchain-academy/blob/c91e13b761d58623e331d4019ede9d24157b342d/module-4/research-assistant.ipynb) | 86 | 85 | 83 | **85** | Analyst feedback and interview graphs explain parallel report assembly but generated reports bury evaluation. |

## Checking the copies

Use Python 3.11 or later with lxml, Pillow, PyYAML, Pandoc and Git. The conversion used Pandoc 3.1.11.1. Place each repository from [sources.json](sources.json) at its recorded revision in a cache folder under its top-level key. Include its assets and notices. In the cache’s linked directory, save the files in [linked.json](linked.json) by their recorded names and all [web pages](web.json) by snapshot name. Distill figure keys 0–7 refer to static captures of the article’s diagrams. Figure 8 is a local plot of its embedded chart data. Use the corresponding PNGs from the reading’s media directory, matching their filename prefixes to the hashes. Google’s examples are expanded and answer explanations are folded. Writing good code is regenerated directly from the local course chapter. Changes on the live sites can prevent a later exact match.

```sh
python tools/import_readings.py /path/to/cache --check
python tools/check_reading_scores.py
```

The importer checks upstream Git blobs and linked file hashes, rebuilds the Markdown body and compares it against the committed copies and [verification manifest](checksums.json). It checks the published scikit-learn cells against the corresponding notebooks, and CS50 code blocks against the HTML. One large PNG is re-encoded as lossless WebP with identical decoded RGBA pixels. Web demos and alternative language tabs may require the original site. These checks verify reproducibility. They cannot guarantee identical layout or math display in every viewer.
