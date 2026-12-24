# Learning paradigms, probability, estimation and linear models

<!-- trainee-navigation -->
[← Previous — Machine Learning course videos and reading](ml.md) · [Next → — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## What would you pay for another ten square metres?

![Three apartments sit on a straight line at area and rent pairs (40, 3), (60, 4), (80, 5). The rent at area 70 is missing.](assets/openings/ml-foundations.svg)

Area is in square metres. Rent is in thousands per month. A fourth listing has no price yet.

<details>
<summary>Check your prediction</summary>

The two observed increases are identical. If the pattern holds between listings, ten extra square metres add half a thousand. Now try pricing a balcony with the same rule. Which assumption just became uncomfortable?

</details>

<details>
<summary>Jump to a concept</summary>

- [Five ways to get a learning signal](#five-ways-to-get-a-learning-signal)

- [Fit a line to apartment prices](#fit-a-line-to-apartment-prices)

- [What assumptions make a loss reasonable?](#what-assumptions-make-a-loss-reasonable)

- [From a numerical prediction to a class decision](#from-a-numerical-prediction-to-a-class-decision)

- [Decide what a new example is similar to](#decide-what-a-new-example-is-similar-to)

- [Carry the same questions into tracklet motion](#carry-the-same-questions-into-tracklet-motion)

</details>

## Five ways to get a learning signal

Three apartments measure 40, 60 and 80 square metres. Their monthly rents are 3, 4 and 5 thousand. Sketch the points. What would you offer for 70 square metres? What extra assumption did you just make?

With rents attached, you can learn from examples with known answers. That’s supervised learning. Without rents you can group similar homes. With a few rents and many listings you can combine both. Hiding a field creates a self-supervised task. Choosing offers and receiving rewards introduces reinforcement learning.

Start with one table of listings. With rent as the target, prediction is regression. Turn it into “above budget?” and you have classification. Hide the rent column and cluster listings by location and area. A cluster describes regularity in the supplied features. Its meaning needs independent inspection.

Hide one known field from each row and train a model to recover it. That creates a supervised-style loss without commissioning labels. Masked language modelling does this with tokens. A causal language model instead predicts the next token from a prefix. For an image, hiding patches forces the model to use visible context.

With a handful of trustworthy labels, you might train a teacher and let it supply targets on the remaining rows. If every labelled home is downtown, confident guesses about suburbs can reinforce a mistake. Evaluate on independently labelled suburbs.

Now imagine choosing a bid. The bid changes which outcomes you observe. A policy must trade learning from unfamiliar actions against taking the action with the highest estimated return. Historical sales alone rarely tell you what would have happened under a different bid.

| Learning setup | Where the feedback comes from | Example result |
| --- | --- | --- |
| Supervised | Observed targets attached to examples | Estimate a selling price or classify a labelled type of email |
| Unsupervised | Structure in observations without task labels | Identify network sessions worth investigating |
| Self-supervised | Targets derived from the input data itself | Predict a next token from existing text |
| Semi-supervised | A mix of labelled and unlabelled examples | Train a spam classifier with reviewed messages and selected pseudo-labels |
| Reinforcement learning | Rewards from actions and their consequences | Choose movements that help a robot reach a charger |

[Self-supervision and embeddings](dl-self-supervision.md)

### Self-check

A model learns to predict each next token from prefixes in existing text. Where do its targets come from?

- A. The next tokens already present in the text

- B. Rewards after taking actions

- C. Human labels of document topics

- D. Clusters of unrelated documents

<details>
<summary>Show answer and explanation</summary>

**A. The next tokens already present in the text**

The text supplies both prefix and target. That derived prediction task is self-supervised.

</details>

## Fit a line to apartment prices

Each extra 20 square metres adds one thousand in this sample. The slope is 1/20 and the intercept is 3 − 40/20 = 1. Our fitted rule ŷ = 1 + x/20 predicts 4.5. Extending it to a zero-size home illustrates the risk of extrapolation.

### Measure a bad fit

Write area as a and price as y. In $\hat y=w\,a+b$ the slope has units of price per unit area. Try three residuals 0, 40 and 80. Their mean squared error is $\frac{0^2+40^2+80^2}{3}\approx2666.7$ in squared price units. The largest miss supplies four fifths of the total. Least squares chooses the coefficients that minimize this average.

Add floor and location features. The rule becomes $\hat y=w^\top x+b$, a dot product plus an intercept. In matrix form the optimum makes residuals perpendicular to every feature column. If two columns are identical, many weight pairs give the same predictions. A least-squares solver using a factorization avoids explicitly inverting a singular matrix.

One option is QR factorization. Write the design matrix as QR, with orthonormal columns in Q and an upper triangular R. In the full-rank case solve Rw = Qᵀy by back substitution. Singular value decomposition (SVD) exposes nearly redundant directions through small singular values. Dividing by those small values can magnify noise. Regularization trades some fitting accuracy for stability.

### Take one gradient step

For one scalar input 2 and target 4, start at weight 3 and zero intercept. The prediction is 6. With half squared loss the derivative is $(\hat y-y)\times2=4$. Subtract a tenth of that derivative and the weight becomes $3-0.1\times4=2.6$. Average the per-example gradients to update from a batch.

### Fit a curve and control its flexibility

The curve $\hat y=b+w_1a+w_2a^2$ is linear in its unknown coefficients. Add powers until the training points fit and you may see wild behaviour between them. L2 penalizes squared weights and tends to distribute influence across correlated features. L1 penalizes absolute values and can set weights exactly to zero. Standardize on the training set first so a change of units does not quietly change the penalty.

| Floor area in m² | Observed selling price |
| --- | --- |
| 50 | 1,000 |
| 70 | 1,400 |
| 90 | 1,800 |

![Three apartment sales lie on the blue fitted line. The orange candidate line predicts prices 40 and 80 thousand shekels below the 70 and 90 square metre sales.](assets/ml-apartment-fit.svg)
![The line through the endpoints misses the middle point. A curve using the squared feature passes through all three points.](assets/ml-foundations-toy.svg)

### Self-check

A model is b + w₁x + w₂x². Why can it be fitted by linear least squares?

- A. Its computed columns x and x² enter linearly in the unknown weights

- B. Squaring the feature removes the residuals

- C. Its graph is always a straight line in x

- D. The coefficient w₂ is fixed by the input

<details>
<summary>Show answer and explanation</summary>

**A. Its computed columns x and x² enter linearly in the unknown weights**

Once x² is computed, the coefficients multiply fixed feature columns. The fit is linear in those coefficients even though the prediction curves as x varies.

</details>

## What assumptions make a loss reasonable?

A residual is observed rent minus predicted rent. Squaring residuals makes a miss of four cost as much as sixteen misses of one. Independent Gaussian errors of equal variance lead to this same fitting rule when you maximize the probability density assigned to the observations.

Ask how rents vary among apartments of a given area. That distribution is $P(y\mid x)$. Reversing the condition gives $P(x\mid y)$, the distribution of areas among apartments with a given rent. Bayes’ rule connects them through the marginal frequencies. A rare class can remain unlikely even when it explains a measurement well.

Under independent Gaussian errors with fixed variance, multiplying densities gives the likelihood of the observed sample as a function of the parameters. Taking its negative logarithm leaves a constant plus the sum of squared residuals divided by twice the variance. A Laplace error model gives absolute residuals instead.

Maximum likelihood uses the observations. Maximum a posteriori estimation also includes a prior on the parameters. A zero-centred Gaussian weight prior contributes a quadratic penalty. Across repeated samples an estimator may have systematic bias or high variability. Simulate several fresh samples before treating one fitted slope as precise.

[Bias, variance and validation](ml-bias-validation.md)

## From a numerical prediction to a class decision

Suppose the question becomes whether a tenant will accept. Logistic regression maps a linear score z to p = 1/(1 + exp(−z)). At z = 0 the probability is one half. The cost of a missed deal helps determine where to act.

Logistic regression assumes the log odds log(p/(1 − p)) are a linear score. A one-unit increase in that score multiplies the odds by e. With a Bernoulli target, a positive example contributes −log p to the loss, and a negative contributes −log(1 − p). A confident mistake therefore costs much more than a hesitant one.

If a missed positive costs nine times as much as a false alarm, compare 9p for silence with 1 − p for an alert. With calibrated probabilities and those costs alone, alert above 0.1. For mutually exclusive categories use softmax over all scores. For independent tags, each tag can have its own sigmoid and cost threshold.

[Decision boundaries playground](../playgrounds/decision-boundaries.html)

## Decide what a new example is similar to

A nearest-neighbour model borrows answers from similar listings. Measuring price in individual units and area in square metres can make price dominate a distance. Choose features available at prediction time and fit scaling on training examples.

In a unit square, a centred box covering half the area needs side length √0.5. In twenty dimensions it needs side length 0.5^(1/20), about 0.966. Under a uniform distribution you must reach almost across each axis to collect half the observations. Local averages can therefore become surprisingly global. Remove irrelevant coordinates or learn a representation whose distances reflect the task.

[Nearest neighbours, probabilistic classifiers and SVMs](ml-generative-neighbors.md)

## Carry the same questions into tracklet motion

Now replace an apartment with a short sequence of positions, a tracklet. Estimate speed from distance divided by elapsed time. To learn whether it shows a moving vehicle, collect labels and test on unseen camera sessions. A speed in pixels per frame can identify the camera itself.

For positions 10, 16 and 28 pixels at times 0, 1 and 3 seconds, both intervals imply six pixels per second. Averaging the displacements as though frames were evenly spaced gives nine pixels per observation, a different quantity. Record gaps and time units. A moving camera adds apparent velocity. Compare against fixed landmarks and hold out whole recordings when testing transfer.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://cs.stanford.edu/people/karpathy/convnetjs/demo/classify2d.html](http://cs.stanford.edu/people/karpathy/convnetjs/demo/classify2d.html)

- [http://cs229.stanford.edu/notes2019fall/cs229-notes1.pdf](http://cs229.stanford.edu/notes2019fall/cs229-notes1.pdf)

- [http://deeplearning.stanford.edu/tutorial/](http://deeplearning.stanford.edu/tutorial/)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-2.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-2.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-3.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-3.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-5.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-5.pdf)

- [https://bjlkeng.github.io/posts/probabilistic-interpretation-of-regularization/](https://bjlkeng.github.io/posts/probabilistic-interpretation-of-regularization/)

- [https://cs231n.github.io/classification/](https://cs231n.github.io/classification/)

- [https://cs231n.github.io/linear-classify/](https://cs231n.github.io/linear-classify/)

- [https://cs231n.stanford.edu/slides/2025/lecture_2.pdf](https://cs231n.stanford.edu/slides/2025/lecture_2.pdf)

- [https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent-exercise](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent-exercise)

- [https://developers.google.com/machine-learning/crash-course/linear-regression/quiz](https://developers.google.com/machine-learning/crash-course/linear-regression/quiz)

- [https://developers.google.com/machine-learning/intro-to-ml/what-is-ml](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml)

- [https://drive.google.com/file/d/13_HENQfNwAG1dOlZHsy4De7wJbm9vNYx/view](https://drive.google.com/file/d/13_HENQfNwAG1dOlZHsy4De7wJbm9vNYx/view)

- [https://medium.com/datadriveninvestor/l1-l2-regularization-7f1b4fe948f2](https://medium.com/datadriveninvestor/l1-l2-regularization-7f1b4fe948f2)

- [https://see.stanford.edu/materials/aimlcs229/cs229-notes5.pdf](https://see.stanford.edu/materials/aimlcs229/cs229-notes5.pdf)

- [https://www.cs.cmu.edu/~hn1/documents/machine-learning/notes.pdf](https://www.cs.cmu.edu/~hn1/documents/machine-learning/notes.pdf)

- [https://www.geeksforgeeks.org/machine-learning/curse-of-dimensionality-in-machine-learning/](https://www.geeksforgeeks.org/machine-learning/curse-of-dimensionality-in-machine-learning/)

- [https://www.geeksforgeeks.org/machine-learning/difference-between-supervised-and-unsupervised-learning/](https://www.geeksforgeeks.org/machine-learning/difference-between-supervised-and-unsupervised-learning/)

- [https://www.ibm.com/think/topics/machine-learning-types](https://www.ibm.com/think/topics/machine-learning-types)

</details>

**Try it yourself**

An 80 m² listing actually costs 7 thousand. What is its squared error under the original line?

<details>
<summary>Check my reasoning</summary>

The prediction is 5, the residual is 2 and the squared error is 4 in squared thousands.

</details>

<!-- trainee-navigation -->
[← Previous — Machine Learning course videos and reading](ml.md) · [Next → — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md)
<!-- /trainee-navigation -->
