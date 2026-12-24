# Naive Bayes, Gaussian discriminants, KNN and kernels

<!-- trainee-navigation -->
[← Previous — Classification, detection, regression, ranking and selective prediction](ml-metrics.md) · [Next → — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## How much should one fast movement count?

A short track moves four pixels per frame. Is it a pedestrian or a vehicle? Build three answers from the same labelled tracks and notice where they disagree.

For a refresher on features and targets, see [ML foundations](ml-foundations.md).

<details>
<summary>Jump to a concept</summary>

- [Modeling a class versus modeling its boundary](#modeling-a-class-versus-modeling-its-boundary)

- [Gaussian discriminant analysis](#gaussian-discriminant-analysis)

- [Naive Bayes](#naive-bayes)

- [K-nearest neighbors](#k-nearest-neighbors)

- [Kernel regression and the kernel trick](#kernel-regression-and-the-kernel-trick)

- [Support vector machines](#support-vector-machines)

- [Comparing models on the same motion task](#comparing-models-on-the-same-motion-task)

</details>

## Modeling a class versus modeling its boundary

A generative classifier asks how often each class occurs and how likely that speed is within each class. Multiply prior by likelihood and normalize across classes. A discriminative classifier learns the boundary or conditional probabilities directly.

Let C mean car and x be measured speed. To classify, compare P(C)p(x given C) with P(pedestrian)p(x given pedestrian). The shared denominator cancels for the decision. To report a probability, divide by the sum of both terms. A generative model also lets you simulate a speed conditional on a class. Logistic regression estimates the conditional class probability directly and leaves the distribution of speeds unspecified.

## Gaussian discriminant analysis

Fit a bell curve to each class. With equal spreads and equal priors the midpoint between means is the boundary in one dimension. A broader class can explain extreme values on either side. In several dimensions shared covariance gives a linear boundary, separate covariances allow quadratic ones.

Imagine pedestrian and car speeds with means 2 and 6 and common standard deviation 1. At speed 4 both densities match, so the priors decide. At speed 5 the squared distances are 9 and 1. The log likelihood advantage for the car is (9 − 1)/2 = 4. A sufficiently strong prior can still reverse that decision.

In several dimensions, covariance tells you how to scale differences and account for correlations. Linear discriminant analysis uses one shared covariance, so the quadratic term in x cancels when you compare classes. Quadratic discriminant analysis fits a covariance per class. With few observations, those extra parameters may require shrinkage toward a diagonal matrix.

## Naive Bayes

Naive Bayes multiplies feature likelihoods within each class. It assumes conditional independence. A speed and a colour might provide different clues even when both are associated with vehicles.

The assumption $P(x\mid y)=\prod_jP(x_j\mid y)$ concerns features after the class is known. Two words can frequently appear together overall simply because both occur in spam. Check whether their association persists within spam and within ordinary messages. To avoid numerical underflow, compare $\log P(y)+\sum_j\log P(x_j\mid y)$. To recover probabilities, subtract the largest score, exponentiate and normalize.

For word counts, one unseen word could make a whole message impossible under the fitted model. Add a small count to each vocabulary item before normalizing. For a continuous feature, a Gaussian likelihood per class is one possible replacement for the count table.

<a name="start-with-a-case"></a>

## What happens when the same evidence appears twice

Suppose speed favours a vehicle by a likelihood ratio of three. Adding the same speed in another unit can make a naive model multiply by three again. Its odds jump ninefold from one measurement.

Take prior odds of 1 to 3 and one measurement with likelihood ratio 3. The correct updated odds are 1 to 1. Count that same measurement a second time and the reported odds become 3 to 1, or 75%. The decision boundary may barely change while confidence becomes misleading. Compare calibration before and after removing redundant inputs.

![Copy a feature. Double the confidence? Original evidence; Duplicated feature; Overconfident score](assets/ml-generative-neighbors-toy.svg)

### Self-check

An input column is copied exactly into a second column. Why might Naive Bayes become more confident?

- A. The model automatically drops both columns

- B. The class prior is always doubled

- C. The two columns create new labelled examples

- D. It can count the same likelihood contribution twice

<details>
<summary>Show answer and explanation</summary>

**D. It can count the same likelihood contribution twice**

The conditional-independence assumption makes the likelihood factor across features. Duplicate columns violate the intended interpretation of separate evidence.

</details>

## K-nearest neighbors

K-nearest neighbours takes a local vote. If three of five neighbours are cars, the vote favours a car. Scale each feature using training statistics and inspect which examples became close.

Put labelled samples at 1 and 2 for pedestrians and at 5, 8 and 9 for cars. For a query at 4 the closest neighbour votes car. Among the nearest three, two vote pedestrian. Small K follows local fluctuations. Larger K smooths them and can drown out a rare class.

An exact scan computes roughly N times D coordinate comparisons for N examples of dimension D. Trees can prune the search in low dimensions. When most points have similar distances, pruning becomes difficult. Fit feature scaling inside the training fold, choose K on validation data and define how to break ties.

## Kernel regression and the kernel trick

Kernel regression makes the vote gradual. Weight each observation by similarity and divide the weighted sum by total weight. The kernel trick lets some algorithms compute inner products in a richer feature space without explicitly constructing its coordinates.

Give neighbouring observations weights 3 and 1 and targets 10 and 18. The normalized estimate is (30 + 18)/4 = 12. A Gaussian kernel assigns weights that decay with squared distance. A small bandwidth makes one observation dominate, while a large bandwidth draws predictions toward the global average.

The kernel trick uses a different property. A positive semidefinite kernel acts as an inner product between transformed examples. An algorithm expressed through inner products can work with that transformation without ever listing its coordinates.

## Support vector machines

A support vector machine places a boundary with a wide gap to nearby examples. The examples that constrain the solution are support vectors. Larger C makes margin violations more expensive relative to keeping the boundary simple.

### Measure distance to a boundary

A linear score $f(x)=w^\top x+b$ changes sign at the decision boundary. Divide its absolute value by the length of w to get perpendicular distance. Rescaling both w and b by the same positive constant changes every score but leaves the boundary fixed. Set the closest correctly separated examples to signed score one. The resulting margin on each side is 1/‖w‖.

With negative examples at 1 and 2 and positives at 6 and 9, any threshold between 2 and 6 separates them. The midpoint 4 maximizes the smaller gap. The points at 2 and 6 constrain the solution. Moving the point at 9 farther away changes nothing.

### Allowing mistakes

The hard-margin problem minimizes $\frac12\lVert w\rVert^2$ while requiring each signed score to reach one. Overlapping classes need a compromise. For labels −1 and +1 the soft-margin objective is $\frac12\lVert w\rVert^2+C\sum_i\max(0,1-y_i f(x_i))$. The hinge term charges zero at signed score 1.2, half a unit at 0.5 and two units at −1. Increasing C makes these violations more expensive.

### Separate concentric rings

For points arranged in concentric rings, add the feature $x_1^2+x_2^2$. A threshold on it draws a circle in the original coordinates. The radial basis kernel $\exp(-\gamma\lVert x-z\rVert^2)$ compares points without committing to one centre. Large gamma makes influence decay over short distances. Tune C and gamma together with scaling fitted on training data.

A dense kernel matrix has N² entries. For 50,000 examples, float64 storage alone would take about 20 GB if fully materialized. Prediction cost also depends on how many support vectors remain. Benchmark a linear model before committing to the nonlinear one.

For a linear SVM, store the resulting weight vector and intercept. A nonlinear kernel SVM typically needs the support vectors and their coefficients at inference. Count those vectors and measure latency on an unfamiliar camera as part of the comparison.

![On the feature axis, negative points at 0 and 1 and positive points at 3 and 4 surround a boundary at 2. The support vectors at 1 and 3 bound a margin strip two units wide.](assets/ml-svm-margin.svg)

| Signed score | Hinge loss | What the model did |
| --- | --- | --- |
| 1.4 | 0 | Correct side and beyond the margin |
| 0.6 | 0.4 | Correct side but inside the margin |
| −0.5 | 1.5 | Wrong side of the boundary |

### Self-check

In the usual soft-margin objective with a fixed weight penalty, what changes when C increases?

- A. The RBF length scale is fixed by C

- B. The model outputs calibrated probabilities

- C. Violations become more expensive relative to the weight penalty

- D. Violations become cheaper

<details>
<summary>Show answer and explanation</summary>

**C. Violations become more expensive relative to the weight penalty**

C multiplies the training violation cost. Larger values put more emphasis on satisfying the margin constraints on the training set.

</details>

## Comparing models on the same motion task

Evaluate all three approaches on the same unseen cameras. Save a disagreement and inspect its neighbours, class likelihoods and distance from the separating boundary.

Train the candidates on the same motion features and the same recording groups. Save the nearest labelled tracks, per-class likelihoods and signed margin for one disagreement. A speed far outside both class distributions may still get a decisive relative score. Test unusual inputs separately and decide when to defer to a reviewer.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://cs229.stanford.edu/notes/cs229-notes3.pdf](http://cs229.stanford.edu/notes/cs229-notes3.pdf)

- [http://cs229.stanford.edu/notes2019fall/cs229-notes2.pdf](http://cs229.stanford.edu/notes2019fall/cs229-notes2.pdf)

- [http://cs229.stanford.edu/notes2021fall/cs229-notes3.pdf](http://cs229.stanford.edu/notes2021fall/cs229-notes3.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-6.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-6.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-7.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-7.pdf)

- [https://ocw.mit.edu/courses/sloan-school-of-management/15-097-prediction-machine-learning-and-statistics-spring-2012/lecture-notes/MIT15_097S12_lec07.pdf](https://ocw.mit.edu/courses/sloan-school-of-management/15-097-prediction-machine-learning-and-statistics-spring-2012/lecture-notes/MIT15_097S12_lec07.pdf)

- [https://sebastianraschka.com/pdf/lecture-notes/stat479fs18/02_knn_notes.pdf](https://sebastianraschka.com/pdf/lecture-notes/stat479fs18/02_knn_notes.pdf)

</details>

**Try it yourself**

The prior odds of a car are 1 to 3. A measurement favours cars threefold. What are the posterior odds?

<details>
<summary>Check my reasoning</summary>

Even odds. Multiplying 1/3 by 3 gives 1, equivalent to probability ½.

</details>

<!-- trainee-navigation -->
[← Previous — Classification, detection, regression, ranking and selective prediction](ml-metrics.md) · [Next → — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md)
<!-- /trainee-navigation -->
