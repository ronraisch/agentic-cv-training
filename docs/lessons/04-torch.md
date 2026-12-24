# Training and inference fundamentals

<!-- trainee-navigation -->
[← Previous — Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) · [Next → — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md)
<!-- /trainee-navigation -->

## The loss fell. Did the new head learn?

![The loss drops from 1.8 to 0.6 while a selected head weight remains exactly 0.37 at three checkpoints.](../reading/assets/openings/lesson-04.svg)

<details>
<summary>Check your prediction</summary>

A single stationary weight proves little. Compare the whole head before and after one step, inspect its gradients and verify that the optimizer contains the new parameters. A trainable backbone can lower the loss by itself.

</details>

[Deep Learning syllabus](../syllabi/deep.md) · [Oriented detection](../../labs/research/04-oriented-detection.md) · [Ordinary-camera video](../../labs/research/05-video.md) · [RabbitMQ/SAM3](../../labs/research/05b-rabbitmq-sam3-detector.md)

The loss fell by two thirds. Your chosen weight still reads 0.37. First print more digits. Then ask whether the optimizer even knows the parameter exists.

<a name="follow-one-batch"></a>

## Permute the axes to move channels before height and width

Draw a target on a rectangular crop. Trace height × width × channels through the loader. A typical PyTorch convolution wants batch × channels × height × width. Permuting moves axes. Reshaping just changes how you group consecutive values. Predict which pair below contains only red.

```python
pixels = [10, 20, 30, 40, 50, 60]  # RGB, RGB
print(pixels[:2], pixels[::3])
```

The first pair mixes red and green. The strided slice gives 10 and 40. Check channel order, dtype, range and device for the real batch. Trace padding, stride and [receptive field](../reading/dl-cnns.md) through a block. Where does its shortcut rejoin? Which normalization layers remember statistics between batches?

Now choose a trainable parameter `p` inside the head. In your existing training loop, after building the loss and before stepping, try this inspection.

```python
before = p.detach().clone()
optimizer.zero_grad(set_to_none=True)
loss.backward()
print(any(p is q for g in optimizer.param_groups for q in g["params"]))
print(None if p.grad is None else p.grad.abs().max().item())
optimizer.step()
print((p.detach() - before).abs().max().item())
```

A missing gradient suggests an unused path, a freeze or a broken connection, perhaps a detour through NumPy. A zero gradient means a tensor arrived. Inspect ignored labels, target dtype, averaging denominator and whether the loss expects logits. A gradient with no update sends you to the parameter groups, learning rate and numerical precision. This check assumes one step per batch. Clearing gradients between microbatches defeats intentional accumulation.

![The tangent points downhill, but step size decides where the update lands.](../reading/assets/worked/dl-training-0.svg)

Fit two to eight fixed examples without augmentation. Success tells us something about wiring. To learn about generalization we still need unseen data.

<a name="reopen-the-model"></a>

## Reload the checkpoint and compare outputs on the same pixels

Save the architecture, config, state dictionary, class map, preprocessing, data provenance and selection rule. Record trainable layers, seeds, devices, kernels and versions. Include optimizer state for a resume. Reload in a fresh process and inspect missing and unexpected keys. A randomly initialized head can produce very tidy numbers.

Use `eval()` for dropout and batch normalization behaviour and an inference or no-gradient context for graph recording. Restore the caller’s previous mode even on errors. Save just the detached CPU values needed for comparison. Replay the original crop.

<a name="attention-and-representation-foundations"></a>

## Without positions, permuting tokens permutes self-attention outputs

Follow [one attention calculation](../reading/dl-attention.md). Permute the inputs without position cues or an order-dependent mask. Self-attention outputs follow the permutation. In cross-attention the decoder supplies queries and encoder memory supplies keys and values. Which axis counts answers?

Compare a [self-supervised embedding](../reading/dl-self-supervision.md) with a supervised one on the same car. Pool over the whole image, then just the car. Averaging across frames can also discard order. Use the [open-model lesson](07-open-models.md) to test what a score means.

<a name="required-applied-pipeline"></a>

## Train a detector from SAM3 labels delivered through RabbitMQ

Reserve the separate 24 hours for [RabbitMQ, SAM3 pseudo-labels and detector training](../../labs/research/05b-rabbitmq-sam3-detector.md). Trace one uncertain mask to its box and split by video. Evaluate on independent labels. Suppose the worker saves that box and crashes before acknowledging the message. Show what a second delivery does and how you bound simultaneous GPU work.

<!-- trainee-navigation -->
[← Previous — Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) · [Next → — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md)
<!-- /trainee-navigation -->
