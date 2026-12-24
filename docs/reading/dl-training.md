# Neural networks, backpropagation, optimization and reliable training

<!-- trainee-navigation -->
[← Previous — Deep Learning course videos and reading](deep.md) · [Next → — CNNs, receptive fields and efficient architecture families](dl-cnns.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The update points downhill. Can you still make things worse?

![A U-shaped loss curve bottoms out at weight 8/3. Starting at 2, one step lands at 2.6 and another at 4.](assets/openings/dl-training.svg)

You want 3w to equal 8. Start at w = 2. Which of the two updates would you take?

<details>
<summary>Check your prediction</summary>

At weight 2 the model predicts 6 instead of 8. Moving to 2.6 nearly fixes it. Moving to 4 predicts 12 and doubles the size of the error. The direction was useful. The stride was ambitious.

</details>

To turn a bad learning curve or a missed object into a focused experiment, see [Deep learning intuition: find the bottleneck](dl-intuition.md).

<details>
<summary>Jump to a concept</summary>

- [Layers and representational capacity](#layers-and-representational-capacity)

- [Loss and backpropagation](#loss-and-backpropagation)

- [Optimization and regularization](#optimization-and-regularization)

- [Initialization, activations and normalization](#initialization-activations-and-normalization)

- [A training loop you can defend](#a-training-loop-you-can-defend)

- [Checkpoint and operational evidence](#checkpoint-and-operational-evidence)

- [Turning a training failure into a specific question](#turning-a-training-failure-into-a-specific-question)

- [Softmax derivatives and label conventions](#softmax-derivatives-and-label-conventions)

</details>

## Layers and representational capacity

Start with a network small enough to train on paper. An input of 3 should produce 8. Your model multiplies the input by a weight w, currently 2. It predicts 6. Which way should w move?

A layer combines inputs with learned weights and usually adds a bias. Stack two linear layers and you can multiply their matrices into one. An activation such as ReLU, which replaces negative values by zero, lets different inputs follow different linear rules.

For a vector with four entries and three output units, $h=Wx+b$ uses a 3 × 4 matrix and three biases. Each output reads all four inputs. Compose two affine maps and distribute the second matrix through the first. You get a new matrix W₂W₁ and bias W₂b₁ + b₂. Depth alone has added no new kind of function.

ReLU introduces a bend at zero. For example ReLU(x) + ReLU(−x) gives the absolute value of x. Two units can now express a shape that a single straight line cannot. Increasing width supplies more intermediate features. Increasing depth lets later units combine earlier decisions.

## Loss and backpropagation

Use half the squared error L = (ŷ − y)²/2. The derivative with respect to the prediction is ŷ − y = −2. Since ŷ = 3w, changing w changes the prediction three times as fast. The chain rule multiplies these effects to give −6.

Consider $z=w\,x$ followed by a square, so the final prediction is z². At x = 2 and w = 3, z is 6 and the prediction is 36. Increasing z slightly changes the prediction at rate 12. Changing w changes z at rate 2. Multiply to obtain 24 for the derivative of the prediction with respect to w. For a loss, multiply once more by the derivative of the loss with respect to that prediction.

When one value feeds two branches, add the contributions coming back from both. Automatic differentiation records the operations and traverses them in reverse, reusing intermediate values. A detached branch contributes nothing through the cut even if its output still affects the reported loss.

For a numerical check, evaluate the loss at w + ε and w − ε and divide their difference by 2ε. Use a deterministic example away from activation corners. A large ε tests a wide interval and a tiny ε loses precision through subtraction.

<a name="start-with-a-case"></a>

## Following one weight through a training step

Gradient descent subtracts the derivative times a learning rate. At rate 0.1 the new weight is 2.6. The prediction rises to 7.8 and the loss falls from 2 to 0.02. Backpropagation repeats the same chain rule through all layers.

![Try a smaller step size of 0.05. The prediction approaches 8 more slowly. The orange segment shows the remaining error.](assets/gradient.gif)

Try a smaller step size of 0.05. The prediction approaches 8 more slowly. The orange segment shows the remaining error.

The code uses a second example where the prediction starts too high. At input 2 and weight 3, the model predicts 6 against a target of 4. The residual is +2. The derivative of half squared loss with respect to the weight is 2 × 2 = 4. A step of 0.1 lowers the weight to 2.6. Recompute the prediction before checking the new loss. Half of 1.2 squared is 0.72.

![One weight. No mystery gradients. x=2, w=3; Prediction=6; Loss=2; gradient=4](assets/dl-training-toy.svg)

```python
x, target, w = 2.0, 4.0, 3.0
prediction = w * x
gradient = (prediction - target) * x
w -= 0.1 * gradient
new_loss = 0.5 * (w * x - target) ** 2
print(round(w, 2), round(new_loss, 2))
```

```text
2.6 0.72
```

### Self-check

The prediction is 2w, the target is 4, and the loss is half the squared error. At w = 3, what is the derivative with respect to w?

- A. 4

- B. 0

- C. −4

- D. 2

<details>
<summary>Show answer and explanation</summary>

**A. 4**

The prediction error is 6 − 4 = 2. The prediction changes by 2 for each unit of w, so the chain rule gives 2 × 2 = 4.

</details>

## Optimization and regularization

A minibatch estimates the gradient from a few examples. Momentum carries some direction across batches. Adam also scales updates using recent squared gradients. Weight decay discourages large weights and dropout randomly removes activations during training.

For stochastic gradient descent, sample a batch and average its gradients. A larger batch often reduces variation between updates, but at a fixed epoch count it also means fewer updates. Momentum smooths the direction over time. Adam tracks first and second moments and corrects their early bias. Its denominator reduces the step for coordinates with consistently large squared gradients.

Adding an L2 penalty contributes a gradient proportional to the weights. With ordinary SGD this can act like multiplying weights by a shrinkage factor. Adaptive scaling changes that relationship. AdamW applies weight decay separately. Dropout randomly masks activations during training and scales the survivors, so evaluate with the correct mode. Choose a learning-rate schedule using held-out performance.

## Initialization, activations and normalization

Initial weights determine whether signals shrink or grow across layers. Normalization stabilizes their scale. Batch normalization usually uses running statistics at evaluation, so switching the model to evaluation mode matters even when you never update a weight.

If a neuron sums n independent unit-variance inputs with centred independent weights, its preactivation variance is roughly n times the weight variance. For a symmetric signal, ReLU discards about half the second moment. He initialization uses weight variance near 2/n to compensate. Xavier initialization balances input and output widths for approximately linear activations.

A saturated sigmoid has a tiny derivative. A ReLU receiving only negative inputs receives zero local gradient. Plot activation ranges and the fraction of zeros across layers. Batch normalization estimates statistics across examples and often spatial positions per channel. Layer normalization usually normalizes features within one example or token. Tiny batches affect the former much more directly.

In PyTorch, BatchNorm commonly tracks running estimates for evaluation. LayerNorm computes statistics over its configured dimensions for each input in both modes. Compare one image alone and in a mixed batch. If evaluation unexpectedly changes with batch composition, inspect mode and normalization settings before investigating random seeds.

## A training loop you can defend

For each batch, clear old gradients unless accumulating intentionally, run the forward calculation, compute the loss, backpropagate and update. Evaluate separately on held-out examples with training-only behaviour disabled.

Take a two-image batch. Record the axes and type of every target. Cross-entropy for a single class per image normally takes raw class scores and integer indices. Binary cross-entropy with logits expects compatible floating targets. For a partially labelled mask, remove ignored pixels from both the numerator and the averaging count. Handle a batch with no valid targets explicitly.

Gradients accumulate until cleared. To reproduce an average over four equal-sized microbatches, backpropagate a quarter of each mean loss before one optimizer step. Unequal valid counts need corresponding weights. Verify that a trainable parameter changes and a frozen parameter stays fixed. Batch-dependent layers can still behave differently from a single larger batch.

## Checkpoint and operational evidence

Save the weights, class order and preprocessing together. To resume training, include optimizer and schedule state and the training position. Reload in a fresh process and compare predictions for a known example.

Save a reference input and its expected predictions alongside the selected checkpoint. Reconstruct the architecture in a clean process, check missing and unexpected state keys, restore class order and preprocessing and compare within an appropriate numeric tolerance. Then try an input absent from the saved report. The first comparison tests reproducibility and the second catches accidental reuse of an old prediction.

For a genuine restart, restore optimizer moments, scheduler position, mixed-precision scaler where used, training step and random state. A resumed optimizer with empty moments can change the next update even when the loaded predictions match exactly.

### Self-check

Which check provides evidence that a saved checkpoint is actually used for inference?

- A. Compare the two file sizes

- B. Confirm the filename exists

- C. Keep the training process alive and run its current model

- D. Reload in a fresh process and compare predictions with the expected run

<details>
<summary>Show answer and explanation</summary>

**D. Reload in a fresh process and compare predictions with the expected run**

A fresh process exercises loading, configuration and the inference consumer. The prediction comparison checks the restored behaviour.

</details>

## Turning a training failure into a specific question

Try fitting a handful of correctly labelled examples first. If the loss barely moves, inspect gradients and compare a weight before and after the update. If that works but validation fails, inspect the split and example differences.

If one tiny batch never fits, inspect the transformed labels and whether the optimizer owns the current parameter objects. A head replaced after optimizer construction can receive gradients yet never update. If training succeeds and inference fails, compare preprocessing and model mode on the very same tensor. If only new sites fail, separate data shift from model wiring by replaying known samples through the deployment path.

## Softmax derivatives and label conventions

Softmax turns scores into probabilities by exponentiating and dividing by their sum. For cross-entropy with a one-hot target, each logit’s derivative is predicted probability minus target. The correct class therefore gets a negative derivative until its probability reaches one.

Let sᵢ = exp(zᵢ)/Σⱼ exp(zⱼ). Differentiating the numerator contributes sᵢ when i = k. Differentiating the denominator subtracts sᵢsₖ for every pair. Thus ∂sᵢ/∂zₖ = sᵢ(δᵢₖ − sₖ), where δ is one for equal indices and zero otherwise.

For a target distribution y summing to one, cross-entropy equals log Σⱼ exp(zⱼ) − Σᵢ yᵢzᵢ. Differentiate to obtain sₖ − yₖ. The gradients sum to zero because adding the same constant to every logit leaves probabilities unchanged. Independent multilabel targets need their own binary losses because several can be true at once.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://josh-tobin.com/assets/pdf/troubleshooting-deep-neural-networks-01-19.pdf](http://josh-tobin.com/assets/pdf/troubleshooting-deep-neural-networks-01-19.pdf)

- [http://neuralnetworksanddeeplearning.com](http://neuralnetworksanddeeplearning.com)

- [http://neuralnetworksanddeeplearning.com/chap4.html](http://neuralnetworksanddeeplearning.com/chap4.html)

- [https://cs231n.github.io/optimization-1/](https://cs231n.github.io/optimization-1/)

- [https://cs231n.github.io/optimization-2/](https://cs231n.github.io/optimization-2/)

- [https://cs231n.stanford.edu/slides/2025/lecture_1_part_1.pdf](https://cs231n.stanford.edu/slides/2025/lecture_1_part_1.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_1_part_2.pdf](https://cs231n.stanford.edu/slides/2025/lecture_1_part_2.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_3.pdf](https://cs231n.stanford.edu/slides/2025/lecture_3.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_4.pdf](https://cs231n.stanford.edu/slides/2025/lecture_4.pdf)

- [https://developers.google.com/machine-learning/crash-course/neural-networks/activation-functions](https://developers.google.com/machine-learning/crash-course/neural-networks/activation-functions)

- [https://eli.thegreenplace.net/2016/the-softmax-function-and-its-derivative/](https://eli.thegreenplace.net/2016/the-softmax-function-and-its-derivative/)

- [https://emiliendupont.github.io/2018/01/24/optimization-visualization/](https://emiliendupont.github.io/2018/01/24/optimization-visualization/)

- [https://en.wikipedia.org/wiki/Batch_normalization#Length-Direction_Decoupling](https://en.wikipedia.org/wiki/Batch_normalization#Length-Direction_Decoupling)

- [https://github.com/Jaewan-Yun/optimizer-visualization](https://github.com/Jaewan-Yun/optimizer-visualization)

- [https://twitter.com/itayevron/status/1328421322821693441?s=08](https://twitter.com/itayevron/status/1328421322821693441?s=08)

- [https://twitter.com/ylecun/status/1274782757907030016](https://twitter.com/ylecun/status/1274782757907030016)

- [https://www.cs.toronto.edu/~urtasun/courses/CSC411_Fall16/05_nn.pdf](https://www.cs.toronto.edu/~urtasun/courses/CSC411_Fall16/05_nn.pdf)

- [https://yassin01.medium.com/adam-vs-adamw-understanding-weight-decay-and-its-impact-on-model-performance-b7414f0af8a1](https://yassin01.medium.com/adam-vs-adamw-understanding-weight-decay-and-its-impact-on-model-performance-b7414f0af8a1)

</details>

**Try it yourself**

Use the original weight and a learning rate of 1. Does the loss improve?

<details>
<summary>Check my reasoning</summary>

The weight jumps to 8 and the prediction to 24. Loss becomes 128. The derivative gave a useful direction, but the step was too large.

</details>

<!-- trainee-navigation -->
[← Previous — Deep Learning course videos and reading](deep.md) · [Next → — CNNs, receptive fields and efficient architecture families](dl-cnns.md)
<!-- /trainee-navigation -->
