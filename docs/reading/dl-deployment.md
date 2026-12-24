# Transfer learning, LoRA, quantization, compilation and parallel execution

<!-- trainee-navigation -->
[← Previous — Vector search, quantization, RAG and retrieval evaluation](dl-retrieval.md) · [Next → — Training and inference fundamentals](../lessons/04-torch.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Why does a 12 ms model take 90 ms to answer?

A user waits for an image to load, a queue to clear, a batch to form, the model to run and boxes to appear. Timing only the model leaves most of the experience unexplained.

Companion lab: [Operational handover](../../labs/research/06-handover.md).

For a worked example of choosing a frozen feature layer before fine-tuning, see [Feature maps: what the backbone keeps](dl-feature-maps.md#transfer-learning).

<details>
<summary>Jump to a concept</summary>

- [Adapt only what the task needs](#adapt-only-what-the-task-needs)

- [Latency, throughput and memory](#latency-throughput-and-memory)

- [Quantization, pruning and distillation](#quantization-pruning-and-distillation)

- [Compilation](#compilation)

- [Distributed execution](#distributed-execution)

- [Production handover](#production-handover)

</details>

## Adapt only what the task needs

First try a frozen backbone with a new head. If that underfits, unfreeze selected blocks or use LoRA. LoRA represents a weight update as BA with inner dimension r. For an m × n weight it learns r(m + n) values instead of mn.

A frozen encoder allows cached features and a cheap head. Unfreezing the last block lets features adapt but requires fresh forward and backward computation. Full fine-tuning updates all layers and may overfit a tiny dataset. Compare these options at matched validation opportunities and record which parameters actually received gradients.

### Count the adapter parameters

For a matrix W with m rows and n columns, low-rank adaptation learns $\Delta W=sBA$ with B of shape m × r, A of shape r × n and scale s. At m = n = 1,024 and r = 8, that is 16,384 trainable values instead of 1,048,576. The frozen base weights still occupy memory. The reduction mainly affects gradients and optimizer state.

For a linear layer, merging the update into W can remove extra inference operations. Compare merged and unmerged predictions at the deployed precision. Keep the base revision with the adapter because the same update applied to different weights defines a different model.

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

## Latency, throughput and memory

Latency measures one request’s wait. Throughput counts completed items per unit time. A batch of eight taking 40 ms processes 200 items per second while each member waits at least 40 ms. Larger batches also need more activation memory.

Consider one request arriving just after a batch launches. It waits for the current batch, for enough new inputs or a timeout, then for its own computation. A full batch can give excellent throughput and poor tail latency. Report completed examples divided by elapsed time and a distribution of individual arrival-to-response times.

Separate cold start, warmup and steady state. GPU work can be asynchronous, so a host timer around a launch may stop while the device is still busy. Use device events for kernels and a synchronized completion boundary for an isolated end-to-end measurement. Avoid adding synchronization to every production stage just to simplify timing.

Budget memory for weights, cached state, temporary workspaces, inputs and activations. During training include gradients and optimizer buffers. Test the largest resolution and realistic concurrency because several workers can each load a full model.

<a name="start-with-a-case"></a>

## Where an inference request spends its time

Suppose decoding takes 18 ms, waiting 45, inference 12 and postprocessing 15. Halving inference saves just 6 ms of the 90. Measure each stage under realistic load and synchronize device timing before interpreting the result.

The illustration uses a separate 100 ms request. Halving its 10 ms model time saves 5 ms. If a fraction f of elapsed time speeds up by a factor k and everything else is fixed, total speedup is 1/((1 − f) + f/k). In the opening example f = 12/90. Doubling model speed gives 90/84, about 1.07 times faster overall. Under load a faster model might also shorten queues. Measure that effect with a realistic arrival pattern instead of treating the fixed-cost calculation as a forecast.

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

## Quantization, pruning and distillation

Quantization stores or computes with fewer bits. Pruning removes parameters or structures. Distillation trains a smaller model on a teacher’s predictions. Recheck accuracy on rare small targets and verify that the hardware actually accelerates the chosen operations.

For affine quantization choose a positive scale s and zero point z. Round x/s, add z and clamp to the available integer range. Reconstruct with s(q − z). A broad range avoids clipping but spends fewer levels on common small values. Calibrate on representative data and examine rare cases separately. Quantization-aware training simulates these effects during optimization.

Unstructured pruning creates scattered zeros. A dense kernel may still perform all the multiplications. Removing entire channels changes tensor dimensions and can save work on ordinary hardware. Distillation trains a smaller student to match a teacher’s softened outputs, often alongside the original labels. Compare the student’s mistakes with the teacher’s on independent annotations.

## Compilation

Compilation can combine operations and specialize them for particular shapes. Separate the first compilation from steady-state timing. Replay the range of tile sizes in production to expose recompilation or fallback paths.

A compiler captures a graph of operations. Fusing a bias addition and activation can avoid writing and rereading an intermediate tensor. Dynamic shapes or data-dependent Python control flow can break a graph or force several specialized variants. Replay common and unusual shapes, count compilations and compare outputs with the original model. Near a score threshold, a tiny numeric difference can change the final number of boxes.

A FLOP count estimates arithmetic. A layer that mostly moves activations between memory and the processor may spend most of its time waiting for bytes. Fusion can accelerate that layer without reducing the operation count. Compare a profiler trace with the predicted change.

## Distributed execution

Data parallelism sends different examples to model replicas. Tensor parallelism divides operations across devices. Pipeline parallelism assigns successive stages to different devices. Communication and idle time can outweigh the work saved.

With data parallelism each worker owns a replica, processes a different batch and synchronizes gradients. Four devices with eight examples each and two accumulation steps see 64 examples per update if batches are full and disjoint. Check how the distributed sampler handles a partial final batch. Repeated evaluation samples can bias metrics.

Tensor parallelism splits one operation across devices and communicates partial results. Pipeline parallelism sends microbatches through groups of layers. Early and late stages can sit idle while the pipeline fills and drains. For inference, independent replicas may be simpler when the model fits on one device. Measure communication and utilization before choosing.

## Production handover

Package the preprocessing, weights, class order, thresholds and runtime versions together. Reload in a clean environment, process a new image and verify that the consuming application draws the right boxes. Record the previous working version for rollback.

Rebuild the service from a versioned bundle containing weights, preprocessing, runtime configuration, label order and thresholds. Compare one reference request through the eager model, optimized model and serialized service response. Then send a new input, a malformed input and an unusually large valid one. Check the downstream display and failure handling.

Record hardware, precision, shapes, concurrency, warmup, throughput, latency percentiles and quality by slice. Define the change that would trigger rollback. Keep a previous working bundle available and verify that its result can still be read by the current consumer.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://cs231n.stanford.edu/slides/2025/lecture_11.pdf](https://cs231n.stanford.edu/slides/2025/lecture_11.pdf)

- [https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)

- [https://huggingface.co/blog/hf-bitsandbytes-integration](https://huggingface.co/blog/hf-bitsandbytes-integration)

- [https://huggingface.co/docs/peft/main/en/conceptual_guides/lora](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora)

- [https://huggingface.co/docs/transformers/en/training](https://huggingface.co/docs/transformers/en/training)

- [https://huggingface.co/docs/transformers/perf_train_gpu_many](https://huggingface.co/docs/transformers/perf_train_gpu_many)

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
