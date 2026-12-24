# Autoencoders, VAEs, GANs and diffusion

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — Depth maps and optional camera pose](dl-3d.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A classifier can choose a label for an image. A generative model can produce or assign probability to possible observations, sometimes conditioned on an input. Think of an old photograph with a blurry region. There may be several plausible clear images behind the same observed pixels. That ambiguity makes it important to ask what the model learned to produce.

<details>
<summary>Jump to a concept</summary>

- [Learning to model observations](#learning-to-model-observations)

- [Autoencoders](#autoencoders)

- [What is a VAE?](#variational-autoencoders)

- [Generative adversarial networks](#generative-adversarial-networks)

- [Autoregressive and diffusion models](#autoregressive-and-diffusion-models)

- [Where this material fits](#where-this-material-fits)

</details>

## Learning to model observations

A generative model describes or samples an observation distribution. Useful applications include conditional image synthesis, restoration, simulation and representation learning. Realistic images alone do not establish that the model learned the target distribution or preserved an input's identity. A generated detail is a model hypothesis, not a measurement recovered from the sensor.

<a name="start-with-a-case"></a>

## A plausible reconstruction may still invent a letter

A blurred crop might be consistent with either a P or an R. A generative model can produce a crisp version of one letter, but the visual improvement does not establish which letter the sensor originally observed.

![Sharper does not mean truer. Ambiguous input; Possible reconstruction A; Possible reconstruction B](assets/dl-generative-toy.svg)

The output reflects both the input and the model’s learned assumptions about plausible images. That is useful in synthesis and some restoration settings. In OCR, identification or remote-sensing measurement, the distinction between inferred detail and observed evidence may be essential.

Autoencoders, VAEs, GANs and diffusion models make different choices about how to learn and use such image distributions.

## Autoencoders

What is an autoencoder? An encoder compresses an image into a code and a decoder tries to reconstruct it. An ordinary autoencoder may reconstruct familiar codes well and still produce nonsense from random codes.

<a name="variational-autoencoders"></a>

## What is a VAE?

A variational autoencoder describes a range of plausible codes for an input. It samples one and decodes it. Training encourages those codes to follow a shared distribution, so we can also sample new codes to generate images.

<a name="generative-adversarial-networks"></a>

## How does a GAN learn?

A generator makes images. A discriminator sees both real training images and generated images and tries to tell them apart. Its feedback helps the generator improve. Training can stall if the discriminator wins too easily, or the generator may learn to produce only a few convincing examples.

<a name="autoregressive-and-diffusion-models"></a>

## How do other models generate images?

An autoregressive model predicts one piece at a time using the pieces it already produced. A diffusion model starts with noise and removes it in stages. Both can invent plausible details. If a blurred plate becomes readable, check it against independent evidence before trusting a character.

<a name="where-this-material-fits"></a>

## Check your understanding

Which model trains a real-versus-generated classifier? The GAN. Which learns a distribution of codes for each input? The VAE. A sketch and a plain-language explanation are enough.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_13.pdf](https://cs231n.stanford.edu/slides/2025/lecture_13.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_14.pdf](https://cs231n.stanford.edu/slides/2025/lecture_14.pdf)

</details>

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — Depth maps and optional camera pose](dl-3d.md)
<!-- /trainee-navigation -->
