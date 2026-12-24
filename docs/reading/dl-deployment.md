# Transfer learning, LoRA, quantization, compilation and inference

<!-- trainee-navigation -->
[← Previous — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md) · [Next → — Training and inference fundamentals](../lessons/04-torch.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The model takes 12 ms. Who spent the other 78?

![A single 90 ms request spends 18 ms decoding, 45 waiting, 12 in the model and 15 preparing the output.](assets/openings/dl-deployment.svg)

You have one afternoon to make this faster. Where would you spend it?

<details>
<summary>Check your prediction</summary>

Cut model time in half and you save six milliseconds. Cut waiting time in half and you save 22.5, assuming other costs stay fixed. Time the whole request before choosing an optimization.

</details>

Companion lab: [Operational handover](../../labs/research/06-handover.md).

For a worked example of choosing a frozen feature layer before fine-tuning, see [Feature maps: what the backbone keeps](dl-feature-maps.md#transfer-learning).

<details>
<summary>Jump to a concept</summary>

- [Low-rank adapters change a layer through two small matrices](#adapt-only-what-the-task-needs)

- [Eight images in 40 ms means 200 per second at full load](#latency-throughput-and-memory)

- [Faster inference only saves the time spent inside the model](#start-with-a-case)

- [Quantization rounds weights. Pruning removes them. Distillation teaches a smaller model](#quantization-pruning-and-distillation)

- [Fusing operations can save a trip to memory](#compilation)

- [Replay a difficult input in a fresh installation](#production-handover)

</details>

<a name="adapt-only-what-the-task-needs"></a>

## Low-rank adapters change a layer through two small matrices

We have two complaints about the same service. It misses vans and it feels slow. A new training run can consume a week without touching the 45 ms spent waiting. Let’s put a separate experiment behind each complaint.

Freeze the image encoder and cache its features. Fit a small van classifier. If it struggles even on training examples, compare with unfreezing the last block. Once that block changes, its old outputs are stale. You can still cache the unchanged prefix if its inputs stay fixed.

### Two narrow matrices replace one full update

Suppose one layer uses a 512 × 512 matrix W. Instead of updating all 262,144 entries, send the input through a narrow detour. Matrix A reduces 512 numbers to eight. Matrix B expands them back. Add this result, scaled by s, to the original output. In symbols the weight update is $\Delta W=sBA$.

![The square base matrix stays frozen. Only the two thin strips learn. Each holds 4,096 weights.](assets/worked/dl-deployment-0.svg)

The square base matrix stays frozen. Only the two thin strips learn. Each holds 4,096 weights.

For m outputs, n inputs and rank r, the two matrices need r(m + n) trainable entries. Here that’s 8,192. This is low-rank adaptation (LoRA). For a linear layer we can add the update into the original weights at export. Compare merged and unmerged outputs at the target precision. The base weights still occupy space.

### Self-check

You train only a linear head on frozen, unchanged embeddings. Which work can be reused across head-training runs on those inputs?

- A. The optimal head weights for every label set

- B. The test labels as training data

- C. The computed embeddings

- D. A different encoder's incompatible outputs

<details>
<summary>Show answer and explanation</summary>

**C. The computed embeddings**

Fixed preprocessing and encoder weights produce the same features, so the features can be cached across head experiments.

</details>

<a name="latency-throughput-and-memory"></a>

## Eight images in 40 ms means 200 per second at full load

A batch of eight finishes in 40 ms. Keep the device busy and that’s 200 images per second. No image in that batch received a five-millisecond response. One that narrowly missed the previous departure also waited for a batch to form.

| Batch | Time | Images / s |
| --- | --- | --- |
| 1 | 10 ms | 100 |
| 8 | 40 ms | 200 |

Time from arrival to response for each request. Report the median and the slow tail, such as the 95th percentile, at realistic concurrency. Separate cold start, warmup and steady state. Use device events or synchronize at measurement boundaries when timing asynchronous GPU work.

Count weights, cached state, temporary workspaces, inputs and activations at the largest shape you will accept. Training also needs gradients and optimizer state. Increase batch size while recording peak memory, throughput and the slow tail together.

<a name="start-with-a-case"></a>

## Faster inference only saves the time spent inside the model

In the opening trace, decoding takes 18 ms, waiting 45, inference 12 and cleanup 15. Pick the faster change before running this calculation.

```python
for wait, model in [(45, 12), (45, 6), (22.5, 12)]:
    elapsed = 18 + wait + model + 15
    print(elapsed, round(90/elapsed, 2))
```

```text
90 1.0
84 1.07
67.5 1.33
```

For a stage occupying fraction f of serial time, speeding that stage up by a factor k leaves a fraction (1 − f) + f/k of the total. Take the reciprocal for overall speedup. Check it on the separate 100 ms example below. Then measure again under load. A faster model may change the queue itself.

![Make inference twice as fast. Save 5 ms. Preprocess: 25 ms; Model: 10 ms; Postprocess: 65 ms](assets/dl-deployment-toy.svg)

### Self-check

A request spends 25 ms before the model, 10 ms in it and 65 ms afterwards. The model becomes twice as fast. What is the new total?

- A. 90 ms

- B. 95 ms

- C. 50 ms

- D. 105 ms

<details>
<summary>Show answer and explanation</summary>

**B. 95 ms**

Only the 10 ms stage changes. It becomes 5 ms, so the total is 25 + 5 + 65 = 95 ms.

</details>

<a name="quantization-pruning-and-distillation"></a>

## Quantization rounds weights. Pruning removes them. Distillation teaches a smaller model

Quantization maps a real number x to an integer by rounding x/s, adding a zero point z and clipping to the allowed range. Recover an approximation with s(q − z). At scale 0.1 and zero point 0, 0.34 returns as 0.3. A threshold at 0.32 would notice. Calibrate on representative data and inspect borderline vans after conversion.

| Step 0.1 | Code | Restored |
| --- | --- | --- |
| x = 0.18 | 2 | 0.2 |
| x = 0.21 | 2 | 0.2 |

Pruning individual weights leaves scattered zeros. A dense kernel can happily multiply every one of them. Removing whole channels changes the work more directly. Distillation trains a smaller student to imitate a larger teacher, often using soft class scores alongside labels. Check the student on the teacher’s mistakes too.

<a name="compilation"></a>

## Fusing operations can save a trip to memory

Picture a bias addition writing an entire feature map to memory and an activation reading it straight back. A compiler can capture the operations and fuse them so intermediate values stay local. The arithmetic count barely changes. The time can change considerably if memory traffic was the limit.

![A fused operation avoids writing the intermediate activation to memory and reading it back.](assets/atlas/32-4.svg)

Measure the first compilation separately. Repeat with the shapes used in production, including odd sizes. A specialized graph might run quickly for 640 × 640 and compile all over again for the next camera. Compare outputs and timing for every supported path.

<a name="production-handover"></a>

## Replay a difficult input in a fresh installation

Give a teammate the versioned bundle and one troublesome van. Include preprocessing, weights, runtime versions, class order, thresholds and postprocessing. Reload in a clean environment. Compare the input tensor, raw scores and final boxes in that order. The first disagreement narrows the search.

| Same van | Input | Result |
| --- | --- | --- |
| Lab | RGB | van |
| Service | BGR | car |

Attach a benchmark with hardware, precision, shapes, batch policy, concurrency, warmup, latency percentiles, throughput, memory and quality by slice. Keep a known-good version and rehearse restoring it. The next person should be able to reproduce both the van decision and the wait.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)

- [https://huggingface.co/blog/hf-bitsandbytes-integration](https://huggingface.co/blog/hf-bitsandbytes-integration)

- [https://huggingface.co/docs/peft/main/en/conceptual_guides/lora](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora)

- [https://huggingface.co/docs/transformers/en/training](https://huggingface.co/docs/transformers/en/training)

- [https://medium.com/geekculture/ai-compilers-ae28afbc4907](https://medium.com/geekculture/ai-compilers-ae28afbc4907)

- [https://www.ultralytics.com/glossary/inference-latency](https://www.ultralytics.com/glossary/inference-latency)

</details>

**Try it yourself**

What is the best possible latency if inference in the 90 ms request becomes instantaneous and other costs stay fixed?

<details>
<summary>Check my reasoning</summary>

78 ms. The queue alone still accounts for 45 ms.

</details>

<!-- trainee-navigation -->
[← Previous — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md) · [Next → — Training and inference fundamentals](../lessons/04-torch.md)
<!-- /trainee-navigation -->
