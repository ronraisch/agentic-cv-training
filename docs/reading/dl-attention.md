# The Transformer: from translation to self-attention

<!-- trainee-navigation -->
[← Previous — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) · [Next → — Vision Transformers: from image patches to features](dl-vit.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Which word gets to choose the verb?

![The key to the cabinets is missing. In French, La clé des armoires needs est or sont. The singular key and plural cabinets both point toward the gap.](assets/openings/dl-attention.svg)

In French, est means “is” and sont means “are”. Pick one. Which English word did you have to look back at?

<details>
<summary>Check your prediction</summary>

La clé is singular, so the translation is « La clé des armoires est introuvable ». The cabinets are closer to the verb, but the key is the subject. The arcs show two clues a reader might consider. They’re not measured attention weights.

</details>

<details>
<summary>Jump to a concept</summary>

- [Why translation led to the Transformer](#why-transformers)

- [Tokens and embeddings](#tokens-and-embeddings)

- [Attention from shapes](#attention-from-shapes)

- [Order, heads and architecture](#order-heads-and-architecture)

- [Walk through the original encoder and decoder](#original-transformer)

- [Which part would you use?](#transformer-families)

- [Vision Transformers](#vision-transformers)

- [What attention does not prove](#what-attention-does-not-prove)

- [Seeing a mask change the computation](#seeing-a-mask-change-the-computation)

</details>

<a name="why-transformers"></a>

## Why translation led to the Transformer

What is a transformer? It repeatedly lets tokens exchange information through attention and then updates each token with a small network. A token can represent a word fragment or an image patch.

Now change “the key to the cabinets” to “the keys to the cabinet”. The nearest noun is singular this time. The verb becomes *sont*. To decide between the two, a translator needs a way to consult a word several positions away.

A translator often needs a word far from the one being translated. A recurrent encoder passes context through intermediate states. The Transformer builds direct weighted combinations of positions, so distant words can interact in one layer.

Translate “The truck that passed the parked cars is red.” A decoder choosing the verb needs information about the singular truck even after several intervening words. Early recurrent encoder–decoders summarized a sentence in a final state. Encoder–decoder attention let each target step retrieve a different mixture of source states. The Transformer extended that idea so source positions could also exchange information directly.

All encoder positions in one layer can be computed in parallel from the previous layer. An autoregressive decoder still needs its last generated token before producing the next one at inference. Parallel training and sequential generation can therefore coexist.

## Tokens and embeddings

A tokenizer cuts the sentence into units, sometimes smaller than words. Each ID selects a learned vector called an embedding. Stack n vectors of width d into an n × d matrix. Position information helps distinguish repeated words.

A vocabulary of 30,000 entries with width 512 requires 15,360,000 embedding values. A token ID is a row address. Two adjacent IDs have no inherent semantic relation. Subword tokenization lets a rare word use several known pieces, lengthening the sequence. Keep the map between pieces and words when inspecting attention. The input embedding for two occurrences may match while their contextual outputs differ.

## Attention from shapes

Project each row into a query, a key and a value. Queries compare with keys. With n queries and n keys of width dₖ, QKᵀ is n × n. Divide by √dₖ to control the scale and apply softmax across each row. Multiply by V to mix the value vectors.

### Calculate a row by hand

Take a query [1, 0] and keys [0, 2], [1, 0] and [2, −1]. Their dot products are 0, 1 and 2. With key width two, divide by $\sqrt{d_k}$. Exponentiate the scaled scores and divide by their sum to obtain roughly [0.14, 0.28, 0.58]. For scalar values [10, 0, 2] the output is about 2.56. The largest weight belongs to the last key, yet the first value contributes more to the sum.

### Why divide before softmax?

Why scale? If the components are independent, centred and unit variance, each product has variance one. Adding dₖ products gives variance dₖ. Scaling returns the variance near one and reduces premature softmax saturation. In the formula below M adds zero at allowed entries and excludes forbidden ones before normalization.

For m queries and n keys the scores have shape m × n. Multiply by n × dᵥ values to get m × dᵥ. Each query receives its own mixture. Keys and values must agree on the number and ordering of memory positions, but their feature widths can differ.

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V
$$

| Change one part | What can change in the result |
| --- | --- |
| Change a key while keeping the query fixed | That position's score and the distribution across positions |
| Change a value while keeping scores and masks fixed | The content of the sum, with the same weights |
| Mask a position | Which positions contribute and how the remaining weights are normalized |

<a name="start-with-a-case"></a>

## Separating where attention looks from what it reads

Give the van weight 0.75 and the gate 0.25. If their values are [4, 0] and [0, 8], the result is [3, 2]. The scores chose how much to read. The values determined what arrived.

Hold weights at [0.1, 0.7, 0.2]. The first weighted sum below is 0.1 × 1 + 0.7 × 5 + 0.2 × 0 = 3.6. Replacing the middle value by 2 subtracts 0.7 × 3 = 2.1. The result becomes 1.5 while the attention map is identical. In a real network changing an input token can affect all three projections. Holding weights fixed isolates the value path.

![Change a value. Keep the attention. Key/value A: 0.1; Key/value B: 0.7; Key/value C: 0.2](assets/dl-attention-toy.svg)

```python
import numpy as np

weights = np.array([0.1, 0.7, 0.2])
values = np.array([1.0, 5.0, 0.0])
print(round(float(weights @ values), 2))
values[1] = 2.0
print(round(float(weights @ values), 2))
```

```text
3.6
1.5
```

### Self-check

Keep Q, K and the mask fixed, and change only V. What can change in that attention operation?

- A. The weighted output, with the same weights

- B. The weights, with the same output guaranteed

- C. The mask only

- D. The QK scores only

<details>
<summary>Show answer and explanation</summary>

**A. The weighted output, with the same weights**

Q, K and the mask determine the weights. V supplies the content of the weighted sum.

</details>

Change a key or a value and compare the attention weights with the weighted output. [Attention map playground](../playgrounds/attention-map.html)

## Order, heads and architecture

Each attention head learns its own projections. Concatenate their outputs and project back to the model width. Residual connections preserve an input path. A feed-forward network transforms each position separately after information has moved between positions.

Without positions or an order-dependent mask, permuting the rows of the input permutes the queries, keys and values together. The score matrix’s rows and columns rearrange consistently and the output rows follow the same permutation. Mean pooling then erases that distinction. Positional encodings break the symmetry by attaching information about where each token occurs.

Each head has separate learned projections. Concatenate the resulting vectors and apply an output projection. A residual connection adds a path around the sublayer. Layer normalization stabilizes feature scale. A position-wise feed-forward network applies the same nonlinear transformation independently to each updated token. Its hidden width can differ from the residual width.

<a name="original-transformer"></a>

## Walk through the original encoder and decoder

The original encoder reads the source sentence in both directions. A decoder position can attend to earlier target tokens and use cross-attention to read the encoded source. A causal mask keeps later target words from revealing the answer during training.

The original base Transformer uses six encoder layers and six decoder layers, a residual width of 512, eight heads and a feed-forward hidden width of 2,048. At 64 dimensions per head, concatenation restores width 512. The encoder combines self-attention and feed-forward sublayers. The decoder inserts cross-attention between causal self-attention and its feed-forward step.

During training the correct target prefix is available. Shift targets by one place and mask later positions so the current prediction never reads its own answer. This is teacher forcing. During generation the decoder consumes its own preceding outputs. A mistake can change every later prefix, even when teacher-forced accuracy is high.

- **Prepare the input.** Token IDs index a learned embedding table. A vector is added for each position, so two copies of a word can carry different positions. The original paper used sinusoidal position vectors in its reported architecture.

- **Encode the source.** Every encoder layer first runs multi-head self-attention over the source. Source positions can read each other in both directions, with padding excluded. A feed-forward network then transforms each position independently using the same weights at each position.

- **Read the target prefix.** The decoder starts with embeddings of the target tokens available so far. Masked self-attention lets each position read itself and earlier positions. The input is shifted during training so reading its own input position cannot reveal the token it is asked to predict.

- **Look back at the source.** Decoder cross-attention forms its queries from the decoder states. Its keys and values come from the final encoder states. A decoder position preparing a color word can therefore combine evidence from source positions describing the color and the vehicle.

- **Predict the next token.** A linear projection maps each final decoder vector to one raw score (logit) per vocabulary entry. During training, token-level cross-entropy rewards the correct next token. At inference, a decoding rule chooses an output token from the logits, appends it and repeats until the end token or a length limit.

[![Original Transformer with encoder at left and decoder at right; encoder memory feeds decoder cross-attention.](assets/paper-figures/transformer-fig1.webp)](assets/paper-figures/transformer-fig1.webp)

Original figure from [Vaswani et al., Attention Is All You Need (2017), Fig. 1](https://arxiv.org/html/1706.03762#S3.F1). Open the image for full size.

**Read the figure**

Trace the line crossing from the encoder into the decoder. Does its length determine the number of output rows?

<details>
<summary>Show answer</summary>

The source sequence supplies one key and one value per source position. Each decoder query gets a separate weighted sum of those values. Five source words and three target positions therefore yield three output rows, each computed from five candidate values.

</details>

### What each piece contributes

| Piece | What it changes | What to track |
| --- | --- | --- |
| Position encoding | Gives the model information about order | Token positions, or relative positions in some variants |
| Attention | Moves information between token positions | Which sequence supplies queries, keys and values |
| Multiple heads | Learns several projections and weighted combinations in parallel | Concatenate the head outputs and project back to the model width |
| Feed-forward network | Mixes features nonlinearly within each token | Usually widens the vector internally and projects it back |
| Residual path and LayerNorm | Preserve an additive path and regulate feature scales | Which representation reaches the next layer |
| Output projection | Turns features into task scores | Vocabulary logits for translation, class logits or other outputs for downstream tasks |

### Why training can predict a whole sentence at once

Try translating into two words. Put `<start> camion rouge` on the input row and `camion rouge <end>` directly underneath. At position two the model must predict `rouge`. That word already appears in the third input slot. Cover the third slot and you can see why shifting the inputs still requires a causal mask.

Draw a square with three rows and three columns for decoder self-attention. Cross out the triangle above the diagonal. Now draw three rows and five columns for a source of length five. Cross-attention can read all five source positions for each target query, apart from any padding.

### Self-check

Why does the training decoder need both shifted inputs and a causal mask?

<details>
<summary>Show answer and explanation</summary>

Shifting makes the current input token the previous output token. The mask prevents a position from looking at later inputs, where the answer it is supposed to predict is already present. Together they let the model train on a whole sequence while respecting the same information boundary as generation.

</details>

<a name="transformer-families"></a>

## Which part would you use?

For a label on a complete sentence, a bidirectional encoder can use all words. For next-token generation, a causal decoder can repeatedly extend a prefix. For translation, an encoder and decoder can work with different sequence lengths.

An encoder-only model can inspect both sides of a masked word or output a label for each input position. A decoder-only model extends a prefix and usually uses causal self-attention throughout. An encoder–decoder model can reuse one encoded source for several generated target tokens. Choose by asking which evidence must be available at each prediction and whether the output length is tied to the input length.

DETR uses the same cross-attention shape rule for a different output. With 100 object queries and 400 image locations, one head builds 100 × 400 scores and returns 100 vectors. The number of image locations controls the evidence each slot can read. The number of queries limits how many slots can report objects.

## Vision Transformers

In an image, replace the text units with patch vectors. A vehicle patch can gather context from a road patch. The attention matrix now indexes image regions, so keep the mapping from token index to patch location.

A text embedding begins with a vocabulary lookup. An image embedding can begin with a linear projection of a flattened patch. After projection both are sequences of vectors, so the same attention calculation works. A patch’s position has two spatial coordinates. When moving between image sizes, check how the model adapts its learned position grid and whether it treats a summary token separately.

[the Vision Transformer chapter](dl-vit.md) · [Vaswani et al., Attention Is All You Need](https://arxiv.org/abs/1706.03762)

## What attention does not prove

A large attention weight can multiply a nearly zero value. Other heads and residual paths also contribute. Change the candidate evidence and measure the final prediction before attributing a decision to one patch.

A heatmap usually shows one query row from one head and one layer. Its entries sum to one even when every available patch is unhelpful. Inspect the values, output projection and residual path as well. To test a hypothesis, change a suspected region and compare the chosen class logit with a control edit of equal size. Repeat on several examples before inferring a pattern.

## Seeing a mask change the computation

Mask a future position by excluding its score before softmax. If two allowed scores are equal they each get half the weight. Zeroing a forbidden weight afterwards without renormalizing would shrink the output.

With three scores all equal, an unrestricted row gives each value weight ⅓. A causal mask at the second position permits only the first two entries. Their weights rise to ½. If every column is masked, ordinary softmax has no finite normalizer. Define how padding-only rows are handled and check that the implementation never lets them contaminate valid outputs.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_8.pdf](https://cs231n.stanford.edu/slides/2025/lecture_8.pdf)

- [https://jalammar.github.io/illustrated-transformer/](https://jalammar.github.io/illustrated-transformer/)

- [https://jalammar.github.io/illustrated-word2vec/](https://jalammar.github.io/illustrated-word2vec/)

- [https://lilianweng.github.io/posts/2018-06-24-attention/](https://lilianweng.github.io/posts/2018-06-24-attention/)

</details>

**Try it yourself**

Three equal scores have values 2, 4 and 12. What does attention return when the last position is masked?

<details>
<summary>Check my reasoning</summary>

The two allowed positions each receive half. The result is 3. With no mask it would be 6.

</details>

<!-- trainee-navigation -->
[← Previous — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) · [Next → — Vision Transformers: from image patches to features](dl-vit.md)
<!-- /trainee-navigation -->
