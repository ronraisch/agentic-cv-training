# Training and inference fundamentals

<!-- trainee-navigation -->
[← Previous — Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) · [Next → — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md)
<!-- /trainee-navigation -->

[Deep Learning syllabus](../syllabi/deep.md) · [Oriented detection](../../labs/research/04-oriented-detection.md) · [Ordinary-camera video](../../labs/research/05-video.md) · [RabbitMQ/SAM3](../../labs/research/05b-rabbitmq-sam3-detector.md)

The loss went down. Did the layer you meant to train actually change? Trace one adjustable number from the input to a saved prediction. Start with the notebook. Use the worked checks below when you need to explain the result.

## Notebook exercise · Can you tell a horizontal stripe from a vertical one?

Before training the detector, create a notebook called `stripe_classifier.ipynb`. Use the [PyTorch Blitz](../../readings/pytorch-blitz.html) as a reference and your prepared PyTorch environment. This is a short CPU exercise. You can make the entire dataset in memory.

1. Set a seed. Make 64 grayscale images of size 8 × 8 with random pixel intensities between 0 and 0.2. Add 0.8 to the two center columns of even-numbered examples and to the two center rows of odd-numbered ones. Label vertical stripes 0 and horizontal stripes 1. Plot both, with their labels.
2. Make a fresh batch of 16 test images with the same recipe. Show the input shape `[64, 1, 8, 8]` and the integer target shape `[64]`. Explain what each axis means.
3. Use `Flatten` and a linear layer with 64 inputs and two outputs. Show one pair of raw scores. Train for ten full-batch steps with cross-entropy and SGD at learning rate 0.1. Record the loss. Save a **clone** of one weight before the first step and show its gradient and value after that step.
4. Switch to evaluation mode and disable gradient tracking. Show two predictions and the number correct out of 16. Swap the order of two test images. Does the prediction follow the image or its position? Explain why the original alternating order could hide a bad test.

Restart the kernel and run all cells. Walk your mentor through every cell in your own words, from the pixels to the two scores, the gradient, the weight update and the final decision. Explain why perfect results here tell you little about photographs.

## A reshape can mix pixels and channels before training begins

Take a one-row image with two RGB pixels. The storage order is red, green and blue for the first pixel, then the same three colors for the second. A tensor describes these values with a shape, numeric type (dtype) and device. It may also keep the computation history that automatic differentiation needs.

| View | First row or channel | Second | Third |
|---|---|---|---|
| Input pixels | (10, 20, 30) | (40, 50, 60) | — |
| Channels after a permutation | R (10, 40) | G (20, 50) | B (30, 60) |
| Channels after a plain reshape | (10, 20) | (30, 40) | (50, 60) |

Both proposed outputs have shape (3, 1, 2). Only a permutation from height, width, channels to channels, height, width preserves the intended colors. In PyTorch, `image.permute(2, 0, 1)` puts the old channel axis first. What is the red value of the second pixel? Index the output at `[0, 0, 1]`. A permutation gives 40. A reshape gives 20, the green value of the first pixel. Both pass the same shape check.

## Follow one weight from a loss of 4 to a loss of 0.16

Suppose an input of 2 should produce 6. Our model multiplies its input by one weight, initially 2. It predicts 4, missing the target by −2. Squaring that difference gives loss 4.

A tiny increase in the weight raises the prediction by twice as much. Near an error of −2, increasing the error by a small amount changes its square by approximately −4 times that amount. Multiply those two rates to get the loss gradient with respect to the weight, −8. The negative sign tells us increasing the weight will help here.

| Stage | Calculation | Result |
|---|---|---|
| Forward | 2 × 2 | 4 |
| Backward | 2 × (4 − 6) × 2 | −8 |
| Update with learning rate 0.1 | 2 − 0.1 × (−8) | 2.8 |
| New loss | (2 × 2.8 − 6)² | 0.16 |

Can we check the derivative without trusting the formula? Evaluate the loss just to either side of 2 and divide the change in loss by the distance between those weights. This Python experiment also saves the new weight and checks a previously unseen input.

```python
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory

def loss(weight):
    return (2 * weight - 6) ** 2

weight = 2.0
epsilon = 1e-5
slope = (loss(weight + epsilon) - loss(weight - epsilon)) / (2 * epsilon)
assert isclose(slope, -8.0)
weight -= 0.1 * slope
with TemporaryDirectory() as folder:
    path = Path(folder) / "weight.txt"
    path.write_text(str(weight))
    restored = float(path.read_text())
    print(round(loss(restored), 2), round(3 * restored, 2))
```

The result is `0.16 8.4`. The second value checks that the reader uses the saved weight. A perfect multiplier would predict 9 on input 3. One useful update still leaves an error.

## Two backward passes can turn −8 into −16

In a PyTorch training loop, place inputs and targets on compatible devices. Clear old gradients with `optimizer.zero_grad()`, compute the prediction and loss, use `loss.backward()` to accumulate gradients, then call `optimizer.step()` to apply the optimizer’s rule.

Two fresh forward and backward passes at the same weight without clearing gradients would accumulate −16. Plain gradient descent at the same learning rate now takes the weight to 3.6 and gives loss 1.44. That is still below 4. A falling loss alone would miss the mistake. To average two equally sized batches with mean losses, divide each loss by two before accumulation.

![At a fixed weight each backward pass adds minus eight to the gradient. Clearing first restores minus eight on pass two.](../reading/assets/backward-sum.svg)

Try the same operation with PyTorch on the CPU. The second pass builds a fresh graph while the parameter still holds its previous gradient.

```python
import torch

w = torch.nn.Parameter(torch.tensor(2.0))
optimizer = torch.optim.SGD([w], lr=0.1)
optimizer.zero_grad()
for expected in [-8, -16]:
    ((2 * w - 6) ** 2).backward()
    assert w.grad.item() == expected
assert w.item() == 2.0  # Backward has only accumulated gradients.
optimizer.step()
print(round(w.item(), 2), round((2 * w.item() - 6) ** 2, 2))
```

This prints `3.6 1.44`. Suppose the two batches contain one example and three examples. Dividing both mean losses by two gives the first example half the influence. To recover the mean over all four examples, multiply the first mean by 1/4 and the second by 3/4. With masked labels, count the valid targets that actually contribute.

Check gradient norms and compare parameters before and after the step. Converting a detached tensor through NumPy in the loss path can sever the graph. A frozen encoder can stay fixed while a small prediction head changes. Check logits versus probabilities, target dtype, missing-label masks and whether the reduction divides by the intended count.

## Evaluation mode and gradient tracking answer different questions

Calling `model.eval()` changes the behavior of layers such as dropout and BatchNorm. A gradient-enabled forward pass can still record operations in that mode. Conversely, `torch.no_grad()` by itself leaves training-mode dropout active. Use evaluation mode and an appropriate no-gradient or inference scope together for ordinary prediction. Restore the caller’s state even on failure if promised. Save only needed detached CPU values for reports so lists of outputs do not retain entire GPU graphs.

Start with a visual check of the batch and ground truth, inspect ranges and shapes, verify a single update and try to overfit two to eight fixed examples without augmentation. Reload into a fresh model before scaling up. Tiny-set success tests the training path. It says little about performance on another camera.

Keep the architecture, configuration, `state_dict`, class map, preprocessing, input provenance and checkpoint selection rule together. Report missing and unexpected keys when loading partial state. To resume training also preserve optimizer state, step, scheduler and relevant random state. Even fixed seeds cannot guarantee equality across different devices, kernels and software versions.

## Attention and representation foundations

One query of shape (1, 4) meets two keys of shape (2, 4). Suppose their dot products
are 0 and 2. Divide by the square root of the key width, 2. Softmax turns (0, 1)
into weights about (0.27, 0.73). With scalar values 0 and 10, the result is 7.3.
Swap the two keys together with their values and the query still returns 7.3.
Swap just the values and it returns 2.7. In unmasked self-attention without position
information the queries move with the tokens too. The output rows follow the same
permutation. This property is called permutation equivariance. In ordinary decoder
cross-attention, decoder states supply queries and encoder memory supplies keys/values.
Patch resolution, pooling and spatial/temporal information affect small-object and event evidence.

Understand supervised versus self-supervised objectives, embeddings, transfer learning and
contrastive alignment at concept level. A text-aligned representation can support new descriptions,
but similarity is not a verified answer probability. Draw how [recurrent state](../reading/dl-sequences.md) carries evidence between frames. Sketch the parts of an [autoencoder, VAE, GAN and diffusion model](../reading/dl-generative.md) and explain what each part contributes. Detailed gate derivations, generative implementations, distributed training code and full architecture derivations are optional.

Self-check: trace one loss to a parameter update; explain eval versus no-grad; compare pooled frame
presence evidence with evidence needed to establish a temporal event.

Required companion: [embeddings, VLMs, open-vocabulary detection and open-model usage](07-open-models.md).
Use its shared introduction instead of repeating the representation basics here.

## Required applied pipeline

In the DL/video block, complete [RabbitMQ, SAM3 pseudo-labels and detector training](../../labs/research/05b-rabbitmq-sam3-detector.md).
Explain pseudo-label uncertainty, video-level data splits, mask-to-box contracts and independent
evaluation, alongside acknowledgment/redelivery, idempotent outputs and bounded GPU concurrency.
This has its own 24-hour project allocation; record it separately from the DL study estimate.

<!-- trainee-navigation -->
[← Previous — Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) · [Next → — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md)
<!-- /trainee-navigation -->
