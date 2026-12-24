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

- [Two linear layers collapse into one. ReLU lets the line bend](#layers-and-representational-capacity)

- [A linear weight’s gradient is the incoming error signal times its input](#loss-and-backpropagation)

- [The same updated weight can hide opposite gradients](#start-with-a-case)

- [Bigger batches mean fewer updates per epoch](#optimization-and-regularization)

- [Activation scale can shrink or explode with depth](#initialization-activations-and-normalization)

- [Fit a tiny fixed batch before training on the whole dataset](#a-training-loop-you-can-defend)

- [Reload the checkpoint in a fresh process and compare predictions](#checkpoint-and-operational-evidence)

- [A head can receive gradients while the optimizer updates different weights](#turning-a-training-failure-into-a-specific-question)

- [For softmax cross-entropy the logit gradient is prediction minus target](#softmax-derivatives-and-label-conventions)

</details>

<a name="layers-and-representational-capacity"></a>

## Two linear layers collapse into one. ReLU lets the line bend

We own one number, w. A sensor reading of 3 should become 8. With w = 2 the model returns 6. Before giving this task to a GPU, ask what one update should do.

![Two opposite rectifiers add to an absolute value function. A straight line cannot turn this corner.](assets/atlas/16-0.svg)

A single unit multiplies each input by a weight, adds the products and adds a bias. Stack three units reading four inputs and you have a matrix with three rows and four columns. In $h=Wx+b$ each row produces one output. That’s twelve weights and three biases.

Put two such layers together. Distributing the multiplication gives a new matrix W₂W₁ and a new bias W₂b₁ + b₂. We paid for depth and bought another straight line. Insert ReLU, which replaces negative values with zero. Two units can now compute ReLU(x) + ReLU(−x) = abs(x). One handles the positive half and the other handles the negative half. Their sum bends at zero.

<a name="loss-and-backpropagation"></a>

## A linear weight’s gradient is the incoming error signal times its input

The prediction is too small by two. Choose half the squared error so its derivative with respect to the prediction is simply the residual. At six the loss is two and its derivative is −2. Why should a unit change in w matter three times as much? Because $z=w\,x$ and x is three.

![The tangent at weight 2 has slope −6. A step of 0.6 lands just short of the minimum at 8/3.](assets/worked/dl-training-0.svg)

The tangent at weight 2 has slope −6. A step of 0.6 lands just short of the minimum at 8/3.

Multiply the two local rates. The gradient is −6. Gradient descent subtracts the learning rate times the gradient, so a rate of 0.1 moves w from 2 to 2.6. The next prediction is 7.8 and the loss is 0.02. At a rate of 1 the new weight would be 8, the prediction 24 and the loss 128. A correct direction still needs a sensible step.

Try checking the slope without differentiating anything. Nudge the same weight both ways and divide the loss difference by the distance between the two trials.

```python
def loss(w):
    return (3*w-8)**2 / 2

w, eps = 2.0, 1e-5
slope = (loss(w+eps) - loss(w-eps)) / (2*eps)
print(round(slope, 3))
for rate in [0.1, 1]:
    print(rate, round(loss(w-rate*slope), 3))
```

```text
-6.0
0.1 0.02
1 128.0
```

A large nudge can average over a bend. A very small one can disappear into rounding. Fix random choices and avoid corners when checking a derivative. Backpropagation automates the chain rule across the network, adding contributions from every branch that uses a value. Detaching one branch cuts its contribution even if its output still changes the displayed loss.

<a name="start-with-a-case"></a>

## The same updated weight can hide opposite gradients

The animation uses the original target of eight and a smaller learning rate. Follow the vertical gap as the line turns.

![Try a smaller step size of 0.05. The prediction approaches 8 more slowly. The orange segment shows the remaining error.](assets/gradient.gif)

Try a smaller step size of 0.05. The prediction approaches 8 more slowly. The orange segment shows the remaining error.

Now reverse the mistake. In this second problem x = 2, the target is four and w starts at three. The model still predicts six, but the derivative changes sign. Calculate the update before running it.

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

This time 2.6 came from above. The residual after the step is 1.2, so the new loss is 0.72. Same final weight, different inputs, different loss. Saving just the last weight loses most of the story.

![One weight. No mystery gradients. x=2, w=3; Prediction=6; Loss=2; gradient=4](assets/dl-training-toy.svg)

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

<a name="optimization-and-regularization"></a>

## Bigger batches mean fewer updates per epoch

A minibatch gives several opinions about the next step. Average their gradients for stochastic gradient descent. At a fixed number of epochs a larger batch usually means fewer steps. Compare training runs by updates and examples seen as well as epochs.

| 1,024 images | Batch size | Steps / epoch |
| --- | --- | --- |
| Small batch | 16 | 64 |
| Large batch | 128 | 8 |

Momentum carries part of the earlier direction into the next update. Adam also tracks squared gradients, corrects its estimates near the start and scales coordinates separately. Adding an L2 penalty contributes a gradient proportional to the weights. Under basic SGD that behaves like shrinkage. Adaptive scaling changes the equivalence, which is why AdamW applies weight decay separately.

Dropout temporarily removes some activations during training and scales those retained. Choose the learning rate schedule and stopping point on held-out data. Repeated choices based on the test curve quietly turn it into validation.

<a name="initialization-activations-and-normalization"></a>

## Activation scale can shrink or explode with depth

Suppose each of n inputs has unit variance and the weights are independent and centred. The sum has variance roughly n times the weight variance. Repeat that multiplication across many layers and the scale can explode or vanish. A symmetric input to ReLU loses roughly half its second moment. He initialization compensates with weight variance near 2/n. Xavier initialization balances the input and output widths for near-linear layers.

![Starting from unit variance, three halvings give one eighth. Three doublings give eight.](assets/atlas/16-4.svg)

Look at one batch. Are most ReLUs always zero? Are sigmoids pushed into a flat region? Those units may receive tiny gradients. BatchNorm usually estimates per-channel statistics over examples and spatial positions and uses running estimates at evaluation. LayerNorm computes statistics over configured features within the example. Compare a crop alone and in a mixed batch. Dependence on its neighbours at evaluation is a clue to inspect mode and normalization.

<a name="a-training-loop-you-can-defend"></a>

## Fit a tiny fixed batch before training on the whole dataset

Pick two labelled images and overlay the transformed targets. Confirm axis order, numeric ranges, device and dtype. Single-class cross-entropy usually expects raw class scores and integer indices. Binary cross-entropy with logits expects compatible floating targets. Exclude ignored pixels from both the sum and the denominator.

| Two fixed images | What to inspect |
| --- | --- |
| Loss stays flat | labels and gradients |
| Training loss falls | fresh examples |

Clear old gradients, predict, compute loss, propagate derivatives and step the optimizer. Inspect one actual parameter before and after. Gradients accumulate. For four equal microbatches divide each mean by four before one shared step. Unequal valid target counts require corresponding weights. Batch statistics may still differ from a single big batch.

Disable augmentation and fit a tiny clean subset. If even that fails, find the broken link before collecting more data. Evaluate with the intended model mode and a separate no-gradient context. Save only detached values needed for reports so the report doesn’t keep every computation graph alive.

<a name="checkpoint-and-operational-evidence"></a>

## Reload the checkpoint in a fresh process and compare predictions

Save the selected architecture, weights, class order, preprocessing, selection rule and data version. Recreate the model in a fresh process. Inspect missing and unexpected keys. A partly restored head can still produce a very plausible vector of nonsense.

| Same crop | Class 0 | Class 1 |
| --- | --- | --- |
| Before export | car | bus |
| Wrong reload | bus | car |

Run a reference crop and compare within an appropriate tolerance. Then change the crop to catch accidental reuse of cached results. For a training restart restore optimizer moments, schedule position, training step, random state and precision scaler when used. A fresh optimizer can change the next step while the loaded prediction still agrees.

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

<a name="turning-a-training-failure-into-a-specific-question"></a>

## A head can receive gradients while the optimizer updates different weights

The new head has gradients, the loss falls, and its weights never move. How? Perhaps the optimizer was constructed before you replaced the head. It still owns the old parameters. A trainable backbone can reduce the loss on its own. Check object identity and parameter deltas.

| Parameter | Gradient | In optimizer? |
| --- | --- | --- |
| Old head | none | yes |
| New head | present | no |

If the tiny set fits but the service fails, compare the actual tensors and evaluation mode on one image. If the service matches locally but fails on new sites, move the investigation to the split. Each probe rules out a different explanation.

<a name="softmax-derivatives-and-label-conventions"></a>

## For softmax cross-entropy the logit gradient is prediction minus target

For scores z, define sᵢ = exp(zᵢ)/Σⱼ exp(zⱼ). Change score k. Its own numerator grows, and every class shares the changing denominator. The quotient rule gives ∂sᵢ/∂zₖ = sᵢ(δᵢₖ − sₖ), where δ is one for equal indices and zero otherwise.

| Class | First | Second |
| --- | --- | --- |
| Probability | 0.2 | 0.8 |
| Target | 1 | 0 |
| Gradient | −0.8 | +0.8 |

For targets y summing to one, expand cross-entropy into log Σⱼ exp(zⱼ) − Σᵢ yᵢzᵢ. Differentiate. The first term contributes sₖ and the second subtracts yₖ. With probabilities [0.2, 0.8] and the first class correct, the logit gradients are [−0.8, 0.8]. They sum to zero. Raising all logits together changes no probability.

When several labels may coexist, that shared probability budget is the wrong contract. Use independent binary losses and check how missing targets enter the reduction.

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
