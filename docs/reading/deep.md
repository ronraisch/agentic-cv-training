# 4 · Deep learning, open models and video

<!-- trainee-navigation -->
[← Previous — Deep Learning syllabus](../syllabi/deep.md) · [Next → — Neural networks, backpropagation, optimization and reliable training](dl-training.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## One car. Three perfectly reasonable answers.

![A crop labelled car, a tight bounding box around the car, and a binary silhouette preserve different spatial information.](assets/openings/deep.svg)

<details>
<summary>Check your prediction</summary>

A class label tells you what is present. A box tells you where to crop. A mask tells you which pixels to keep. Once you choose the answer, you can work backward to decide what the network must remember.

</details>

Cover all but five pixels of the car. You might still guess what it is. Could you draw its outline? We’ll follow those pixels through a convolution, a patch embedding and several prediction heads. Later we’ll ask what changes when the car moves and how long a user has to wait for the answer.

Use the chapters offline. The video links below are optional companions for study. Check the syllabus for your assigned work.

<details>
<summary>On this page</summary>

- [Learning route and expected understanding](#learning-route-and-expected-understanding)

- [Practical work](#practical-work)

- [Videos and course selection](#videos-and-course-selection)

- [Mentor conversations](#mentor-conversations)

- [Original learner material](#original-learner-material)

- [Source limitations](#source-limitations)

</details>

## Learning route and expected understanding

Recommended first-pass study: 16–26 active hours; viewing/reflection: 18–28 active hours. These are planning ranges, not deadlines or measured full-course runtimes. Skip known explanations; deepen gaps. Record actual time.

| Topic | Local reading | What to understand and apply |
| --- | --- | --- |
| Classification, loss and training | [Neural networks, backpropagation, optimization and reliable training](dl-training.md)<br>[Learning paradigms, probability, estimation and linear models](ml-foundations.md) | Follow CS231n lectures 1–4: linear classifiers, regularization, optimization, neural nets and backprop. |
| CNNs and fully convolutional networks | [CNNs, receptive fields and efficient architecture families](dl-cnns.md)<br>[Neural networks, backpropagation, optimization and reliable training](dl-training.md) | Trace one filter, derive receptive field and stride, then turn a classifier into a grid of predictions. |
| Feature maps and transfer | [Feature maps: what the backbone keeps](dl-feature-maps.md) | Read a spatial tensor, compare strides and choose a feature layer for transfer. |
| Conventional detection and segmentation | [Detection, segmentation, OCR and the retained paper families](dl-detection.md) | Follow R-CNN and YOLO from proposals or cells through anchor assignment, box decoding and NMS. Distinguish semantic and instance masks. Recognize the roles of RetinaFace and ArcFace. |
| Sequences | [RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) | Sketch how an RNN remembers a frame and how an LSTM keeps or replaces information. Test a clip in reverse. |
| Transformers and ViT | [The Transformer: from translation to self-attention](dl-attention.md)<br>[Vision Transformers: from image patches to features](dl-vit.md) | Trace translation through encoder and decoder, then turn image patches into contextualized features. |
| Task heads on visual embeddings | [Classification heads on CNN and Transformer embeddings](dl-classification-head.md)<br>[Detection heads: dense CNNs and DETR-style decoders](dl-detection-head.md)<br>[Segmentation heads: feature grids, skip connections and mask queries](dl-segmentation-head.md) | Trace CNN maps and ViT tokens through pooling, DETR matching and mask decoding. Check small objects before and after filtering. |
| Architecture and training intuition | [Deep learning intuition: find the bottleneck](dl-intuition.md) | Diagnose missing training signal, anchor assignment, query limits and architecture trade-offs. |
| Self-supervision and embeddings | [Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) | Lecture 12: contrastive/triplet objectives, teacher/student learning and DINO encoders. |
| Generative models and depth | [Autoencoders, VAEs, GANs and diffusion](dl-generative.md)<br>[Depth maps and optional camera pose](dl-3d.md) | Sketch autoencoders, VAEs, GANs, autoregressive and diffusion models. Explain the feedback between generator and discriminator. Calculate depth from disparity. Camera pose is optional. |
| Vision-language and retrieval | [CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md)<br>[Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md) | Compare encoders, region predictions and generated answers. Trace retrieval failures, compute MRR and handle instructions in retrieved documents as untrusted text in RAG. |
| Adaptation, optimization and handover | [Transfer learning, LoRA, quantization, compilation and inference](dl-deployment.md) | Fine-tuning, LoRA, quantization, compilation, loading and verified standalone inference. |

## Practical work

Follow the [current syllabus assignment sequence](../syllabi/deep.md#practical-work).

Read selectively before and during implementation; discuss hypotheses with your agent, verify one counterexample and explain the evidence yourself. The manual Python capstone and first SAM2 service retain their existing manual rules.

## Videos and course selection

The local chapters teach the whole route offline. For optional Stanford CS231n 2025 viewing, follow lectures 1–6, then 9 on conventional detection, then 7, 8, 10, 12 and 16. Use 13–14 only for sketches of how images are generated. Study depth and disparity locally. Camera pose is optional. Michigan 2019 recordings are alternatives.

- [here](https://www.youtube.com/watch?v=T-smYxIQGDw)

- [DINO](https://www.youtube.com/watch?v=h3ij3F3cPIk)

- [CLIP](https://www.youtube.com/watch?v=T9XSU0pKX2E)

- [Lecture Videos](https://www.youtube.com/playlist?list=PLqYmG7hTraZDNJre23vqCGIVpfZ_K2RZs)

- [Video](https://www.youtube.com/watch?v=XtCNNwDi9xg)

- [Stanford CS231N Deep Learning for Computer Vision | Spring 2025 | Lecture 1: Introduction](https://www.youtube.com/watch?v=2fq9wYslV0A&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=1)

- [Lecture 1: Introduction to Deep Learning for Computer Vision](https://www.youtube.com/watch?v=dJYGatp4SvA&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N | Spring 2025 | Lecture 2: Image Classification with Linear Classifiers](https://www.youtube.com/watch?v=pdqofxJeBN8&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=2)

- [Lecture 2: Image Classification](https://www.youtube.com/watch?v=0nqvO3AM2Vw&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Lecture 3: Linear Classifiers](https://www.youtube.com/watch?v=qcSEP17uKKY&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N | Spring 2025 | Lecture 3: Regularization and Optimization](https://www.youtube.com/watch?v=dyNGd06MWn4&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=3)

- [Lecture 4: Optimization](https://www.youtube.com/watch?v=YnQJTfbwBM8&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N | Spring 2025 | Lecture 4: Neural Networks and Backpropagation](https://www.youtube.com/watch?v=25zD5qJHYsk&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=4)

- [Lecture 5: Neural Networks](https://www.youtube.com/watch?v=g6InpdhUblE&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Lecture 6: Backpropagation](https://www.youtube.com/watch?v=dB-u77Y5a6A&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N | Spring 2025 | Lecture 5: Image Classification with CNNs](https://www.youtube.com/watch?v=f3g1zGdxptI&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=5)

- [Lecture 7: Convolutional Networks](https://www.youtube.com/watch?v=ANyxBVxmdZ0&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r&index=7)

- [Stanford CS231N Deep Learning for Computer Vision | Spring 2025 | Lecture 6: CNN Architectures](https://www.youtube.com/watch?v=aVJy4O5TOk8&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=6)

- [Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift](https://www.youtube.com/watch?v=OioFONrSETc)

- [Lecture 8: CNN Architectures](https://www.youtube.com/watch?v=XaZIlVrIO-Q&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r&index=8)

- [Lecture 10: Training Neural Networks I](https://www.youtube.com/watch?v=lGbQlr1Ts7w&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Lecture 11: Training Neural Networks II](https://www.youtube.com/watch?v=WUazOtlti0g&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r&index=11)

- [Stanford CS231N | Spring 2025 | Lecture 9: Object Detection, Image Segmentation, Visualizing](https://www.youtube.com/watch?v=PTypu6GqEd4&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=9)

- [Lecture 15: Object Detection](https://www.youtube.com/watch?v=TB-fdISzpHQ&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Lecture 16: Detection and Segmentation](https://www.youtube.com/watch?v=9AyMR4IhSWQ&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Lecture 14: Visualizing and Understanding](https://www.youtube.com/watch?v=G1hGwHVykDU&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N | Spring 2025 | Lecture 7: Recurrent Neural Networks](https://www.youtube.com/watch?v=kG2lAPBF7zA&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=7)

- [Stanford CS231N | Spring 2025 | Lecture 8: Attention and Transformers](https://www.youtube.com/watch?v=RQowiOF_FvQ&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=8)

- [ViT](https://www.youtube.com/watch?v=TrdevFK_am4)

- [DETR](https://www.youtube.com/watch?v=T35ba_VXkMY)

- [Stanford CS231N Deep Learning for Computer Vision | Spring 2025 | Lecture 10: Video Understanding](https://www.youtube.com/watch?v=wElqklprhPE&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=10)

- [Lecture 18: Videos](https://www.youtube.com/watch?v=A9D6NXBJdwU&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N | Spring 2025 | Lecture 12: Self-Supervised Learning](https://www.youtube.com/watch?v=4howBU7THbM&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=13)

- [Stanford CS231N Deep Learning for Computer Vision | Spring 2025 | Lecture 13: Generative Models 1](https://www.youtube.com/watch?v=zbHXQRUNlH0&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=13)

- [Lecture 19: Generative Models I](https://www.youtube.com/watch?v=Q3HU2vEhD5Y&list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)

- [Stanford CS231N Deep Learning for Computer Vision| Spring 2025 | Lecture 14: Generative Models 2](https://www.youtube.com/watch?v=Edr4uZFh4EE&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=14)

- [Stanford CS231N Deep Learning for Computer Vision | Spring 2025 | Lecture 16: Vision and Language](https://www.youtube.com/watch?v=mQOK0Mfyrkk&list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16&index=16)

- [But what is a neural network? (Ch. 1)](https://www.youtube.com/watch?v=aircAruvnKk)

- [Gradient Descent, Step-by-Step](https://www.youtube.com/watch?v=sDv4f4s2SB8)

- [Regularization Part 1: Ridge (L2) Regression](https://www.youtube.com/watch?v=Q81RR3yKn30)

- [But what is a convolution? (CNN chapter)](https://www.youtube.com/watch?v=KuXjwB4LzSA)

- [Machine Learning Fundamentals: Sensitivity and Specificity](https://www.youtube.com/watch?v=vP06aMoz4v8)

- [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE)

- [Attention in transformers, visually explained (Ch. 6)](https://www.youtube.com/watch?v=eMlx5fFNoYc)

- [But what is a GPT? Visual intro to Transformers (Ch. 5)](https://www.youtube.com/watch?v=wjZofJX0v4M)

- [https://www.youtube.com/watch?v=OioFONrSETc&ab_channel=YannicKilcher](https://www.youtube.com/watch?v=OioFONrSETc&ab_channel=YannicKilcher)

- [https://www.youtube.com/watch?v=aircAruvnKk&list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&ab_channel=3Blue1Brown](https://www.youtube.com/watch?v=aircAruvnKk&list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&ab_channel=3Blue1Brown)

## Mentor conversations

Session 1: tensors, gradients, CNNs, attention and a checkpoint-to-consumer trace. Session 2: representations, detection/video, open-model failures and project choices. Ask for a simple sketch of each generative model. The final handover has its own verified demonstration.

The mentor keeps the existing theory questions and probes your reasoning with a new example. Reading-page completion is not assessed. If you can answer and explain the assigned concepts yourself, your learning route is sufficient. Gaps lead to targeted study and another discussion, not an obligation to reread every source.

## Original learner material

Historical handouts are available locally. Their reading links point to the current chapters. Historical project requirements are not added to the current workload.

- [Original DL training handout](legacy-dl.md)

- [Original developer reading guide](legacy-developer-reading.md)

## Source limitations

The archive names internal items YOSO, pSp, FUN, Bukch/Bukchin, Penta-AI, Clipster and the internal Ron Korin book without sufficient identifiers or supplied contents. Their identities/full text cannot be verified from those names alone. They remain recorded in [source coverage](sources.md#unresolved-internal-material); no substitute paper or internal walkthrough has been invented. General theory around them is available above.

<!-- trainee-navigation -->
[← Previous — Deep Learning syllabus](../syllabi/deep.md) · [Next → — Neural networks, backpropagation, optimization and reliable training](dl-training.md)
<!-- /trainee-navigation -->
