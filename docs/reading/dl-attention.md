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

- [Separating where attention looks from what it reads](#start-with-a-case)

- [Order, heads and architecture](#order-heads-and-architecture)

- [Walk through the original encoder and decoder](#original-transformer)

- [Which part would you use?](#transformer-families)

- [Vision Transformers](#vision-transformers)

- [What attention does not prove](#what-attention-does-not-prove)

- [Seeing a mask change the computation](#seeing-a-mask-change-the-computation)

</details>

<a name="why-transformers"></a>

## Why translation led to the Transformer

Change one phrase in the opening sentence. “The keys to the cabinet are missing.” Now the cabinet is singular and the keys are plural. The nearest noun is wrong again.

Imagine translating with a strip of paper covering the source sentence. You’re allowed to lift it over one word at a time. At the moment you need to write est or sont, which word do you uncover? At the moment you need to translate cabinet, would you look in the same place?

![Switch key to keys and cabinets to cabinet. The verb follows the subject across the intervening noun in both translations.](assets/worked/dl-attention-0.svg)

Switch key to keys and cabinets to cabinet. The verb follows the subject across the intervening noun in both translations.

A Transformer is a network that updates a collection of vectors by letting each one read from the others. Attention decides how strongly to weigh each source for the current question. The source can be words in a sentence or, later, patches of an image.

That change of focus is the idea to hold on to. An early recurrent translator could compress a sentence into one final state, like passing the translator a single note. Encoder–decoder attention let the translator consult different source states at different steps. The Transformer went further. Even while reading the source, each position can gather information from other positions.

One Transformer layer first lets positions exchange information, then applies a small network at each position to work on what arrived. We’re going to follow one exchange all the way from a word to a number. The diagram shows a grammatical dependency we’d like a translator to use. We haven’t measured a trained model.

## Tokens and embeddings

The model doesn’t receive the printed word “keys.” A tokenizer divides the sentence into units, sometimes smaller than a word. It gives each unit an integer ID. That ID is an address in a table. Lookup returns a learned vector, called an embedding.

If two IDs differ by one, their rows happen to be neighbours in memory. Their meanings could be oceans apart. A vocabulary of 30,000 entries at width 512 needs 15,360,000 values. A ten-token sentence selects just ten rows for this example.

Stack those ten vectors into a matrix. Rows answer “which position?” Columns answer “which feature?” Two occurrences of the same word can start from the same lookup. Once they exchange information with different neighbours, their rows can tell different stories.

## Attention from shapes

Focus on a single reader. Suppose it can choose among three source positions. Each position offers a key for matching and a value to pass on. The reader supplies a query. These are learned projections, so a position can be easy to find and still have very little to say.

### One query, three comparisons

For arithmetic small enough to do in your head, take a query [1, 0]. Give the keys the rows [0, 2], [1, 0] and [2, −1]. The query picks out their first coordinates. Our raw scores are 0, 1 and 2.

![Multiply each key by the same query. Its zero second coordinate erases the entire second column from this comparison.](assets/worked/dl-attention-1.svg)

Multiply each key by the same query. Its zero second coordinate erases the entire second column from this comparison.

Divide by $\sqrt{d_k}$, where dₖ is the number of coordinates in a key, here two. Exponentiate each scaled score and divide by the sum. That last operation is softmax. We now have nonnegative weights adding to one, roughly 0.14, 0.28 and 0.58.

What should travel back to the reader? Give the positions scalar values 10, 0 and 2. Weight each value by its share. Work out which term contributes most before you run the code.

```python
from math import exp, sqrt
q = [1, 0]
keys = [[0, 2], [1, 0], [2, -1]]
values = [10, 0, 2]
scores = [sum(a*b for a,b in zip(q,k))/sqrt(len(q)) for k in keys]
raw = [exp(s-max(scores)) for s in scores]
weights = [a/sum(raw) for a in raw]
print([round(w, 3) for w in weights])
print(round(sum(w*v for w,v in zip(weights, values)), 3))
```

```text
[0.14, 0.284, 0.576]
2.552
```

The last position earns the largest weight. The first contributes more to the answer because it sends a much larger value. The result is about 2.56. Replace each scalar with a vector and repeat that same weighted sum independently for every output coordinate.

### Why divide before softmax?

If query and key entries are independent, centred and have variance one, each product has variance one. Add dₖ of them and the variance grows to dₖ. Dividing by its square root restores a more manageable scale. Otherwise large widths can push softmax toward a near winner-take-all choice early in training.

### Give every position a turn

Put m queries in Q and n keys in K. Transpose K so every row of Q meets every key. QKᵀ has m rows and n columns. Each row is the little calculation we just did. Add a mask M to exclude forbidden positions and normalize across each row. Multiply by V, whose n rows are the values in key order.

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V
$$

If each value has width dᵥ, the result is m × dᵥ. Count the queries to know how many answers come back. In self-attention all three projections start from the same sequence. In cross-attention the queries come from the reader and the keys and values come from a separate memory.

| Change one part | What can change in the result |
| --- | --- |
| Change a key while keeping the query fixed | That position's score and the distribution across positions |
| Change a value while keeping scores and masks fixed | The content of the sum, with the same weights |
| Mask a position | Which positions contribute and how the remaining weights are normalized |

<a name="start-with-a-case"></a>

## Separating where attention looks from what it reads

Freeze the three weights at 0.1, 0.7 and 0.2. Start with values 1, 5 and 0. The middle position alone contributes 3.5. Now make its value two. How much does the answer fall?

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

The drop is 0.7 × (5 − 2) = 2.1. The attention heatmap would be identical in both runs. A real edit to a token could change its key too. Here we held that part fixed on purpose. In the playground, reverse the experiment. Leave the values alone and move a key.

![Change a value. Keep the attention. Key/value A: 0.1; Key/value B: 0.7; Key/value C: 0.2](assets/dl-attention-toy.svg)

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

[Attention map playground](../playgrounds/attention-map.html)

## Order, heads and architecture

Try “truck follows car” and “car follows truck.” With no position information or order-dependent mask, exchanging two rows also exchanges their queries, keys and values. Scores reorder along both axes. Each answer follows its original token. If you now average the rows, the two sentences become indistinguishable.

Position information gives the model evidence about order. The original Transformer added sinusoidal position vectors. Other architectures incorporate relative positions. In either case, inspect what the model actually receives before asking it which car was first.

One head makes one set of weighted mixtures. A second head learns a different set of projections. It might find something else useful in the sentence. Concatenate the returned vectors and project them back to the model width. We don’t get to assign one head the permanent job of French grammar.

A residual path adds a route for the incoming vector to survive each transformation. Layer normalization regulates the scale of its features. The feed-forward network works on each row separately, usually widening it temporarily. Attention moves evidence between positions. The feed-forward network computes with the evidence at one position.

<a name="original-transformer"></a>

## Walk through the original encoder and decoder

Return to the keys. The encoder can read the whole English sentence. The decoder has the French prefix it has already written. It asks the encoder for information before predicting the next word. Find the connection crossing from left to right in the original figure.

The base model repeats six encoder and six decoder layers. Eight heads of width 64 together return width 512. The feed-forward network expands to 2,048 before projecting back. The numbers are a useful shape check, not requirements for every Transformer.

### Can the decoder peek at tomorrow’s word?

For the tiny target “camion rouge”, put a start token before camion and an end token after rouge. The decoder inputs are [start, camion, rouge]. The targets one step ahead are [camion, rouge, end]. At position two we want the answer rouge. It is right there in input position three.

![To predict rouge, the second row can read start and camion. Its own answer sits behind the mask in the third column.](assets/worked/dl-attention-2.svg)

To predict rouge, the second row can read start and camion. Its own answer sits behind the mask in the third column.

During training we supply the correct prefix, called teacher forcing. Shifting the target is necessary, but without the triangular mask the decoder could copy the next input. In cross-attention it may read all five source words. Three decoder queries produce three outputs in both cases. During generation there is no correct prefix waiting for us. One wrong choice can change every later prediction.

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

| Piece | What it changes | What to track |
| --- | --- | --- |
| Position encoding | Gives the model information about order | Token positions, or relative positions in some variants |
| Attention | Moves information between token positions | Which sequence supplies queries, keys and values |
| Multiple heads | Learns several projections and weighted combinations in parallel | Concatenate the head outputs and project back to the model width |
| Feed-forward network | Mixes features nonlinearly within each token | Usually widens the vector internally and projects it back |
| Residual path and LayerNorm | Preserve an additive path and regulate feature scales | Which representation reaches the next layer |
| Output projection | Turns features into task scores | Vocabulary logits for translation, class logits or other outputs for downstream tasks |

### Self-check

Why does the training decoder need both shifted inputs and a causal mask?

<details>
<summary>Show answer and explanation</summary>

Shifting makes the current input token the previous output token. The mask prevents a position from looking at later inputs, where the answer it is supposed to predict is already present. Together they let the model train on a whole sequence while respecting the same information boundary as generation.

</details>

<a name="transformer-families"></a>

## Which part would you use?

Choose a design by asking who is allowed to see what. For a label on a complete document, an encoder can read both sides of every word. For a model continuing a prompt, a causal decoder can use its prefix. For translation, an encoder–decoder can reuse a fixed source memory while writing a target of a different length.

A detector gives an unexpected answer to the same question. A DETR decoder with 100 queries and 400 image locations makes 100 × 400 comparisons per head. It returns 100 vectors. The image supplies evidence. The number of queries limits how many candidates the model can report.

## Vision Transformers

Replace a row looked up from a vocabulary with a row calculated from a square of pixels. The rest of the matrix calculation still works. A patch containing a van can now gather information from a patch containing the road. To draw the result, retain the original two-dimensional patch order and remove any extra summary tokens. The next chapter follows one such patch.

[the Vision Transformer chapter](dl-vit.md) · [Vaswani et al., Attention Is All You Need](https://arxiv.org/abs/1706.03762)

## What attention does not prove

Suppose a head puts most of its weight on cabinets. Has the model chosen the wrong verb? Recall the example where a small weight multiplied a large value. Other heads, earlier layers and the residual path can also affect the result. A heatmap shows where this particular mixture drew its values. To test a claim about grammar, change the subject, keep the distracting noun fixed and compare the two verb scores. Then swap just the distractor.

## Seeing a mask change the computation

Give three positions equal scores and values 2, 4 and 12. With all positions visible the output is six. Hide the third before normalization and the first two get half each. The answer becomes three. Zero the third contribution after softmax without renormalizing and you get two. That last result tells you exactly where to look for a masking bug.

If all keys are forbidden, a row of negative infinities gives ordinary softmax no finite normalizer. Decide how your implementation treats all-padding rows. Test one before batching sentences of widely different lengths.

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
