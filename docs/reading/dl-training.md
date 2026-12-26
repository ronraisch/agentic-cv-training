# Neural networks, backpropagation, optimization and reliable training

<!-- trainee-navigation -->
[← Previous — Deep Learning course videos and reading](deep.md) · [Next → — CNNs, receptive fields and efficient architecture families](dl-cnns.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**How can every update point downhill and still make the loss worse?** Train the smallest possible regressor. It sees a single input of 1 and should return 3. Its prediction is just its weight. Start at zero and watch whether the next two predictions get closer to 3.

A trainable model turns input values into a prediction. To change its predictions, we need adjustable numbers called weights, a way to measure error and a rule for updating the weights. The chapter builds this path from a single computation to a training loop that can be checked after a restart.

To turn a bad learning curve or a missed object into a focused experiment, see [Deep learning intuition: find the bottleneck](dl-intuition.md).

<details>
<summary>Jump to a concept</summary>

- [Why stack layers if two straight lines still give a straight line?](#layers-and-representational-capacity)

- [Loss and backpropagation](#loss-and-backpropagation)

- [For x = 1 and half-squared loss, a step of two reverses the error](#worked-dl-training)

- [How learning rate, noise and regularization change a training run](#optimization-and-regularization)

- [Initialization, activations and normalization](#initialization-activations-and-normalization)

- [A training loop you can defend](#a-training-loop-you-can-defend)

- [Checkpoint and operational evidence](#checkpoint-and-operational-evidence)

- [Turning a training failure into a specific question](#turning-a-training-failure-into-a-specific-question)

- [Softmax derivatives and label conventions](#softmax-derivatives-and-label-conventions)

</details>

<a name="layers-and-representational-capacity"></a>

## Why stack layers if two straight lines still give a straight line?

Let the first layer double its input and add 1. Let the second multiply by 3 and subtract 4. Together they compute 3(2x + 1) − 4 = 6x − 1. We could have written that with one layer. Insert a rectified linear unit (ReLU) between them, replacing every negative intermediate value with zero. For inputs below −0.5 the output is now fixed at −4. Above that point it follows 6x − 1. We just learned how to put a bend in a graph.

A linear layer applies an affine transformation $`h=Wx+b`$. Composing affine layers without nonlinearities is still an affine transformation, regardless of depth. Activations such as ReLU, sigmoid and tanh change the function family and gradient behavior. A network with sufficient capacity can approximate broad function classes under a theorem's assumptions, but that theorem does not promise a useful optimizer, a small dataset or good extrapolation.

## Loss and backpropagation

### One prediction, one update

Say a single input has value 2 and its target is 6. A model with one weight w predicts 2w. At w=1 the prediction is 2 and the squared error is 16. Increasing w a little moves the prediction toward 6 and makes that error smaller.

The derivative tells us how the loss changes near the current weight. Here the loss is (2w − 6)². Its derivative is 2 × (2w − 6) × 2, which is −16 at w=1. The last factor comes from how much the prediction changes for a small change in the weight. With learning rate 0.1, subtracting 0.1 times the derivative moves w to 2.6. The prediction becomes 5.2.

Why switch conventions below? Multiplying the loss by one half removes a factor of two from its derivative. Halving the learning rate has the same effect on this plain gradient step. In a larger model, each weight affects a sequence of intermediate values. Backpropagation applies the same rule for multiplying derivatives along that sequence, and adds contributions when multiple paths lead to the loss. The optimizer then uses those gradients to update the weights. In a training loop you can inspect whether the two operations happened separately.

Check the slope before trusting automatic differentiation (autograd). With w = 1.01 the squared loss is 15.8404. At 0.99 it is 16.1604. Their difference divided by 0.02 gives −16. This finite difference checks the derivative of the loss you actually chose. Classification cross entropy and metric-learning losses need their own checks.

A gradient check perturbs a parameter and compares the numerical change to the analytic derivative, using a small deterministic double-precision example where possible. Kinks, random dropout, state updates and a poor step size can invalidate a naive comparison. A detached tensor or non-differentiable path can quietly stop learning even though the loss still prints.

### Follow the gradient across two operations

Take one scalar input x = 2. First compute $`z=w\,x`$ with w = 3, then let the prediction be `z + b` with b = 0. A target of 4 gives an error of 2. Using half the squared error makes the derivative with respect to the prediction equal to that error. The derivative with respect to b is therefore 2, because a unit change in b changes the prediction by one unit. The derivative with respect to w is 4, because a unit change in w changes the prediction by two units.

Backpropagation applies the chain rule from the loss back through these operations. It tells each parameter how a small change would affect the loss with other values fixed. A gradient does not specify how far to move. The optimizer applies its own update rule and learning rate. In the single-weight code example below, b is held fixed so one step is easy to calculate.

<a name="start-with-a-case"></a>

## Following one weight through a training step

A small network is easier to inspect than a large one, so start with a single weight: prediction `w × x`. With x=2, w=3 and target=4, it predicts 6. The squared-error loss divided by two is 2.

### A gradient of 4 and a rate of 0.1 move the weight down by 0.4

Follow this particular weight through a plain gradient descent update. The target stays at 4 and the input stays at 2.

![Starting at weight 3, subtract 0.1 times the gradient 4 to get 2.6. The new prediction is 5.2 and half squared error is 0.72.](assets/weight-update.svg)

The gradient sets the direction. The learning rate sets how far to move. Recompute the prediction before comparing losses.

![One weight. No mystery gradients. x=2, w=3; Prediction=6; Loss=2; gradient=4](assets/dl-training-toy.svg)

The derivative with respect to w is `(prediction − target) × x`, which is 4 here. A learning rate of 0.1 changes w to 2.6, giving a prediction of 5.2 and a loss of 0.72. Every part of this update can be checked by hand.

```python
x, target, w = 2.0, 4.0, 3.0
prediction = w * x
gradient = (prediction - target) * x
w -= 0.1 * gradient
new_loss = 0.5 * (w * x - target) ** 2
print(round(w, 2), round(new_loss, 2))
```

This prints:

```text
2.6 0.72
```

A larger network applies the same chain rule through many operations. The practical difficulty is tracking the right values, shapes and state.

### Self-check

Now let the bias learn too. Start at w = 3 and b = 0 with prediction 2w + b, target 4 and half the squared error as loss. Update both parameters once at learning rate 0.1. What will the next prediction be?

- A. 5.2

- B. 5

- C. 4

<details>
<summary>Show answer and explanation</summary>

**B. 5**

The error is 2. A unit change in w moves the prediction twice as far as a unit change in b, so the gradients are 4 and 2. Compute both at the original parameters. The new weight is 2.6 and the new bias is −0.2. The prediction is 2 × 2.6 − 0.2 = 5 and the loss is 0.5. Got 5.2? That was the run with a frozen bias.

</details>

<a name="worked-dl-training"></a>

## For x = 1 and half-squared loss, a step of two reverses the error

Return to our opening example with input 1, target 3 and initial weight 0. This time use half the squared error, L = (w − 3)² / 2. Differentiating gives w − 3. Subtract a fraction η of that slope. Subtracting the target from both sides leaves a simpler recurrence for the error, e_next = (1 − η)e. Now we can predict the entire run from the multiplier.

![Error after one step · After two — η = 0.5 → -1.5, -0.75 / η = 1 → 0, 0 / η = 1.5 → 1.5, -0.75 / η = 2 → 3, -3 / η = 2.5 → 4.5, -6.75](assets/probe-training.svg)

At η = 1.5 the sign flips but the distance halves. At 2 the model alternates forever. Beyond 2 the distance grows.

Compare learning rates 1, 1.5 and 2 in the plot or the loop below. Which trajectory reaches zero without crossing it?

```python
rows = []
for rate in [0.5, 1, 1.5, 2, 2.5]:
    error = -3
    first = (1 - rate) * error
    rows.append((first, (1 - rate) * first))
assert rows[3] == (3, -3)
print(rows)
```

At 1 the first step lands exactly on 3 because the error multiplier is zero. The stability test is |1 − η| < 1. If the loss is ten times steeper, replace η by 10η. Even a rate of 0.5 now diverges. In a network, directions can have very different curvature, so a stable step in one direction may ruin another.

<a name="optimization-and-regularization"></a>

## How learning rate, noise and regularization change a training run

Two runs both saw 120 examples once, one **epoch**. Did they make the same number of updates? Minibatch stochastic gradient descent (SGD) estimates the gradient on a small group of examples and takes a step. Batches of 10 give 12 updates. Batches of 30 give only four, each usually less noisy and more memory hungry.

Momentum carries part of the last update forward. Adam tracks running averages of gradients and squared gradients to adjust the step for each parameter. A learning rate schedule changes the rate over time. If it halves the rate after six updates, only the first run reaches that change in one epoch.

### If the examples give no gradient, can a weight still move?

Give a weight of 2 a penalty of λw²/2 with λ = 0.1. Its slope is λw = 0.2. Even with zero gradient from the examples, a plain descent step at rate 0.1 takes it to 1.98. This is **L2 regularization**. On plain gradient descent, multiplying the old weight by 0.99 before subtracting the data update gives the same answer.

Adam rescales gradients using their history, so putting that penalty inside its gradient calculation changes the rescaling too. AdamW applies shrinkage separately. This is why copying the same coefficient between optimizers can change a run.

Two other ways to discourage memorization change what the network sees. **Dropout** randomly zeros some activations during training. A common version doubles survivors when half are dropped, keeping their expected contribution unchanged. Evaluation then uses every activation without doubling. **Augmentation** changes the examples. Flip a car picture and it still shows a car. Flip a license plate and you may have just assigned ordinary text to its mirror image.

## Initialization, activations and normalization

Imagine a signal shrinking by half at each layer. After ten layers, only 1/1,024 remains. Double it instead and it grows by a factor of 1,024. Initializing weights according to how many inputs a unit combines helps keep the scale of activations and gradients manageable. Check the distributions in a real batch. A sigmoid near either extreme barely changes when you nudge its input. A ReLU that sees only negative values gives no gradient through that unit.

### Can the other images in a batch change this car’s score?

In training mode, BatchNorm usually subtracts a mean and divides by a spread estimated across examples, and for images across spatial locations per channel. Put a value of 5 beside a 3 and it sits above the mean. Put it beside a 7 and it sits below. Even its sign can change. With a tiny batch those estimates can jump around.

In evaluation mode, a typical BatchNorm layer uses stored running statistics. Check whether they still fit the new camera. LayerNorm often works across the features of one token instead. Its calculation uses that token’s values in both modes, so exchanging a different image in the batch cannot change those statistics.

## A training loop you can defend

Try to memorize four correctly labeled crops. Keep the inputs fixed and turn off random transformations. If this fails, a million more crops will make the problem much harder to see.

```python
import torch

x = torch.tensor([[1.], [2.], [3.], [4.]])
y = 2 * x
model = torch.nn.Linear(1, 1, bias=False)
with torch.no_grad():
    model.weight.fill_(1.)
optimizer = torch.optim.SGD(model.parameters(), lr=0.05)
model.train()
for step in range(4):
    optimizer.zero_grad()
    loss = (model(x) - y).square().mean()
    loss.backward()
    optimizer.step()
    print(step, round(loss.item(), 4), round(model.weight.item(), 4))
```

This smaller rehearsal replaces the crops with four numbers. The printout has a trap. Does the first loss belong to the first printed weight?

```text
0 7.5 1.75
1 0.4688 1.9375
2 0.0293 1.9844
3 0.0018 1.9961
```

<details>
<summary>Which weight produced the loss of 7.5?</summary>

The starting weight of 1. The mean of 1², 2², 3² and 4² is 7.5. The gradient is −15. The optimizer adds 0.75 to the weight, but the stored loss still describes the old prediction. The next line shows the loss for 1.75.

</details>

On real data, load a batch and put inputs, targets and model on compatible devices. The optimizer clears old gradients, the forward pass produces a loss, backward adds gradients and the step updates the weights. To accumulate across smaller batches, clear once before the group and step once after it. Weight each batch’s mean by its fraction of the examples if you want the group mean.

When testing, call `model.eval()` for dropout and normalization behavior. Use `torch.no_grad()` or `torch.inference_mode()` to avoid building the gradient record. Try omitting the first call. A model with dropout can still change its predictions across identical inputs, even with gradient recording off.

If four crops fail, compare the label under each image to the tensor passed to the loss. Then inspect one intended weight immediately before and after a step. If the four succeed, compare training and validation curves on independent scenes. A network can memorize four wrong labels too.

When a failure appears only under mixed precision, replay one batch at full precision. Smaller number formats can speed up calculations but tiny gradients can round to zero. Gradient scaling enlarges them during backward and reverses the scaling before the update. Record versions, seeds and any nondeterministic operations so a teammate knows how closely a repeat should agree.

## Checkpoint and operational evidence

Imagine yesterday’s run labels the two output coordinates [car, truck]. A teammate loads the same weights with [truck, car]. Both programs print [0.97, 0.03]. They disagree about the vehicle. Save the class order, preprocessing, model construction settings and weights together. Your inference-only notebook should reconstruct the complete path, including postprocessing, without importing project internals.

### What should happen after a restart?

Keep a small input whose preprocessing and prediction you can reproduce. Run it in evaluation mode before saving a checkpoint. Then load the checkpoint in a fresh process and run the same path. Matching the expected result checks more than reading a file successfully. It also checks that the model configuration and preprocessing were reconstructed and that the consumer actually uses the restored weights.

Use a separate new input to exercise the intended interface. If continuing training is part of the experiment, optimizer state and schedule may matter as well. An inference checkpoint and a resume checkpoint answer different questions. Record which behaviour you verified.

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

Suppose a new classification layer shows a nonzero gradient and its weights never change. Before increasing the learning rate, check whether the optimizer still points to the discarded layer. In PyTorch, test `any(p is head.weight for group in optimizer.param_groups for p in group["params"])` for the current layer named `head`. If it returns false, the optimizer cannot update this parameter. Adding the replacement parameters and rerunning one fixed batch tests that explanation.

## Softmax derivatives and label conventions

Two classes, car and truck, get raw scores (0, ln 3). Softmax exponentiates each score and divides by their sum. That gives (1, 3)/4 = (0.25, 0.75). If the picture shows a car, the one-hot target y is (1, 0). Cross entropy charges −ln 0.25. Which score should increase?

Write the probabilities as s and raw scores as z. Raising one score changes both probabilities through the shared denominator. Their table of derivatives, the Jacobian, has entries `ds_i/dz_j = s_i(delta_ij − s_j)`, with delta equal to 1 when the indices match and 0 otherwise. For the car probability that row is (0.1875, −0.1875). The slope of −ln p is −1/p, here −4. Multiplying gives the loss gradient (−0.75, 0.75), exactly `s − y`. Subtracting it times a positive rate raises the car score and lowers the truck score.

Subtracting the maximum logit before exponentiating preserves probabilities and improves numerical stability. Use softmax for mutually exclusive alternatives. For independent binary labels, use a sigmoid per label. Verify that class order survives export and checkpoint loading.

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

<!-- trainee-navigation -->
[← Previous — Deep Learning course videos and reading](deep.md) · [Next → — CNNs, receptive fields and efficient architecture families](dl-cnns.md)
<!-- /trainee-navigation -->
