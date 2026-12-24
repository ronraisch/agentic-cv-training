# Naive Bayes, Gaussian discriminants, KNN and kernels

<!-- trainee-navigation -->
[← Previous — Classification, detection, calibration, regression and retrieval](ml-metrics.md) · [Next → — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## One neighbour or three. Does the label change?

![At speed 4, a query sits next to a car at 5. Pedestrians at 1 and 2 are the next nearest points. Cars also occur at 8 and 9.](assets/openings/ml-generative-neighbors.svg)

The mystery track moves at four pixels per frame. Ask the nearest labelled point for its class, then ask the nearest three.

<details>
<summary>Check your prediction</summary>

The closest point says car. The closest three say pedestrian by two votes to one. Before you take a majority vote, you’ve already made a modelling choice by deciding who gets a ballot.

</details>

For a refresher on features and targets, see [ML foundations](ml-foundations.md).

<details>
<summary>Jump to a concept</summary>

- [Generative classifiers model each class. Discriminative ones learn the decision directly](#modeling-a-class-versus-modeling-its-boundary)

- [Gaussian class densities can tie while the prior breaks the tie](#gaussian-discriminant-analysis)

- [Naive Bayes can count one speed measurement twice](#naive-bayes)

- [One neighbour votes car. Two of three neighbours vote pedestrian](#k-nearest-neighbors)

- [Kernel regression gives nearby homes a louder vote](#kernel-regression-and-the-kernel-trick)

- [The closest training points determine the SVM margin](#support-vector-machines)

- [Compare classifiers on the same held-out recordings](#comparing-models-on-the-same-motion-task)

</details>

<a name="modeling-a-class-versus-modeling-its-boundary"></a>

## Generative classifiers model each class. Discriminative ones learn the decision directly

The track moves at four pixels per frame. One neighbour says car. Ask the nearest three and two vote pedestrian. Before calling in a fourth witness, try a different question. How often would each class have produced this measurement?

| Question | Learned quantity |
| --- | --- |
| What speeds do cars have? | p(speed given car) |
| Is this a car at this speed? | P(car given speed) |

Call the class C and speed x. A generative classifier models the frequency P(C) and the distribution of measurements p(x given C). Multiply them for each class. The winner has the largest product. Divide a product by the sum across all classes to obtain its posterior probability. A discriminative model such as logistic regression goes straight from measurements to the class probability or decision boundary.

<a name="gaussian-discriminant-analysis"></a>

## Gaussian class densities can tie while the prior breaks the tie

Imagine pedestrian speeds centred at 2 and car speeds centred at 6, each with standard deviation one. At 4 the bell curves have exactly the same height. With equal class frequencies you have a tie. With three pedestrians per car the same observation now favours pedestrian.

![Equal spreads make the two speed densities meet at 4. Class frequencies still affect the decision.](assets/worked/ml-generative-neighbors-0.svg)

Equal spreads make the two speed densities meet at 4. Class frequencies still affect the decision.

At 5 the squared distances from the means are 9 and 1. The Gaussian log likelihood advantage for car is (9 − 1)/2 = 4. A sufficiently strong prior can still overturn it.

Add apparent width and the clouds become ellipses. Covariance describes their orientation and spread. Linear discriminant analysis shares one covariance, so the terms quadratic in x cancel when comparing classes. Quadratic discriminant analysis estimates a separate covariance per class. With few examples that flexibility can make the estimates unstable. Shrinking toward a diagonal covariance can help.

<a name="naive-bayes"></a>

## Naive Bayes can count one speed measurement twice

Take a second feature, brightness. Naive Bayes treats speed and brightness as independent once the class is known. That makes fitting simple because you can estimate their distributions separately within each class. Try adding the same speed in another unit. The model may count one measurement twice. Inspect correlated inputs before trusting a confident answer.

| Feature | Reading | Source |
| --- | --- | --- |
| Speed in m/s | 10 | same track |
| Speed in km/h | 36 | same track |

<a name="k-nearest-neighbors"></a>

## One neighbour votes car. Two of three neighbours vote pedestrian

Return to the numbered line. Sort the distances from four. One unit away sits a car at five. Two units away is a pedestrian at two. Three units away is a pedestrian at one. You just reproduced the reversal in the opening picture.

![The nearest point is a car. The next two are pedestrians and change the majority.](assets/atlas/11-3.svg)

```python
from collections import Counter
tracks = [(1,"walk"), (2,"walk"), (5,"car"), (8,"car"), (9,"car")]
near = sorted(tracks, key=lambda p: abs(p[0]-4))
for k in (1, 3):
    print(k, Counter(label for x, label in near[:k]).most_common(1))
```

```text
1 [('car', 1)]
3 [('walk', 2)]
```

A small K tracks local irregularities. A larger one smooths the vote and can drown out a rare class. Add width in millimetres and it may dominate distance just because of its units. Fit scaling on training examples only and choose K on validation. Define a tie rule.

An exhaustive query compares about N × D coordinates. Search trees can avoid much of that work in low dimensions. They struggle when most examples are similarly distant.

<a name="kernel-regression-and-the-kernel-trick"></a>

## Kernel regression gives nearby homes a louder vote

Why should the third neighbour have a full vote and the fourth no vote at all? Give closer points more influence. Two rents 10 and 18 with weights 3 and 1 give (30 + 18)/4 = 12. Kernel regression generalizes that weighted average. A narrow Gaussian bandwidth hands most influence to one point. A very broad one makes local estimates approach the global mean.

| Home | Rent | Weight | Product |
| --- | --- | --- | --- |
| Near | 10 | 3 | 30 |
| Far | 18 | 1 | 18 |

The kernel trick uses a related but distinct idea. A positive semidefinite kernel gives the inner product of two examples in some feature space. When the learning algorithm only needs those products, you can leave the expanded coordinates implicit. Here’s why that matters for a boundary.

<a name="support-vector-machines"></a>

## The closest training points determine the SVM margin

Place negatives at 1 and 2 and positives at 6 and 9. Any threshold strictly between 2 and 6 works on training data. Slide it until the closest point on either side has the same clearance. You land at 4. Move the point at 9 to 90. Nothing happens. The points at 2 and 6 are doing the work.

![Only the samples at 2 and 6 touch the margin. The halfway point gives each side two units of room.](assets/worked/ml-generative-neighbors-1.svg)

Only the samples at 2 and 6 touch the margin. The halfway point gives each side two units of room.

In several dimensions write the score as $f(x)=w^\top x+b$. Divide its absolute value by the length of w for perpendicular distance. Multiplying both w and b by a positive constant moves no boundary. Choose the scale so the closest correctly separated examples have signed score one. Each side now has clearance 1/‖w‖.

The hard-margin support vector machine minimizes $\frac12\lVert w\rVert^2$ with all signed scores at least one. A wrongly labelled point can make that impossible. Allow violations and charge for them with the hinge loss.

$\frac12\lVert w\rVert^2+C\sum_i\max(0,1-y_i f(x_i))$

For labels ±1 a signed score of 0.6 is on the right side but short of the desired margin by 0.4. Higher C makes violations costlier. Read the rows of the table as three different positions relative to that gap.

Concentric rings defeat any straight line in two dimensions. Add $x_1^2+x_2^2$ as a feature and one threshold draws a circle. The radial basis kernel $\exp(-\gamma\lVert x-z\rVert^2)$ measures local similarity without having to choose that centre. Larger gamma makes influence fall off faster. Tune C and gamma together inside the validation procedure.

A dense 50,000 by 50,000 kernel matrix costs about 20 GB in float64 if fully stored. A linear SVM can predict with one weight vector. A kernel SVM typically compares against its support vectors. Count them before promising a response time.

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

<a name="comparing-models-on-the-same-motion-task"></a>

## Compare classifiers on the same held-out recordings

Keep the recording groups fixed and compare the class likelihoods, the neighbour list and the signed margin on one disagreement. Try a track moving faster than anything in training. A classifier can choose decisively between two extremely implausible explanations. Decide when the system should report that the observation itself looks unfamiliar.

| Same split | Inspect a mistake |
| --- | --- |
| KNN | nearest training tracks |
| SVM | distance to boundary |
| Gaussian | class spread |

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

What can go wrong if two features contain the same measurement?

<details>
<summary>Check my reasoning</summary>

A model that assumes independent clues may count the evidence twice.

</details>

<!-- trainee-navigation -->
[← Previous — Classification, detection, calibration, regression and retrieval](ml-metrics.md) · [Next → — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md)
<!-- /trainee-navigation -->
