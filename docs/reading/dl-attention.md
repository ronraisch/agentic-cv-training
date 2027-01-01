# The Transformer: from translation to self-attention

<!-- trainee-navigation -->
[← Previous — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) · [Next → — Vision Transformers: from image patches to features](dl-vit.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Translate “The river bank flooded.” Now translate “The central bank intervened.” French gives us *rive* in the first case and *banque* in the second. If the lookup table gives *bank* exactly the same vector both times, where does the distinction enter?

![river / bank / flooded · ↓  Encoder mixes the source in both directions  ↓ · memory for river / memory for bank / memory for flooded · ↓  Decoder reads memory and its French prefix  ↓ · prefix   La / next word   rive](assets/bank-translation.svg)

The decoder can consult river while choosing rive. The source stays available for every subsequent word.

Let’s follow the three source words *river bank flooded* through one attention head. We’ll invent tiny weights so you can check every multiplication. The translation illustrates the task. These weights have never been trained to translate.

<details>
<summary>Jump to a concept</summary>

- [Why translation led to the Transformer](#why-transformers)

- [Tokens and embeddings](#tokens-and-embeddings)

- [Attention from shapes](#attention-from-shapes)

- [Stack the three queries to recover the matrix equation](#worked-dl-attention)

- [Position distinguishes word order and heads mix different evidence](#order-heads-and-architecture)

- [From three source vectors to the next French word](#original-transformer)

- [The attention mask determines who can read which tokens](#transformer-families)

- [Vision Transformers](#vision-transformers)

- [What attention does not prove](#what-attention-does-not-prove)

- [Test for leakage by changing a future word](#seeing-a-mask-change-the-computation)

</details>

<a name="why-transformers"></a>

## Why translation led to the Transformer

What is a Transformer? It lets tokens exchange information through attention and then updates each token with a small network. A token can represent a word fragment or an image patch. For translation the encoder reads the source. The decoder uses what the encoder learned about that sentence to write the translation.

Translate “The truck that passed the two cars *was* red.” To choose the verb form, a model needs the singular subject *truck*, even though the nearest noun, *cars*, is plural. To place words correctly in the output language, it also needs a way to look back at the source while it is writing the translation.

One early encoder–decoder approach read the source from left to right with a recurrent network and handed the decoder a summary. In an RNN, the state at position 8 depends on the state at position 7, which depends on position 6. Information from the beginning travels through those intermediate updates. An attention-equipped recurrent decoder could already look back at all the encoder states instead of relying on a single summary. The 2017 Transformer took the next step. It used attention to exchange information across positions inside the encoder and decoder too, replacing recurrence in the architecture.

In a self-attention layer the representation for *was* can get a contribution directly from *truck*. A learned comparison decides how much to read from each position. During training the source tokens are known, so the encoder can calculate all those comparisons in parallel within a layer. The trade-off is a matrix with one entry for every query–key pair. Doubling a sequence length quadruples the number of entries in ordinary full self-attention.

## Tokens and embeddings

Before the model can compare positions, it needs a representation for each input unit. A text tokenizer assigns IDs to units that may be subwords or byte-based pieces rather than whole words. A learned embedding table turns those IDs into vectors. This also explains why text length in characters is not the same as sequence length: unusual strings and different languages may produce different token counts. Word2vec provides an earlier example of learning vectors through context prediction or discrimination; its training objective determines which similarities are useful, and its static word vectors do not resolve every context-dependent meaning.

<a name="attention-from-shapes"></a>

## One query from bank scores all three keys

Write each embedding as a row. For this calculation leave out position and bias. Use (1, 0) for river, (0, 1) for bank and (−1, 0) for flooded. We want a destination to select evidence independently of what each source contributes. Give each row three jobs. Its **query** asks what to look for. Its **key** is what other rows compare against. Its **value** is the message they can receive. Learn one matrix for each job and reuse it across all rows.

Our query matrix swaps coordinates, the key matrix copies them and the value matrix doubles the first coordinate. These choices are deliberately simple. A trained network can mix every input coordinate into every output coordinate.

Bank sends the query (1, 0). Its dot product with a key (x, y) is 1 × x + 0 × y. River scores 1. Bank scores 0 even against itself, because the two projections differ. Flooded scores −1. Using those scores directly would let a negative score reverse the sign of a source and the weights would sum to zero. The message itself would be (4, 0).

### Softmax turns three scores into shares of one unit

Divide each score by √2 for the two key coordinates. Exponentiation preserves their order and makes every finite entry positive. Their exponentials sum to 3.521, so river receives 2.028 / 3.521 ≈ 0.576. Multiply each value vector by its share and add coordinate by coordinate.

![river / bank / flooded · x = (1, 0) / x = (0, 1) / x = (−1, 0) · ↓  Swap the two entries of bank to get q = (1, 0) · q · k = 1 / q · k = 0 / q · k = −1 · 1 / √2 = .707 / 0 / √2 = 0 / −1 / √2 = −.707 · exp → 2.028 / exp → 1 / exp → .493 · .576 × (2, 0) / .284 × (0, 1) / .140 × (−2, 0) · (1.152, 0) / (0, .284) / (−.280, 0) · Sum across columns → bank receives (.872, .284)](assets/bank-row.svg)

Each column supplies a key and a value. The last column has a positive weight but subtracts from the first coordinate.

### Why divide by the square root of the key width?

Imagine independent, zero-mean query and key entries with unit variance. Each product has variance one. Adding *d* independent products gives variance *d* and standard deviation √*d*. Dividing by that deviation keeps a wider head from starting with much sharper preferences just because it has more coordinates. Once one weight approaches one, its softmax derivative w(1 − w) approaches zero. Learning to redistribute that weight becomes harder.

<a name="start-with-a-case"></a>

## Mask flooded and river gains weight without changing its key

Keep bank selected. The gain multiplies the scores before softmax. At gain zero, would the message disappear? Try with all words visible, then allow bank to read only itself and earlier words (a causal mask). The translation encoder normally sees the whole source. We’re borrowing its numbers to test a decoder rule.

<details>
<summary>Predict both messages at zero gain</summary>

All visible scores tie. With three words, average (2, 0), (0, 1) and (−2, 0) to get (0, ⅓). With flooded hidden, the first two split the weight evenly and give (1, ½).

</details>

Return to gain one. The table starts with all words visible. Which number changes for river when you hide flooded?

| Key | Scaled score | Weight | Contribution |
| --- | --- | --- | --- |
| river | 0.707 | 0.576 | (1.152, 0) |
| bank | 0 | 0.284 | (0, 0.284) |
| flooded | −0.707 | 0.140 | (−0.280, 0) |

bank · gain ×1 · sum (0.872, 0.284)

With the mask on at gain one the denominator drops to 3.028. River now receives about 0.670. Simply zeroing the last weight after normalization would leave only 0.860 total mass. A causal mask belongs before softmax. A padding mask similarly excludes empty slots. A row with every key masked has no distribution, so handle it explicitly.

![Removing flooded before softmax redistributes its share. Zeroing it afterwards leaves a total of only 0.860.](assets/bank-mask.svg)

The key for river never moved. Removing flooded changes the denominator from about 3.521 to 3.028. Only the mask-first row redistributes the missing share among the visible words.

<a name="worked-dl-attention"></a>

## Stack the three queries to recover the matrix equation

![query ↓    keys → / river / bank / flooded · river / .248 / .503 / .248 · bank / .576 / .284 / .140 · flooded / .401 / .198 / .401 · Multiply each row by the same three value vectors · river → (0, .503) / bank → (.872, .284) / flooded → (0, .198)](assets/bank-matrix.svg)

Read across for one destination. Only the middle row breaks the tie between the first and last keys. Values shown to three decimals.

For N tokens of width D, multiply X by three matrices of shapes D × dₖ, D × dₖ and D × dᵥ. The resulting Q and K have N rows of width dₖ. Transposing K makes its keys columns, so entry (i, j) of QKᵀ compares query i with key j. Add zero for an allowed pair and negative infinity for a forbidden pair in M. Normalize across j.

```math
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V
```

The N × N weights multiply N × dᵥ values to give N × dᵥ messages. The two matrix products take work proportional to N²(dₖ + dᵥ) per head. Storing the full weight grid takes N² entries. Tiled implementations can avoid holding that entire grid at once.

```python
import numpy as np

X = np.array([[1., 0.], [0., 1.], [-1., 0.]])
Q = X @ np.array([[0., 1.], [1., 0.]])
K = X.copy()
V = X @ np.diag([2., 1.])
scores = Q @ K.T / np.sqrt(K.shape[1])
e = np.exp(scores - scores.max(axis=1, keepdims=True))
A = e / e.sum(axis=1, keepdims=True)
Z = A @ V
assert np.allclose(A.sum(axis=1), 1)
assert np.allclose(Z[1], [.872, .284], atol=.001)
print(Z.round(3))
```

Subtracting the largest score divides numerator and denominator by the same factor and prevents overflow. The printed rows match the bottom of the diagram. Try normalizing down columns instead. The result still fits the next layer, but the row-sum check catches the mistake.

### Block river instead of flooded. Does the message change sign?

Bank still asks the same question. Only river sends a positive first coordinate. Predict the sign if bank cannot read it. Use the arrays above and change just one entry. This is a deliberate test of one connection, separate from the causal mask in the slider.

```python
masked = scores.copy()
masked[1, 0] = -np.inf  # bank is row 1, river is column 0
e = np.exp(masked - masked.max(axis=1, keepdims=True))
weights = e / e.sum(axis=1, keepdims=True)
print(weights[1].round(3))
print((weights @ V)[1].round(3))
assert weights[1, 0] == 0
```

<details>
<summary>Why setting a score to zero fails</summary>

Bank’s weights become (0, 0.670, 0.330). Its message becomes (−0.660, 0.670). The exponential of negative infinity is zero. If you put 0 in the score instead, exp(0) = 1, so river still gets a vote. The assertion catches this even though either version sums to one.

</details>

Remove the mask to restore the original attention weights. Keep Q and K fixed and replace river’s value with (0, 0). Bank’s first coordinate becomes −0.280 while its unmasked attention picture stays identical. What if you leave the mask on? The coordinate stays at −0.660 because river’s value already gets zero weight. This is why a bright square alone tells us so little about a prediction.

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

<a name="order-heads-and-architecture"></a>

## Position distinguishes word order and heads mix different evidence

### When moving a token changes the meaning

Read “truck follows car” and “car follows truck.” The tokens are the same, but the two statements reverse the relationship. Plain self-attention with no position information treats a reordering of input tokens as a corresponding reordering of its outputs. For a given query it can compare content, but the calculation has no direct clue which token came first.

Position information can enter through learned position vectors or through the way query and key vectors interact. For image patches, two-dimensional position can tell the model which patches are neighbors. A causal mask has a different job. It prevents a query from reading future positions, which matters when training a model to predict the next token. It changes which entries a row can use before softmax.

A multihead layer learns several sets of query, key and value projections. Each head gets to form its own attention rows, and the results are combined. A head might weigh nearby patches strongly, but its map only shows where its weights went for that input. To see how much a head mattered for a prediction, compare outputs with a controlled intervention and check several examples.

Try the swap in the three-word calculation. Move flooded to the front and river to the end, leaving bank in the middle. Without positions or a mask, bank now assigns weights (.140, .284, .576). The values move with their keys, so bank still receives (.872, .284). Rearranging rows rearranges the corresponding outputs (permutation equivariance). Their mean stays fixed. Absolute positions can tag individual rows. Relative position methods, including rotary schemes, let the comparison depend on the separation between rows.

<a name="original-transformer"></a>

## From three source vectors to the next French word

Think of the encoder as preparing a searchable version of the source. The decoder maintains a representation of the answer so far. It consults the source at each decoder layer and eventually produces a score for every token that could come next.

- **Prepare the input.** Token IDs index a learned embedding table. A vector is added for each position, so two copies of a word can carry different positions. The original paper used sinusoidal position vectors in its reported architecture.

- **Encode the source.** Every encoder layer first runs multi-head self-attention over the source. Source positions can read each other in both directions, with padding excluded. A feed-forward network then transforms each position independently using the same weights at each position.

- **Read the target prefix.** The decoder starts with embeddings of the target tokens available so far. Masked self-attention lets each position read itself and earlier positions. The input is shifted during training so reading its own input position cannot reveal the token it is asked to predict.

- **Look back at the source.** Decoder cross-attention forms its queries from the decoder states. Its keys and values come from the final encoder states. A decoder position preparing a color word can therefore combine evidence from source positions describing the color and the vehicle.

- **Predict the next token.** A linear projection maps each final decoder vector to one raw score (logit) per vocabulary entry. During training, token-level cross-entropy rewards the correct next token. At inference, a decoding rule chooses an output token from the logits, appends it and repeats until the end token or a length limit.

The original base model stacked six encoder layers and six decoder layers. The decoder has three sublayers in each layer: masked self-attention, source cross-attention and a position-wise feed-forward network. Each sublayer in the original used a residual addition followed by layer normalization. The addition gives the incoming representation a direct path, while normalization operates across the features of each token. Many later Transformers move the normalization before the sublayer.

[![Original Transformer with encoder at left and decoder at right; encoder memory feeds decoder cross-attention.](assets/paper-figures/transformer-fig1.webp)](assets/paper-figures/transformer-fig1.webp)

Original figure from [Vaswani et al., Attention Is All You Need (2017), Fig. 1](https://arxiv.org/html/1706.03762#S3.F1). Open the image for full size.

<details>
<summary>Read the figure</summary>

Read from the bottom up. Find the arrow crossing from the encoder to the decoder. In the attention block it enters, where do the queries come from?

<details>
<summary>Show answer</summary>

The decoder states provide the queries. The incoming encoder output provides the keys and values. The masked self-attention block below it reads the target prefix.

</details>

</details>

![one head (.872, .284) / second head (u, v) · ↓ concatenate four entries and project back to two ↓ · bank input + projected message → normalize · ↓ same small network applied separately to each row ↓ · add its input back → normalize → next encoder layer](assets/bank-block.svg)

With two width-two heads, a 4 × 2 output projection makes the residual addition possible. This sketch follows the original post-normalization order.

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

Suppose the target tokens are `camion rouge <end>`. Feed the decoder `<start> camion rouge`. At the first position it predicts `camion`, at the second it predicts `rouge`, and at the third it predicts `<end>`. The causal mask stops the first position from seeing the second input. This use of the true prefix during training is called teacher forcing. At inference the model must use its own earlier choices, so token generation still proceeds step by step even though training can score all target positions together.

With three target positions and five source positions, one decoder self-attention head has a 3 × 3 score matrix and one cross-attention head has a 3 × 5 matrix. The output has three rows in both cases because there are three queries. If you remember only one shape rule, count the queries to know how many output vectors come back.

### Self-check

Why does the training decoder need both shifted inputs and a causal mask?

<details>
<summary>Show answer and explanation</summary>

Shifting makes the current input token the previous output token. The mask prevents a position from looking at later inputs, where the answer it is supposed to predict is already present. Together they let the model train on a whole sequence while respecting the same information boundary as generation.

</details>

<a name="transformer-families"></a>

## The attention mask determines who can read which tokens

| Architecture | At the word bank | What it can produce |
| --- | --- | --- |
| Encoder | Reads river, bank and flooded | A contextual vector for bank |
| Causal decoder | Reads river and bank | Scores for a possible continuation |
| Encoder–decoder | French prefix queries the whole English source | Scores for rive after La |

A decoder-only language model puts the prompt and generated answer in one causally masked sequence. A decoder can also do a different job. In the [DETR detector](dl-detection-head.md#set-detection), several queries inspect the same image and return object predictions in parallel. No previous word is needed.

## Vision Transformers

Now replace the text input with a grid of patches and keep the encoder. Follow the input shapes, position embeddings, class token and transfer recipe in [the Vision Transformer chapter](dl-vit.md).

Primary source: [Vaswani et al., Attention Is All You Need](https://arxiv.org/abs/1706.03762), sections 1–4 and Figure 1.

## What attention does not prove

An attention heatmap is a pattern of aggregation, not an automatic causal explanation or a segmentation mask. Global receptive access does not guarantee a tiny object remains detectable after patchification and preprocessing. Model output can attend to context shortcuts. Evaluate controlled occlusions and example-level behavior if making interpretability claims.

<a name="seeing-a-mask-change-the-computation"></a>

## Test for leakage by changing a future word

Run the decoder twice in evaluation mode. Keep the source and the first two decoder inputs fixed. Change only the third decoder input. The first two output rows should agree within numerical tolerance. If either moves, inspect mask orientation and any step that mixes positions. The same test would be inappropriate for a bidirectional encoder, where the final word is allowed to disambiguate the first.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_8.pdf](https://cs231n.stanford.edu/slides/2025/lecture_8.pdf)

- [https://jalammar.github.io/illustrated-transformer/](https://jalammar.github.io/illustrated-transformer/)

- [https://jalammar.github.io/illustrated-word2vec/](https://jalammar.github.io/illustrated-word2vec/)

- [https://lilianweng.github.io/posts/2018-06-24-attention/](https://lilianweng.github.io/posts/2018-06-24-attention/)

</details>

<!-- trainee-navigation -->
[← Previous — RNNs, LSTMs, temporal models and video understanding](dl-sequences.md) · [Next → — Vision Transformers: from image patches to features](dl-vit.md)
<!-- /trainee-navigation -->
