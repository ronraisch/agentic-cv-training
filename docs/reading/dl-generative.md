# Autoencoders, VAEs, ELBO, GANs and diffusion

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — 3D vision, depth, reconstruction and learned scene representations](dl-3d.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Can you trust the letter that came back?

A blurred sign looks like either B or 8. A restoration model produces a beautifully sharp B. What evidence would let you say that the camera recorded a B?

<details>
<summary>Jump to a concept</summary>

- [Learning to model observations](#learning-to-model-observations)

- [Autoencoders](#autoencoders)

- [Variational autoencoders and ELBO](#variational-autoencoders-and-elbo)

- [Generative adversarial networks](#generative-adversarial-networks)

- [Autoregressive and diffusion models](#autoregressive-and-diffusion-models)

- [Where this material fits](#where-this-material-fits)

</details>

## Learning to model observations

A generative model learns which observations are probable, sometimes conditioned on a damaged input. Multiple sharp images can produce the same blurred measurement. A learned preference can choose among them even when the sensor cannot.

In a classifier you often want P(label given image). A generator may instead model P(image), or P(sharp image given blurred image). The second conditional distribution can have several plausible peaks. A point estimate hides that ambiguity. Draw several candidates, apply the known degradation to each and ask which differences remain observable after the sensor has acted.

<a name="start-with-a-case"></a>

## A plausible reconstruction may still invent a letter

Blur both candidate characters with the same imaging model. If their results are indistinguishable at the observed noise level, a clean reconstruction alone cannot establish which character was there.

Assume two equally likely one-pixel originals, 0 and 100, produce the same damaged observation. Under squared error the best single prediction is 50. Its expected squared error is 2,500 compared with 5,000 for always predicting zero. Yet neither original ever contained 50. This explains why a low reconstruction error and a realistic-looking image reward different behaviour. For recognition, compare predictions against the original labels and mark restored pixels as inferred.

For an OCR system, report how often restoration changes a correct character into an incorrect one as well as how often it rescues a miss. Both outcomes can occur on examples with equally low reconstruction error.

![Sharper does not mean truer. Ambiguous input; Possible reconstruction A; Possible reconstruction B](assets/dl-generative-toy.svg)

## Autoencoders

An autoencoder compresses an input into a latent vector and decodes it. Minimizing squared reconstruction error favours an average when several answers are possible. Averaging a B and an 8 can look blurry.

An encoder maps x to z and a decoder maps z back to an estimate of x. A narrow bottleneck limits the information that can pass. A denoising autoencoder instead receives a corrupted input and learns to reconstruct the clean version. If the model can copy everything, reconstruction success says little about what the code means. Evaluate a downstream classifier and inspect what changes when a latent coordinate moves.

### Self-check

An ordinary autoencoder reconstructs training images from their latent vectors. What does that alone establish about decoding a random latent vector?

- A. It must reproduce the closest training image

- B. There is no guarantee it lies in a region the decoder learned to use

- C. It must produce a blank image

- D. It must produce a realistic image

<details>
<summary>Show answer and explanation</summary>

**B. There is no guarantee it lies in a region the decoder learned to use**

Reconstruction checks codes produced by the encoder. Random sampling may land in regions that training did not constrain.

</details>

## Variational autoencoders and ELBO

A variational autoencoder predicts a distribution over latent vectors. Sample z = μ + σε with standard normal noise ε. The evidence lower bound rewards expected log likelihood of the input and subtracts a KL divergence that keeps the encoder distribution close to the prior.

An ordinary autoencoder can assign two training images distant codes and leave the region between them unexplored. A variational autoencoder defines a prior p(z), a decoder p(x given z) and an encoder q(z given x) approximating the posterior. For a Gaussian encoder use $z=\mu+\sigma\varepsilon$ with standard normal noise ε. The random draw is now independent of the encoder parameters, so gradients can pass through the mean and scale.

### Where the lower bound comes from

Write log p(x) as the expected log likelihood under q minus KL(q(z given x) ‖ p(z)), plus KL(q(z given x) ‖ p(z given x)). The last divergence is nonnegative. Dropping it gives the evidence lower bound, or ELBO. The gap closes when the approximate posterior equals the true posterior.

For one Gaussian coordinate against a standard normal prior, the penalty is (μ² + σ² − 1 − log σ²)/2. At μ = 0 and σ = 1 it vanishes. If every input gets that distribution, z carries no information about the input. Check whether changing z changes the reconstruction.

## Generative adversarial networks

A generative adversarial network trains a discriminator to distinguish real from generated examples and a generator to fool it. Sharp samples can coexist with mode collapse, where the generator covers only a few kinds of examples.

The discriminator receives real examples and generated samples G(z). In the original minimax objective it rewards high log D(x) on real data and high log(1 − D(G(z))) on generated data. The generator tries to make its samples look real. A common alternative gives the generator the loss −log D(G(z)) so it receives a stronger learning signal early on.

Both players change during training. A lower generator loss can result from a weaker discriminator. Save outputs at fixed noise values to follow development, then sample fresh noise to inspect diversity. Repeated convincing versions of one object can signal mode collapse.

## Autoregressive and diffusion models

Autoregressive models generate one element conditioned on earlier elements. Diffusion models learn to reverse a gradual noising process. Repeating a conditional generation with different noise can expose several plausible readings of the same sign.

An autoregressive model factors a sequence probability into a product of next-element probabilities conditioned on earlier elements. During training you can supply the true prefix. During sampling you must use generated prefixes. A different ordering of image tokens changes which context is available at each step.

Diffusion training chooses a noise level and mixes a clean sample with Gaussian noise. Given the noisy sample and time index, a network may predict the added noise. A sampler uses those estimates to move from noise toward data over several steps. Text or a mask can condition each prediction. Compare several seeds and sampling budgets with the same condition.

Image translation can use different supervision. Pix2pix trains with paired inputs and targets, combining a reconstruction loss with a discriminator that judges the pair. CycleGAN can use unpaired collections. It learns mappings in both directions and penalizes a round trip that fails to reconstruct the starting image. A reversible colour swap could pass that test while giving every vehicle the wrong colour. Check physical attributes independently.

### Self-check

Two plausible restorations of the same blurred crop disagree about a letter. What does a sharp output establish by itself?

- A. The recognizer will improve on every crop

- B. The ambiguity in the original input disappeared

- C. The true letter was measured again

- D. The model generated a plausible candidate under its assumptions

<details>
<summary>Show answer and explanation</summary>

**D. The model generated a plausible candidate under its assumptions**

The model can infer details compatible with the input. Sharpness alone gives no observation of which underlying letter was present.

</details>

## Where this material fits

Evaluate on pairs with known originals. Report character errors and show cases where visual quality improved but accuracy fell. Keep the observed crop available beside every generated version.

Choose the evaluation from the intended use. For compression, compare reconstruction quality at a fixed bit rate. For synthetic training data, measure the downstream gain on untouched real scenes and check for memorized examples. For restoration, show incorrect but convincing outputs and preserve the original observation. A visually striking sample settles none of these questions by itself.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_13.pdf](https://cs231n.stanford.edu/slides/2025/lecture_13.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_14.pdf](https://cs231n.stanford.edu/slides/2025/lecture_14.pdf)

- [https://yunfanj.com/blog/2021/01/11/ELBO.html](https://yunfanj.com/blog/2021/01/11/ELBO.html)

</details>

**Try it yourself**

Ten samples all show B. Is that equivalent to ten independent camera observations?

<details>
<summary>Check my reasoning</summary>

No. They share one measurement and the same learned preferences. Agreement tells you about the generator under those conditions.

</details>

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — 3D vision, depth, reconstruction and learned scene representations](dl-3d.md)
<!-- /trainee-navigation -->
