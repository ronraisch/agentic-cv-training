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

- [A damaged receipt can fit two different originals](#learning-to-model-observations)

- [A plausible reconstruction can invent a letter](#start-with-a-case)

- [An autoencoder squeezes an image into a code and decodes it](#autoencoders)

- [A VAE learns a neighbourhood of possible codes for each input](#variational-autoencoders)

- [A GAN’s generator learns from a discriminator that is learning too](#generative-adversarial-networks)

- [Autoregression adds one piece at a time. Diffusion cleans up noise in stages](#autoregressive-and-diffusion-models)

- [Test whether a generated detail survives a check against the evidence](#where-this-material-fits)

</details>

<a name="learning-to-model-observations"></a>

## A damaged receipt can fit two different originals

Imagine a printer with a broken leftmost column. Send it a B and then an 8. Both receipts come out identical. Your job is to write software that repairs receipts. Which original do you print?

| Original | Lost column | Visible |
| --- | --- | --- |
| B | left | two loops |
| 8 | left | two loops |

A classifier might estimate P(character given receipt). A generative model can learn a distribution over whole images, or over possible originals given the receipt. A shop that prints many more eights than Bs gives the model a useful prior, a preference learned before inspecting this particular scrap of paper.

<a name="start-with-a-case"></a>

## A plausible reconstruction can invent a letter

Run both repairs back through the broken printer. If both agree with every surviving dot, the receipt cannot settle the argument. Even a careful choice of error measure changes the repair.

Suppose a missing pixel was equally likely to have intensity 0 or 100. Guess 0 and half the time you pay a squared error of 10,000. Guess 50 and you always pay 2,500. Which reconstruction looks like a dot of ink?

![Squared error favours the grey midpoint. Neither possible original has that intensity.](assets/worked/dl-generative-0.svg)

Squared error favours the grey midpoint. Neither possible original has that intensity.

```python
for guess in [0, 25, 50, 75, 100]:
    error = sum((guess-x)**2 for x in [0, 100])/2
    print(guess, error)
```

```text
0 5000.0
25 3125.0
50 2500.0
75 3125.0
100 5000.0
```

The average wins on squared error even though the printer never produced grey. For a character reader, count both rescued mistakes and previously correct characters damaged by restoration. Keep the original beside every repair.

![The same damaged character could be a B or an 8. A sharp restoration can still be wrong.](assets/dl-generative-toy.svg)

<a name="autoencoders"></a>

## An autoencoder squeezes an image into a code and decodes it

Fold the receipt into a short list of numbers. An encoder learns that compression. A decoder takes the list, called a latent code, and paints a receipt. Compare the painting with the original to train both halves. That’s an autoencoder.

| Receipt | Pixels | Code |
| --- | --- | --- |
| Input | 1,024 | — |
| Compressed | — | 16 |
| Decoded | 1,024 | — |

A narrow code forces choices. Spending one coordinate on the angle of the paper might save error across thousands of pixels. Saving the tiny stroke that distinguishes two characters may help only six. Check the decoded characters as well as the average pixel loss.

<a name="variational-autoencoders"></a>

## A VAE learns a neighbourhood of possible codes for each input

Try inventing a code halfway between two training receipts. A plain decoder may never have seen anything there. In a variational autoencoder (VAE), the encoder gives each input a distribution, often a centre and a spread for each coordinate. Draw a code from it and ask the decoder to reconstruct the input.

![A sampled code may land near either example. A wider distribution produces more varied codes.](assets/atlas/28-3.svg)

Training balances reconstruction against keeping those distributions close to a common prior, often a standard normal. At generation time we can sample from that prior and decode. Turn the spread up too far and codes for distinct characters may become hard to tell apart.

<a name="generative-adversarial-networks"></a>

## A GAN’s generator learns from a discriminator that is learning too

A generative adversarial network (GAN) trains two opponents. Think of a forger and an inspector. A generator turns random numbers into receipts. A discriminator sees a mixture of genuine and generated receipts and predicts which are real. Train the inspector on the known origins. Then hold the inspector’s weights fixed and use its gradients to teach the generator to fool it.

![Real and generated examples reach one discriminator. Its scores give the generator a training signal.](assets/atlas/28-4.svg)

What happens if the inspector recognizes a fake by the paper texture alone? The forger spends all day learning paper. If the inspector barely learns anything, bad characters pass without useful feedback. Both players keep changing each other’s homework. Compare batches over time for variety as well as sharpness.

A GAN can produce wonderfully crisp receipts. Suppose the forger has perfected one convincing 8 and sends it every time. A gallery of samples exposes that loss of variety far better than a single beautiful example.

<a name="autoregressive-and-diffusion-models"></a>

## Autoregression adds one piece at a time. Diffusion cleans up noise in stages

One artist draws a receipt from left to right, consulting the parts already drawn before choosing the next token. That’s autoregressive generation. An early mistaken stroke becomes part of the evidence for later strokes.

![Autoregression fills a sequence from the left. Diffusion refines all locations through successive noise removal steps.](assets/atlas/28-5.svg)

A diffusion model learns from images corrupted with different amounts of noise. At generation time a sampler starts with noise and repeatedly uses the model’s estimates to move toward a cleaner image. For restoration, the damaged receipt can guide those steps. Reapply the damage to the result as a consistency check.

<a name="where-this-material-fits"></a>

## Test whether a generated detail survives a check against the evidence

Cover the model names above. Which system needs a real-versus-generated judgement? Which produces a distribution of codes for each receipt? Which practises on many noise levels?

| Evidence | Legible digits |
| --- | --- |
| Damaged scan | ?27 |
| Generated | 827 |
| Second scan | B27 |

Those clues identify the GAN, VAE and diffusion model respectively. Now ask the harder question. If every system draws an 8, which new pixel did we measure?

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
