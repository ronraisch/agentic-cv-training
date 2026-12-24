# Vector search, quantization, RAG and retrieval evaluation

<!-- trainee-navigation -->
[← Previous — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md) · [Next → — Transfer learning, LoRA, quantization, compilation and parallel execution](dl-deployment.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Where did the right image disappear?

You remember a yellow crane beside a warehouse. Search returns ten yellow roofs. Before changing the model, find one known crane in the collection and follow its score through the system.

<details>
<summary>Jump to a concept</summary>

- [Retrieval is a system of interfaces](#retrieval-is-a-system-of-interfaces)

- [Exact and approximate search](#exact-and-approximate-search)

- [Vector quantization](#vector-quantization)

- [RAG](#rag)

- [Ranking metrics and operational checks](#ranking-metrics-and-operational-checks)

- [Learning from feedback](#learning-from-feedback)

- [Locating the source of a retrieval error](#locating-the-source-of-a-retrieval-error)

</details>

## Retrieval is a system of interfaces

The encoder turns each crop into a vector. The index maps vectors back to stable IDs. Metadata filters decide which IDs are eligible. Confirm the crane is indexed and the query and database use compatible preprocessing and versions.

Define one record per searchable unit. A tile vector answers a different question from a vector for an individual proposal. Store source ID, spatial extent, timestamp, encoder revision and preprocessing alongside the vector. Reopen a returned crop by ID and check the coordinates. A ranking can be mathematically correct and still display the wrong region because a row number changed during reindexing.

## Exact and approximate search

Score every eligible vector to obtain an exact baseline. For unit vectors, squared Euclidean distance is 2 − 2 times their dot product. The two rankings agree when higher similarity and lower distance are preferred. An approximate index visits fewer candidates to save time.

For unit vectors u and v, expand ‖u − v‖² into ‖u‖² + ‖v‖² − 2uᵀv. The first two terms sum to two. Without normalization a large vector norm can dominate inner-product ranking. Pick the metric before building the index and use the identical metric for the exact reference.

A graph index such as HNSW navigates neighbour links and explores a candidate set. An inverted-file index groups vectors around coarse centroids and searches selected lists. Increasing the search budget generally improves agreement with exact search while increasing work. Measure both on representative queries.

Suppose exact search returns A, B, C and approximate search returns A, C, D. Index recall at three is ⅔. If B is irrelevant and D is a real truck, task precision may actually rise. Keep separate labels for human relevance and exact-neighbour membership.

<a name="start-with-a-case"></a>

## A correct nearest-neighbour search can return irrelevant images

If exhaustive search also returns roofs, the index may be working perfectly. Inspect the crop and compare the crane with hard negatives. If exact search finds it but approximate search loses it, investigate the search budget.

Apply a date filter before ranking and the nearest eligible item might be rank 101 in the full gallery. Fetching the global top 100 and filtering afterward returns nothing in that case. Compare with exact search restricted to eligible IDs. Then inspect whether the best eligible items match the intended concept. This separates filter placement from search approximation and representation quality.

![Perfect neighbours. Wrong answers. Exact neighbours; Semantic relevance; Different evaluations](assets/dl-retrieval-toy.svg)

### Self-check

Exact top three are A, B, C. Approximate top three are A, B, D. What fraction of the exact neighbours did the index recover?

- A. 1

- B. 2/3

- C. 1/2

- D. 1/3

<details>
<summary>Show answer and explanation</summary>

**B. 2/3**

A and B appear in both lists, so two of the three exact neighbours were recovered.

</details>

## Vector quantization

Quantization stores compact codes instead of full vectors. Product quantization divides a vector into blocks and stores the nearest codeword ID for each block. Small score errors can swap nearly tied candidates. Rerank a shortlist with the original vectors.

A 768-dimensional float32 vector occupies 3,072 bytes. Storing one byte per coordinate reduces that to 768 bytes plus quantization parameters. Product quantization might divide the same vector into 96 blocks of eight coordinates. With 256 codewords per block, each block needs one byte, for a 96-byte code plus shared codebooks.

For each query, tabulate distances from each query block to its codewords. Sum the entries indexed by a stored code to approximate squared distance. Compare rank changes near the cutoff and rerank a larger shortlist with original vectors when the extra storage and latency are justified.

## RAG

Retrieval-augmented generation gives retrieved evidence to a language model. Save the retrieved IDs and the exact context passed to it. A correct crop can vanish during context selection or be misread in the final answer.

A retrieval-augmented answer can fail at ingestion, retrieval, reranking, context assembly or generation. Store the exact evidence passed into the generator. A crop may survive ranking but be dropped when a context budget is exceeded. Give the generator the known correct evidence directly and repeat the question. Then remove it to see whether the answer actually depends on it.

Check whether each claim is supported by a specific returned item. Also include questions with no eligible evidence. A system that always supplies a citation can still attach a true-looking statement to the wrong image.

## Ranking metrics and operational checks

Compare approximate results to exact neighbours for index quality and to human relevance labels for task quality. Record query latency at a high percentile, memory and performance on rare categories.

Measure recall at K for tasks needing several relevant items and reciprocal rank for tasks where one match is enough. Remove the query itself and near duplicates when they would trivialize the test. Record the eligible gallery size, filters, index-build time, memory and median and high-percentile latency. Compare cold and warm queries under the same concurrency.

Compare mean reciprocal rank (MRR) for finding one usable example with normalized discounted cumulative gain (NDCG) for graded matches. If every query has its first relevant item at rank one, MRR is already perfect. NDCG can still reveal that excellent matches appear below weak ones.

### Self-check

Exact search returns crops with the same snowy background but the wrong vehicle type. Which component should you examine first?

- A. The random seed of index construction

- B. The approximate search recall

- C. The embedding and its notion of similarity

- D. The number of threads used for distance calculations

<details>
<summary>Show answer and explanation</summary>

**C. The embedding and its notion of similarity**

Exact search already reproduces the defined distance ordering. The mismatch lies between that ordering and the user's relevance criterion.

</details>

## Learning from feedback

A click is evidence that an item was seen and selected. Top-ranked items get more exposure. Collect explicit judgements on a varied sample before treating unclicked results as negatives.

An accepted item was exposed to the user. An unseen item has no recorded judgement. If you train only on clicks, the existing ranking partly defines your next training set. Log which candidates were shown and their positions. Ask reviewers to judge a sample outside the usual top results and keep a fixed evaluation set for detecting regressions.

## Locating the source of a retrieval error

Try handing the correct crop directly to the final reader. If the answer remains wrong, investigate the reader or its context. If it succeeds, move backward through ranking, candidate search and ingestion.

Choose one known target and record its rank after each operation. If it is missing from the source manifest, fix ingestion. If it ranks poorly under exhaustive scoring, inspect the image and encoder. If it falls only after compression, compare uncompressed approximate search. If it survives all stages yet the answer is wrong, open the exact final context and check the consumer’s interpretation.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://qdrant.tech/articles/what-is-vector-quantization/](https://qdrant.tech/articles/what-is-vector-quantization/)

- [https://www.pinecone.io/learn/retrieval-augmented-generation/](https://www.pinecone.io/learn/retrieval-augmented-generation/)

- [https://www.pinecone.io/learn/series/faiss/faiss-tutorial/](https://www.pinecone.io/learn/series/faiss/faiss-tutorial/)

- [https://www.pinecone.io/learn/series/faiss/vector-indexes/](https://www.pinecone.io/learn/series/faiss/vector-indexes/)

</details>

**Try it yourself**

Eight approximate top-ten results appear in the exact top ten. Only three returned items are relevant. What are the two scores?

<details>
<summary>Check my reasoning</summary>

Index recall at ten is 80%. Task precision at ten is 30%. They compare against different sets.

</details>

<!-- trainee-navigation -->
[← Previous — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md) · [Next → — Transfer learning, LoRA, quantization, compilation and parallel execution](dl-deployment.md)
<!-- /trainee-navigation -->
