# Autoencoders, VAEs, GANs and diffusion

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — Depth maps and optional camera pose](dl-3d.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The sign says B. Or 8. Who gets to decide?

![A pixelated glyph is missing its left edge. Two clear candidates, B and 8, differ only behind the missing strip.](assets/openings/dl-generative.svg)

The yellow strip is missing data. Cover the first column of each candidate with your finger.

<details>
<summary>Check your prediction</summary>

Both candidates agree with every measured pixel. A restoration model can still prefer one because it saw that character more often. A beautiful reconstruction can tell you what was likely and leave what happened unresolved.

</details>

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

A blurred sign looks like either B or 8. A restoration model produces a beautifully sharp B. What evidence would let you say that the camera recorded a B?

A generative model learns which observations are probable, sometimes conditioned on a damaged input. Multiple sharp images can produce the same blurred measurement. A learned preference can choose among them even when the sensor cannot.

In a classifier you often want P(label given image). A generator may instead model P(image), or P(sharp image given blurred image). The second conditional distribution can have several plausible peaks. A point estimate hides that ambiguity. Draw several candidates, apply the known degradation to each and ask which differences remain observable after the sensor has acted.

<a name="start-with-a-case"></a>

## A plausible reconstruction may still invent a letter

Blur both candidate characters with the same imaging model. If their results are indistinguishable at the observed noise level, a clean reconstruction alone cannot establish which character was there.

Assume two equally likely one-pixel originals, 0 and 100, produce the same damaged observation. Under squared error the best single prediction is 50. Its expected squared error is 2,500 compared with 5,000 for always predicting zero. Yet neither original ever contained 50. This explains why a low reconstruction error and a realistic-looking image reward different behaviour. For recognition, compare predictions against the original labels and mark restored pixels as inferred.

For an OCR system, report how often restoration changes a correct character into an incorrect one as well as how often it rescues a miss. Both outcomes can occur on examples with equally low reconstruction error.

![Sharper does not mean truer. Ambiguous input; Possible reconstruction A; Possible reconstruction B](assets/dl-generative-toy.svg)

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

**Try it yourself**

Ten samples all show B. Is that equivalent to ten independent camera observations?

<details>
<summary>Check my reasoning</summary>

No. They share one measurement and the same learned preferences. Agreement tells you about the generator under those conditions.

</details>

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — Depth maps and optional camera pose](dl-3d.md)
<!-- /trainee-navigation -->
