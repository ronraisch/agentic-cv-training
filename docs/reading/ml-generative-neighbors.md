# Naive Bayes, Gaussian discriminants, KNN and kernels

<!-- trainee-navigation -->
[← Previous — Classification, detection, regression, ranking and selective prediction](ml-metrics.md) · [Next → — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A sensor measures a vehicle at 6.4 metres. One nearby example says truck. Two slightly more distant cars outvote it. A third rule asks how common trucks were before the sensor reported anything. We can get opposite answers from the same measurement by changing which evidence counts.

[Review conditional probability in ML foundations.](ml-foundations.md)

<details>
<summary>Jump to a concept</summary>

- [Model the measurements in each class or learn the decision directly](#modeling-a-class-versus-modeling-its-boundary)

- [Gaussian discriminants balance distance against class frequency](#gaussian-discriminant-analysis)

- [Naive Bayes can count the same clue twice](#naive-bayes)

- [K-nearest neighbors flips the vote when k changes from one to three](#k-nearest-neighbors)

- [Kernel regression trades a hard cutoff for a gradual falloff](#kernel-regression-and-the-kernel-trick)

- [Support vector machines choose the widest separating strip](#support-vector-machines)

- [Comparing models on the same motion task](#comparing-models-on-the-same-motion-task)

</details>

<a name="modeling-a-class-versus-modeling-its-boundary"></a>

## Model the measurements in each class or learn the decision directly

A discriminative classifier models P(y|x) or directly learns a decision boundary. A generative classifier models P(x|y) and P(y), then applies Bayes' rule. Here “generative” describes a statistical model of the observations; it does not require a modern image generator. With limited data, a strong distributional assumption can reduce estimation variance. If the assumption is badly wrong, more optimization will not remove its bias.

<a name="gaussian-discriminant-analysis"></a>

## Gaussian discriminants balance distance against class frequency

Would you bet on a truck at 6.4 m if only one vehicle in ten were a truck? Sketch one bell curve per vehicle type. First compare where the peaks sit. Then adjust their heights for how often you see each type.

### From a class distribution to a prediction

Imagine two vehicle classes, cars and trucks, and use length as the only feature. In training, cars have mean length 4 m and trucks have mean length 8 m. Assume both distributions are Gaussian with the same spread and both classes are equally common. At 6 m the observation is equally far from both means, so it has equal density under the two class models. Lengths above 6 m are closer to the truck mean and favour that class. This produces a boundary at 6 m.

Change the assumptions and the boundary can move. If trucks are uncommon, the car prior gives cars more weight before length is observed. If truck lengths vary much more, a very large measurement may fit the truck distribution even when the mean is far away. Add width. If longer cars also tend to be wider, the cloud of cars tilts upward. Subtract the mean from each feature and average the products of these deviations. A positive result means the two tend to rise together. This is covariance.

A multivariate Gaussian uses a covariance matrix to describe the cloud. Its diagonal holds individual variances and the other entries hold pairwise covariances. Estimate means, class frequencies and spreads from training rows. A shared covariance gives a linear boundary. Separate ones allow a quadratic boundary. With few rows and many features the matrix can be singular, meaning it has no inverse. Shrinking the estimate toward a diagonal matrix with equal positive variances can stabilize it. Choose the amount on validation data.

### How rare must trucks be to reverse the decision at 6.4 m?

Give both classes a standard deviation of one metre. A Gaussian assigns density proportional to exp(−(x − μ)²/2), with μ the class mean. Multiply each density by its prior probability, then compare heights. Division by the sum of both heights would give posterior probabilities, but it cannot change which height wins.

![Prior-weighted Gaussian densities intersect at 6 m with equal priors and 6.55 m with 10% trucks.](assets/ml-generative-neighbors-experiment.svg)

The vertical mark is the equal-height boundary. Reducing truck frequency lowers the right peak and pushes the boundary right. At 6.4 m, a change in traffic mix alone can reverse the decision.

Take the natural logarithm of the truck height divided by the car height. The common Gaussian constant cancels. With truck fraction p, this gives ln(p/(1 − p)) + [(x − 4)² − (x − 8)²]/2. Both squares contain x², which cancels too, leaving **ln(p/(1 − p)) + 4(x − 6)**. Trucks win above zero. Different variances would leave different coefficients on x².

10% · boundary 6.55 m · car at 6.4 m

```python
from math import exp
odds = exp(4 * (6.4 - 6))
critical_prior = 1 / (1 + odds)
assert round(critical_prior, 3) == .168
print(round(critical_prior, 3))
```

At 6.4 m the density ratio is about 4.95. Set the weighted heights equal, 4.95p = 1 − p, to get the cutoff in the code. In a stream with 10% trucks their posterior probability is only 0.495/(0.495 + 0.9) ≈ 35%. A prior above 16.8% approximately tips the decision toward truck. If the measurement came from a new sensor that systematically stretches objects, changing only the prior would be the wrong repair.

<a name="naive-bayes"></a>

## Naive Bayes can count the same clue twice

What does Naive Bayes assume? Once the class is known, it treats the features as independent clues. If two features are copies of the same brightness reading, it may count the same clue twice and become too confident.

Suppose a long silhouette is three times as likely for trucks as for cars. With equal priors that single clue gives odds 3 to 1, or probability ¾. Feed the same flag twice to a model that multiplies conditionally independent likelihoods and the odds become 9 to 1, or 90%. The label stays the same. A review policy that automatically accepts 90% predictions now behaves differently.

<a name="k-nearest-neighbors"></a>

## K-nearest neighbors flips the vote when k changes from one to three

KNN stores training observations and predicts from their neighbors. Classification can use uniform or distance-weighted votes; regression averages nearby target values. Feature representation and distance define “near.” Standardizing features changes the neighborhood; standardize with training statistics only. A high-dimensional irrelevant feature block can overwhelm a genuinely informative direction. Small K yields a flexible boundary sensitive to noise; larger K smooths but may erase rare local structure.

A straightforward query costs roughly N distance computations over D features and stores the training vectors. Trees can accelerate suitable low-dimensional geometry; approximate indices trade exactness for speed and memory at scale. An approximate search miss and a classifier error are different events. Benchmark both if a model depends on approximate neighbors. A label tie needs a deterministic policy. Detect a query that is unlike all training observations rather than assuming its nearest neighbor is close in an absolute sense.

### Walk through one nearest-neighbour prediction

Suppose labelled training lengths are 4 m and 5 m for cars, and 7 m and 9 m for trucks. A new measurement is 6.4 m. The three closest lengths are 7, 5 and 4, so an unweighted three-neighbour vote predicts car. With one neighbour it predicts truck. Both predictions follow their rules correctly. A small k lets the closest observation have more influence, while a larger k smooths the decision over a larger local region.

![At k of one the truck at seven votes. At three the two cars at four and five join the vote.](assets/ml-generative-neighbors-evidence.svg)

Filled points vote, with one vote apiece. At k = 3 the two cars outvote the closest truck. The car at 4 beats the truck at 9 for the last seat by just 0.2 m.

Change only the vote. Give each neighbor weight 1 divided by its distance. The truck gets 1/0.6 ≈ 1.67, beating both cars together at 1/1.4 + 1/2.4 ≈ 1.13. For exact matches, vote among the matches alone to avoid dividing by zero.

If you add weight in kilograms alongside length in metres, a distance measured directly in those units may mostly reflect weight. One remedy is to scale each feature with statistics learned from training data. A deliberate feature weight can also express how relevant the measurement should be. Select the scaling, metric and k together on held-out data. The nearest training example is only meaningful in the representation and distance you chose.

<a name="kernel-regression-and-the-kernel-trick"></a>

## Kernel regression trades a hard cutoff for a gradual falloff

What if our target were payload instead? Give two neighbors payloads 100 and 400 kg and similarity weights 3 and 1. We predict (3 × 100 + 1 × 400)/(3 + 1) = 175 kg. The denominator keeps the output in kilograms and makes doubling every weight harmless. An almost-zero total weight signals weak support even if a ratio can still be computed.

Kernel regression predicts a locally weighted average with weights set by a similarity function and bandwidth. A narrow bandwidth fits local fluctuations; a wide one smooths aggressively. It gives a continuous alternative to choosing exactly K neighbors. Boundary regions and sparse support require particular care. A kernel used for an SVM plays a related but different role: it specifies inner products in an implicit feature space. A valid positive-semidefinite kernel permits the corresponding optimization formulation without explicitly constructing the feature vector.

<a name="support-vector-machines"></a>

## Support vector machines choose the widest separating strip

Can we put a boundary somewhere safe even when several cutoffs fit perfectly? A support vector machine (SVM) answers by considering how far each training point sits from the boundary.

### The widest gap between labelled points

Use one feature first. Place negative examples at x = 0 and 1, and positives at x = 3 and 4. Any threshold between 1 and 3 separates these points. A threshold at 1.1 is close to a negative example. At 2, the closest points of both classes are one unit away. The latter threshold gives the widest empty strip around the decision boundary. The points at 1 and 3 touch that strip. They are the **support vectors** in this hard-margin example.

![On the feature axis, negative points at 0 and 1 and positive points at 3 and 4 surround a boundary at 2. The support vectors at 1 and 3 bound a margin strip two units wide.](assets/ml-svm-margin.svg)

Push the point at 4 out to 40. The gap stays the same because the two points touching it did not move. Rescale the entire feature from metres to centimetres, however, and every distance changes. With multiple features this can rotate the preferred boundary.

In more dimensions a linear score is $`f(x)=w^\top x+b`$. Its zero level is the boundary. Let labels be −1 and +1. Multiplying the score by the label makes correct sides have positive values. We can rescale w and b so the closest training points on the two sides have signed scores equal to 1. The two parallel supporting planes then have scores −1 and +1.

The perpendicular distance between those planes is `2 / ||w||`. You can see why by moving one unit in the direction of w. The score changes by `||w||`. Going from score −1 to +1 therefore takes `2 / ||w||` units of distance. Maximizing that width is equivalent to minimizing $`\frac12\lVert w\rVert^2`$ subject to `yᵢf(xᵢ) ≥ 1` for every training example. This gives the geometry of the optimization without needing its dual derivation.

### What happens when the classes overlap?

Now put one labelled car on the truck side of the gap. It could be a measurement error or a genuinely difficult example. The hard-margin constraints may be impossible. A soft-margin SVM assigns each example a **hinge loss**, `max(0, 1 − yᵢf(xᵢ))`. Points at or beyond the intended margin have zero loss. A correctly classified point with signed score 0.6 has loss 0.4. A misclassified point with signed score −0.5 has loss 1.5. Training balances a small weight norm with these penalties.

| Signed score | Hinge loss | What the model did |
| --- | --- | --- |
| 1.4 | 0 | Correct side and beyond the margin |
| 0.6 | 0.4 | Correct side but inside the margin |
| −0.5 | 1.5 | Wrong side of the boundary |

With binary labels *y* encoded as −1 and +1, the soft-margin objective is $`\frac12\lVert w\rVert^2+C\sum_i\max(0,1-y_i f(x_i))`$. A larger C makes violations more expensive relative to the norm penalty. This can help fit real exceptions, and it can also make the boundary chase noisy labels. A smaller C permits more violations in exchange for stronger regularization. Tune C on held-out groups under the same preprocessing pipeline used for inference. An SVM score measures position relative to its decision function. A probability requires a separately assessed calibration step.

### What a kernel changes

Imagine one class near the centre of a two-dimensional plot and the other around its outside. A straight line cannot separate them. Adding the feature $`x_1^2+x_2^2`$ gives a linear model a way to separate small and large radii. A kernel generalizes this idea by computing the similarity that an inner product in another feature space would give. The solver can work with that similarity without explicitly constructing every feature in the new space.

The RBF kernel $`\exp(-\gamma\lVert x-z\rVert^2)`$ assigns higher similarity to nearby points. With small gamma, influence extends farther. With large gamma, the influence of an example falls off quickly, which can give a complicated boundary that follows local training detail. C still controls the penalty for violating the margin. Because gamma depends on distances, feature scaling changes what a numerical value of gamma means.

A **tracklet** is a short, time-ordered fragment of observations that a tracker has linked to one apparent object. A motion classifier can reduce that sequence to features such as duration and change in box center per second. Start with a simple scaled linear classifier. Compare an RBF SVM if the errors suggest a curved boundary in the chosen features. Fit scaling inside each training fold and split by video source. Inspect predictions on new sources as well as a validation score. The comparison should establish whether the added flexibility helps the intended decision, including the cost of scoring against support vectors.

Training a kernel SVM can require a large matrix of pairwise similarities. Prediction can depend on how many support vectors the model retains, because each new example must be compared with them. A linear classifier on frozen embeddings can be cheaper. Expressiveness, whether from a kernel or a neural network, is one factor in the choice alongside sample efficiency, optimization, generalization and measured compute.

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

A scaled linear model, KNN and an SVM provide three different views of the tracklet features. Keeping the grouped split and evaluation policy fixed makes their disagreements interpretable. Saving preprocessing with the fitted model is equally important: otherwise a change in feature scaling can be mistaken for a change in model quality.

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

<!-- trainee-navigation -->
[← Previous — Classification, detection, regression, ranking and selective prediction](ml-metrics.md) · [Next → — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md)
<!-- /trainee-navigation -->
