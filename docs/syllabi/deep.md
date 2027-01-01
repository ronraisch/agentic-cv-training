# 4 · Deep learning, open models and video

<!-- trainee-navigation -->
[← Previous — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md) · [Next → — Deep Learning course videos and reading](../reading/deep.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md) · [Study plan and self-checks](../reading/chapter-index.md#stage-deep) · [Open the offline syllabus](../reading/chapter-index.html#stage-deep)

Follow an image or video through a neural network and see what the model learns.
You'll try models on real examples, check what goes wrong and hand off a working result
that a teammate can run.

Start with a car that disappears from a crowded frame. A convolution can
respond to its edges, yet the detector can still miss it. Check which feature
cells saw it, which boxes were trained to find it and which predictions survived
duplicate removal. Later, when a Transformer uses a fixed number of output slots,
ask which of those failure modes changed.

Use [Stanford’s data and model setup](../../readings/cs231n-neural-networks-2.html) before [batch, layer and group normalization](../../readings/normalization.html). Draw the values that contribute to the mean for one activation. Then work through [monitoring training](../../readings/cs231n-neural-networks-3.html).

Before the first detector experiment, use the [PyTorch Blitz](../../readings/pytorch-blitz.html) to make a [tiny image classifier notebook](../lessons/04-torch.md#notebook-exercise--can-you-tell-a-horizontal-stripe-from-a-vertical-one) and explain each cell to your mentor.

## Explain the architecture before training it

Use one experiment for your first pass. Keep the longer CNN surveys for questions that come up while you draw. Start with [Architecture tradeoffs](../../readings/architecture-choices.md) after learning convolution and backpropagation. Run the [local experiment](../../readings/architecture/experiment.py) and draw a ResNet block. Explain how a signal and a gradient travel through it. Then draw an Inception or MobileNetV2 block without the diagram. Predict what changes in compute, memory and information flow if you remove one operation.

Before the first run, repeat the [two-box calculation](ml.md#what-if-the-best-box-comes-second) with the scores reversed. For detection, sketch the dog and cat example. Trace where proposals come from and which work repeats in R-CNN, Fast R-CNN and Faster R-CNN. Compare that with the prediction grids in YOLO and [SSD](../../readings/dl-ssd.md). Add FPN and then a BiFPN return path to the drawing. For each change, name a failure it could fix and a measurement that would change your mind.

## Topics and local reading

Use the [study plan](../reading/chapter-index.md#stage-deep) to choose between reading and watching, see which materials go together and check your understanding. Use the other references below for extra practice.

Recommended first (optional) · 3Blue1Brown · Start with [Neural networks](../../readings/intuition/neural-networks.html). Before optimization, try [Gradient descent](../../readings/intuition/gradient-descent.html). Inspect [what a trained network learns](../../readings/intuition/neural-network-analysis.html), then use [Backpropagation calculus](../../readings/intuition/backpropagation-calculus.html) before the CS231n derivation.

Recommended first (optional) · 3Blue1Brown · Read [Transformers](../../readings/intuition/gpt.html), [Attention](../../readings/intuition/attention.html) and [MLPs](../../readings/intuition/mlp.html). When you return to vision, ask which operations mix information across patches and which act on a single patch.

Start with the [illustrated readings for this stage](../../readings/README.md#deep-learning).

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Classification, loss and training | [Neural networks, backpropagation, optimization and reliable training](../reading/dl-training.md); [Learning paradigms, probability, estimation and linear models](../reading/ml-foundations.md) | Follow CS231n lectures 1–4: linear classifiers, regularization, optimization, neural nets and backprop. |
| CNNs, training practice and architectures | [CNNs, receptive fields and efficient architecture families](../reading/dl-cnns.md); [Neural networks, backpropagation, optimization and reliable training](../reading/dl-training.md) · [Architecture tradeoffs](../../readings/architecture-choices.md) · [MIT · Convolutional neural networks](../../readings/mit-cnn.md) · [Computing receptive fields](../../readings/receptive-fields.html) | Lectures 5–6: convolution, receptive fields, normalization, initialization and efficient architectures. |
| Feature maps and transfer | [Feature maps: what the backbone keeps](../reading/dl-feature-maps.md) · [Grad-CAM](../../readings/grad-cam.html) · [May the best explanation win](../../readings/cam-metrics.md) | Build a heatmap, then explain why hiding important pixels can increase confidence. Compare two ways to replace the hidden pixels. Read a spatial tensor, compare strides and choose a feature layer for transfer. |
| Detection and segmentation survey | [Detection, segmentation, OCR and the retained paper families](../reading/dl-detection.md) · [SSD and anchor matching](../../readings/dl-ssd.md) | Lecture 9 and wider families, including two-stage and single-stage detection, OCR and face embeddings. |
| Sequences | [RNNs, LSTMs, temporal models and video understanding](../reading/dl-sequences.md) | Explain recurrent state and temporal context for video. |
| Transformers and ViT | [The Transformer: from translation to self-attention](../reading/dl-attention.md); [Vision Transformers: from image patches to features](../reading/dl-vit.md) · [Build a ViT in PyTorch](../../readings/dl-vit.md) | Trace translation through encoder and decoder. A 224 × 224 image gives 196 non-overlapping 16 × 16 patches. What changes when you halve the patch width? Explain where position enters the model. Full paper replication is optional. |
| Task heads on visual embeddings | [Classification heads on CNN and Transformer embeddings](../reading/dl-classification-head.md); [Detection heads: dense CNNs and DETR-style decoders](../reading/dl-detection-head.md); [Segmentation heads: feature grids, skip connections and mask queries](../reading/dl-segmentation-head.md) | Follow CNN maps or patch tokens through pooling, box prediction or mask decoding. After attention and dense prediction, compare the two possible [DETR assignments](../reading/dl-detection-head.md#set-detection). |
| Architecture and training intuition | [Deep learning intuition: find the bottleneck](../reading/dl-intuition.md) | Diagnose missing training signal, anchor assignment, query limits and architecture trade-offs. |
| Self-supervision and embeddings | [Face verification thresholds](../../readings/face-verification.md) · [Self-supervision, contrastive learning, DINO and transferable embeddings](../reading/dl-self-supervision.md) | Lecture 12: contrastive/triplet objectives, teacher/student learning and DINO encoders. |
| Generative models and depth | [Autoencoders, VAEs, GANs and diffusion](../reading/dl-generative.md); [Depth maps and optional camera pose](../reading/dl-3d.md) · [MIT · Learning 3D](../../readings/mit-depth.md) | Describe how each model generates a sample. Distinguish relative and metric depth. Camera pose is optional. |
| Vision-language and retrieval | [CLIP, VLMs, open-vocabulary detection and open-model use](../reading/dl-vision-language.md); [Vector search, quantization, RAG and retrieval evaluation](../reading/dl-retrieval.md) · [HNSW Lab](../../readings/hnsw-lab.html) | Lecture 16 plus the developer primer: CLIP/VLM/open-vocabulary localization, vectors, quantization, ANN and RAG. |
| Adaptation, optimization and handover | [Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) | Fine-tuning, LoRA, quantization, compilation, loading and verified standalone inference. |

## Practical work

- [YOLO11 oriented detection and experiments](../../labs/research/04-oriented-detection.md). Reuse the baseline and change one training setting at a time. If both optimizer and schedule change, what can you attribute to either one?
- [Cloud segmentation research project](../../labs/research/04-clouds.md). Two masks hide the same area but only one hides a vehicle. Which mistake costs more? Agree on the treatment of thin cloud before choosing a threshold.
- [Ordinary-camera video](../../labs/research/05-video.md), including the [open-model probe](../lessons/07-open-models.md#one-hour-intuition-probe-not-three-deployments) before the baseline
- [RabbitMQ/SAM3 and detector training](../../labs/research/05b-rabbitmq-sam3-detector.md)
- [Operational handover](../../labs/research/06-handover.md)

<a name="what-should-you-check-before-handing-over"></a>

### Checks before handover

- In the [RAG example](../reading/dl-retrieval.md#rag), keep the right record at rank one and cut its sensor field out of the prompt. Explain why mean reciprocal rank stays the same even though the answer loses its evidence.
- In the [video lab](../../labs/research/05-video.md), a road appears from 4.25 to 4.75 seconds. Would sampling at whole seconds catch it? Shift the samples by half a second. Then reverse those same frames. Which questions depend on order?
- Before [detector training](../../labs/research/05b-rabbitmq-sam3-detector.md), split by scene and inspect an independent sample for missing and spurious labels. Stop the worker after it saves a result but before it acknowledges the message. Check that redelivery leaves one durable result.
- At [handover](../../labs/research/06-handover.md), have a peer reload the saved model in a clean process. Compare timestamps and predictions with the service, then try a new clip.

Both teams should explain [relative and metric depth](../reading/dl-3d.md) and [check dense correspondences](../reading/cv-geometry.md#checking-dense-matches). Pick an extension if it helps your project. For masks, compare decoder artifacts along a straight edge. For video restoration, keep the target frame fixed, remove a neighboring frame and look for flicker or invented detail near occlusions.

Companion lessons: [Training and inference](../lessons/04-torch.md) · [Cloud segmentation](../lessons/05-clouds.md) · [Video](../lessons/06-video.md) · [Open models](../lessons/07-open-models.md).

## Viewing and study

Recommended first-pass study: 16–26 h; viewing/reflection: 18–28 h. These ranges are estimates, not hard caps or measured course runtimes. Record actual effort and deepen unfamiliar subjects.
See [course videos](../reading/deep.md#videos-and-course-selection).

For the video route, use Stanford CS231n 2025 lectures 1–16. Start with an overview of 11 and 13–15. Michigan 2019 covers many of the same topics, so pick one course per topic. You can skip Robot Learning, Human-Centered AI and the DDPM implementation.

## Mentor conversations

Session 1: tensors, gradients, CNNs, attention and a checkpoint-to-consumer trace. Session 2: representations, detection/video, open-model failures and project choices. Ask for a simple sketch of each generative model. The final handover has its own verified demonstration.

The mentor continues using the existing theory questions. Understanding is assessed, not reading completion.

<!-- trainee-navigation -->
[← Previous — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md) · [Next → — Deep Learning course videos and reading](../reading/deep.md)
<!-- /trainee-navigation -->
