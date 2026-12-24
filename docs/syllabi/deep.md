# 4 · Deep learning, open models and video

<!-- trainee-navigation -->
[← Previous — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md) · [Next → — Deep Learning course videos and reading](../reading/deep.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md)

Follow an image or video through a neural network and see what the model learns.
You'll try models on real examples, check what goes wrong and hand off a working result
that a teammate can run.

## Topics and local reading

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Classification, loss and training | [Neural networks, backpropagation, optimization and reliable training](../reading/dl-training.md); [Learning paradigms, probability, estimation and linear models](../reading/ml-foundations.md) | Follow CS231n lectures 1–4: linear classifiers, regularization, optimization, neural nets and backprop. |
| CNNs and fully convolutional networks | [CNNs, receptive fields and efficient architecture families](../reading/dl-cnns.md); [Neural networks, backpropagation, optimization and reliable training](../reading/dl-training.md) | Trace one filter, derive receptive field and stride, then turn a classifier into a grid of predictions. |
| Feature maps and transfer | [Feature maps: what the backbone keeps](../reading/dl-feature-maps.md) | Read a spatial tensor, compare strides and choose a feature layer for transfer. |
| Conventional detection and segmentation | [Detection, segmentation, OCR and the retained paper families](../reading/dl-detection.md) | Follow R-CNN and YOLO from proposals or cells through anchor assignment, box decoding and NMS. Distinguish semantic and instance masks. Recognize the roles of RetinaFace and ArcFace. |
| Sequences | [RNNs, LSTMs, temporal models and video understanding](../reading/dl-sequences.md) | Sketch how an RNN remembers a frame and how an LSTM keeps or replaces information. Test a clip in reverse. |
| Transformers and ViT | [The Transformer: from translation to self-attention](../reading/dl-attention.md); [Vision Transformers: from image patches to features](../reading/dl-vit.md) | Trace translation through encoder and decoder, then turn image patches into contextualized features. |
| Task heads on visual embeddings | [Classification heads on CNN and Transformer embeddings](../reading/dl-classification-head.md); [Detection heads: dense CNNs and DETR-style decoders](../reading/dl-detection-head.md); [Segmentation heads: feature grids, skip connections and mask queries](../reading/dl-segmentation-head.md) | Trace CNN maps and ViT tokens through pooling, DETR matching and mask decoding. Check small objects before and after filtering. |
| Architecture and training intuition | [Deep learning intuition: find the bottleneck](../reading/dl-intuition.md) | Diagnose missing training signal, anchor assignment, query limits and architecture trade-offs. |
| Self-supervision and embeddings | [Self-supervision, contrastive learning, DINO and transferable embeddings](../reading/dl-self-supervision.md) | Lecture 12: contrastive/triplet objectives, teacher/student learning and DINO encoders. |
| Generative models and depth | [Autoencoders, VAEs, GANs and diffusion](../reading/dl-generative.md); [Depth maps and optional camera pose](../reading/dl-3d.md) | Sketch autoencoders, VAEs, GANs, autoregressive and diffusion models. Explain the feedback between generator and discriminator. Calculate depth from disparity. Camera pose is optional. |
| Vision-language and retrieval | [CLIP, VLMs, open-vocabulary detection and open-model use](../reading/dl-vision-language.md); [Vector search, quantization, RAG and retrieval evaluation](../reading/dl-retrieval.md) | Compare encoders, region predictions and generated answers. Trace retrieval failures, compute MRR and handle instructions in retrieved documents as untrusted text in RAG. |
| Adaptation, optimization and handover | [Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) | Fine-tuning, LoRA, quantization, compilation, loading and verified standalone inference. |

## Practical work

- [YOLO11 oriented detection and experiments](../../labs/research/04-oriented-detection.md)
- [Cloud segmentation research project](../../labs/research/04-clouds.md)
- [Ordinary-camera video](../../labs/research/05-video.md), including the [open-model probe](../lessons/07-open-models.md#one-hour-intuition-probe-not-three-deployments) before the baseline
- [RabbitMQ/SAM3 and detector training](../../labs/research/05b-rabbitmq-sam3-detector.md)
- [Operational handover](../../labs/research/06-handover.md)

Companion lessons: [Training and inference](../lessons/04-torch.md) · [Cloud segmentation](../lessons/05-clouds.md) · [Video](../lessons/06-video.md) · [Open models](../lessons/07-open-models.md).

## Viewing and study

Recommended first-pass study: 16–26 h; viewing/reflection: 18–28 h. These ranges are estimates, not hard caps or measured course runtimes. Record actual effort and deepen unfamiliar subjects.
See [course videos](../reading/deep.md#videos-and-course-selection).

The local chapters teach the whole route offline. For optional Stanford CS231n 2025 viewing, follow lectures 1–6, then 9 on conventional detection, then 7, 8, 10, 12 and 16. Use 13–14 only for sketches of how images are generated. Study depth and disparity locally. Camera pose is optional. Michigan 2019 recordings are alternatives.

## Mentor conversations

Session 1: tensors, gradients, CNNs, attention and a checkpoint-to-consumer trace. Session 2: representations, detection/video, open-model failures and project choices. Ask for a simple sketch of each generative model. The final handover has its own verified demonstration.

The mentor continues using the existing theory questions. Understanding is assessed, not reading completion.

<!-- trainee-navigation -->
[← Previous — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md) · [Next → — Deep Learning course videos and reading](../reading/deep.md)
<!-- /trainee-navigation -->
