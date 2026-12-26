# Autoencoders, VAEs, GANs and diffusion

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — Depth maps and optional camera pose](dl-3d.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**If a blurred character could be either of two letters, what should a reconstruction show?** Suppose one tiny stroke is equally likely to be dark or bright. A model that always paints it gray can have smaller average squared error than one that picks a plausible letter.

A classifier can choose a label for an image. A generative model can produce or assign probability to possible observations, sometimes conditioned on an input. Think of an old photograph with a blurry region. There may be several plausible clear images behind the same observed pixels. That ambiguity makes it important to ask what the model learned to produce.

<details>
<summary>Jump to a concept</summary>

- [Learning to model observations](#learning-to-model-observations)

- [The average of two valid strokes can be an invalid stroke](#worked-dl-generative)

- [An autoencoder compresses the input and learns to reconstruct it](#autoencoders)

- [A variational autoencoder learns a distribution of codes](#variational-autoencoders)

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

<a name="worked-dl-generative"></a>

## The average of two valid strokes can be an invalid stroke

Use 0 for black and 1 for white. Predict intensity t. Averaging the two squared errors gives (t² + (1 − t)²)/2. Completing the square leaves (t − 0.5)² + 0.25. The best single prediction is halfway between the possible observations.

![Expected squared error — black → 0.5 / 0.25 → 0.3125 / gray → 0.25 / 0.75 → 0.3125 / white → 0.5](assets/probe-generative.svg)

At gray the expected loss is 0.25. At either real intensity it is 0.5. Sampling can recover realistic alternatives while leaving the hidden original uncertain.

```python
rows = []
for t in (0, .25, .5, .75, 1):
    loss = (t*t + (1-t)**2)/2
    assert loss == (t-.5)**2 + .25
    rows.append((loss,))
print(rows)
```

Now let white occur nine times in ten. The loss becomes 0.1t² + 0.9(1 − t)² = (t − 0.9)² + 0.09. The minimum moves to 0.9, even though no original stroke has that intensity. Ask for the original observation or another frame before trusting a restored identifier. A sharp reconstruction can reflect a learned prior.

<a name="autoencoders"></a>

## An autoencoder compresses the input and learns to reconstruct it

![Autoencoder · copy a visible stroke — pixels → compact code → reconstructed pixels · VAE · sample a plausible code — pixels → mean and spread → sample → pixels · GAN · train with a two-way decision — noise → generator → fake image · Discriminator · compare both sources — real or generated image → score → feedback · Diffusion · practice reversing corruption — noisy stroke + noise level → estimated noise](assets/stroke-paths.svg)

Trace where the training signal comes from. Only the GAN here trains a separate real-versus-generated classifier.

What is an autoencoder? An encoder compresses an image into a code and a decoder tries to reconstruct it. An ordinary autoencoder may reconstruct familiar codes well and still produce nonsense from random codes.

<a name="variational-autoencoders"></a>

## A variational autoencoder learns a distribution of codes

Imagine decoding a code halfway between those for P and R. A plain autoencoder may never have seen anything in that gap. A variational autoencoder describes a range of plausible codes for an input. It samples one and decodes it. Training encourages those codes to follow a shared distribution, so we can also sample new codes to generate images.

For example, let one code coordinate have mean 2 and standard deviation 0.5. A standard normal draw of −1 gives 2 + 0.5 × (−1) = 1.5. A different draw can change the reconstruction even for the same input.

### Can a VAE generate a new image with the encoder unplugged?

For fresh generation we bypass the encoder and draw from the shared prior, often a standard normal with mean zero and standard deviation one. Using 2 and 0.5 again would still tie us to the original crop.

<a name="generative-adversarial-networks"></a>

## A GAN trains a generator against a discriminator

A generative adversarial network (GAN) plays two roles in turn. A generator makes images. A discriminator sees both real training images and generated images and tries to tell them apart. Its feedback helps the generator improve. Training can stall if the discriminator wins too easily, or the generator may learn to produce only a few convincing examples.

### The judge learns to spot the fake. The generator changes its next image to fool the judge

On the first turn keep the generator fixed. Train the discriminator to score a real image higher and the fake lower. On the next turn freeze the discriminator’s weights. Its gradient still tells the generator how to change its output. Repeat with new samples.

![The discriminator learns to lower its score for the fake. With that judge frozen, the generator learns to raise the score of its next attempt.](assets/gan-turns.svg)

The numbers illustrate the opposing goals. The judge can improve on an unchanged image. The generator has to change what it draws to earn a higher score from the same judge.

<a name="autoregressive-and-diffusion-models"></a>

## Diffusion removes noise in steps while autoregression extends a prefix

An autoregressive model predicts one piece at a time using the pieces it already produced. If the first token sampled is P, the next prediction takes that P as part of its input. A diffusion model instead revisits the whole image repeatedly.

During training, one common diffusion recipe adds a known amount of random noise to a clean image and asks the network to predict the sampled noise given the corrupted image and time step.

Try one pixel. Mix 0.8 times a clean intensity of 1 with 0.6 times a noise draw of −0.5. The network sees 0.5 and the noise level. Its training target is −0.5. If it predicts −0.3, the implied clean estimate is (0.5 + 0.18)/0.8 = 0.85.

At generation time the process starts with noise. The sampler uses each prediction to take a small step toward a cleaner sample, then asks again at a lower noise level. Both autoregressive and diffusion models can invent plausible details. If a blurred plate becomes readable, check it against independent evidence before trusting a character.

<a name="where-this-material-fits"></a>

## Check your understanding

Two teams train on plates. One saves a generator but deletes the real-versus-generated classifier. The other saves a decoder but deletes the network that produced a distribution of codes for each crop. Can either team still generate an image?

<details>
<summary>Decide what each team lost</summary>

Both can sample. The GAN generator takes noise without needing the discriminator at inference. The VAE decoder can take a code sampled from its prior. Its team has lost the usual way to encode a particular input. Neither team can claim that a generated plate proves which car passed the camera.

</details>

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_13.pdf](https://cs231n.stanford.edu/slides/2025/lecture_13.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_14.pdf](https://cs231n.stanford.edu/slides/2025/lecture_14.pdf)

</details>

<!-- trainee-navigation -->
[← Previous — Self-supervision, contrastive learning, DINO and transferable embeddings](dl-self-supervision.md) · [Next → — Depth maps and optional camera pose](dl-3d.md)
<!-- /trainee-navigation -->
