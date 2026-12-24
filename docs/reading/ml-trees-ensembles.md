# Trees, forests, AdaBoost, gradient boosting and model combination

<!-- trainee-navigation -->
[← Previous — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) · [Next → — PCA, clustering, t-SNE and UMAP](ml-unsupervised.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Would you trust three witnesses who all looked away?

![Three classifiers make the same mistake on the fifth crop, even though each gets the other four right.](assets/openings/ml-trees-ensembles.svg)

Crop five is the one the customer called about. Would a majority vote rescue it?

<details>
<summary>Check your prediction</summary>

A majority vote still misses crop five. Model diversity helps when one model recovers something another missed. Three confident copies of the same mistake give you a very confident mistake.

</details>

<details>
<summary>Jump to a concept</summary>

- [A tree partitions feature space](#a-tree-partitions-feature-space)

- [Bagging and random forests](#bagging-and-random-forests)

- [Boosting](#boosting)

- [XGBoost and LightGBM](#xgboost-and-lightgbm)

- [Voting, blending and stacking](#voting-blending-and-stacking)

- [What a useful comparison shows](#what-a-useful-comparison-shows)

</details>

## A tree partitions feature space

The fifth crop fooled three classifiers. Suppose the crop contains a dark truck. Most dark rectangles in this camera are shadows. Would you split the data by brightness first, or by area?

A decision tree asks one question at a time. Its last stop is a leaf, where the training class proportions become a prediction. To choose the first question we need a way to compare the mixtures left on both sides.

Take six detections, three cars and three pieces of background. Guess a label by drawing from those proportions. You disagree with another independent draw half the time. The probability of agreeing is the sum of the squared class fractions. Its complement is Gini impurity, $1-\sum_i p_i^2$.

Split the six into two groups of three, each with a two-to-one majority. Each child has impurity $1-\left(\frac23\right)^2-\left(\frac13\right)^2=\frac49$. The weighted reduction is ½ − 4/9 = 1/18. Compare candidate cuts using the number of samples in each child. A tiny pure leaf can look impressive while helping almost nobody. Limit leaf depth or minimum sample count. For a numerical target, use the leaf mean and compare the reduction in squared error.

### Self-check

A node contains three positives and three negatives. Which child split makes both children pure?

- A. Each child holds equal counts of both labels

- B. One child holds all positives and the other all negatives

- C. Each child has two examples of one label and one of the other

- D. All examples remain in one child

<details>
<summary>Show answer and explanation</summary>

**B. One child holds all positives and the other all negatives**

A pure node contains one label. A split that separates the two labels gives zero impurity in each child.

</details>

## Bagging and random forests

What if one training car can move the first split and change the entire tree? Draw N rows with replacement from N observations and fit another tree. Repeat. A row stays out of one draw with probability (1 − 1/N)ᴺ, about 37% for large N. Trees that missed it can give an out-of-bag prediction. Their training sets may still contain the neighbouring video frames, so reserve unfamiliar cameras for testing.

Bagging averages these trees. Random forests also limit which features compete at each split. This matters because T equally variable predictions with variance v and pairwise correlation ρ have average variance v[ρ + (1 − ρ)/T]. As T grows, the shared term survives. Remember crop five.

## Boosting

Instead of hoping the next tree notices the dark truck, make the oversight expensive. We’ll train on five crops. Each begins with weight 0.2. A stump, a tree with just one split, gets the first four right and misses the truck. Its weighted error e is 0.2.

![The same five crops after normalization. One missed truck now accounts for half the weight.](assets/worked/ml-trees-ensembles-0.svg)

The same five crops after normalization. One missed truck now accounts for half the weight.

How much should that stump’s opinion count? AdaBoost gives a binary classifier a vote α = ½ ln((1 − e)/e). At e = 0.5 it gets no vote. Here α is ½ ln 4, about 0.693. Multiply each correct example’s weight by exp(−α) = ½ and each mistake’s by exp(α) = 2. Then normalize.

```python
from math import log, exp
weights = [0.2] * 5
correct = [True, True, True, True, False]
error = sum(w for w, ok in zip(weights, correct) if not ok)
alpha = 0.5 * log((1-error)/error)
raw = [w * exp(-alpha if ok else alpha)
       for w, ok in zip(weights, correct)]
weights = [w / sum(raw) for w in raw]
print(round(alpha, 3), [round(w, 3) for w in weights])
```

```text
0.693 [0.125, 0.125, 0.125, 0.125, 0.5]
```

The four correct crops now weigh 0.125 each. Crop five weighs 0.5. Consider two possible second stumps. One still misses only the truck. The other rescues it but misses crops one and two. Which has smaller weighted error?

![Stump B makes two mistakes, yet their combined weight is smaller than the truck alone.](assets/worked/ml-trees-ensembles-1.svg)

Stump B makes two mistakes, yet their combined weight is smaller than the truck alone.

The second wins, 0.25 against 0.5. Its vote is about 0.549. At prediction time add the signed votes and take the sign. On the truck the first stump still outweighs the second. One correction may not be enough. And if crop five was mislabelled, we just gave a clerical mistake half the training budget.

Gradient boosting takes a different route. A car counter predicts six and the target is ten. With half squared error, the negative derivative is the residual four. Fit the next tree to that correction. A learning rate of ¼ moves six to seven. The next round sees a residual of three.

## XGBoost and LightGBM

Give the tree a table of track length, speed and apparent area. There can be thousands of possible cut points per column. Grouping values into histogram bins makes the search cheaper. XGBoost can use gradients and curvature to estimate the value of a split. LightGBM can spend the next split on the leaf with the largest estimated improvement. A difficult corner of the data can therefore grow deep quickly.

Use the same validation groups and stopping rule for both. Compare the best held-out score and the time to reach it, including data preparation. On a small table, a CPU run may finish while a GPU implementation is still setting up.

## Voting, blending and stacking

A hard vote gives 0.51 and 0.99 the same say. A probability average uses the difference, provided the scales are comparable. Blending learns how to combine models on separate held-out predictions. Stacking makes those predictions fold by fold. Each row reaches the combiner through models that didn’t train on it. Keep the same order of model outputs when you deploy.

<a name="start-with-a-case"></a>

## What an ensemble can learn from disagreement

If each of three independent binary voters has a 20% error rate, the majority fails when two fail or all three fail. That’s 3 × 0.2² × 0.8 + 0.2³ = 10.4%. If all the errors coincide it stays at 20%. Count how often a second model rescues the first one by weather, object size and camera. The opening panel is the worst case.

![Three models, one shared blind spot. Model A: misses; Model B: misses; Model C: misses](assets/ml-trees-ensembles-toy.svg)

## What a useful comparison shows

Freeze the detector’s boxes. Compare the original score, a size rule, one tree, a forest and a boosted model on identical candidates. Remove sensor metadata and try unfamiliar sites. Record proposal recall before rescoring. No weighting scheme can vote a box into existence if the detector never proposed it.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-10.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-10.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-9.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-9.pdf)

- [https://claude.ai/public/artifacts/c94c29e8-23f4-43ee-9fcd-092c46957aab](https://claude.ai/public/artifacts/c94c29e8-23f4-43ee-9fcd-092c46957aab)

- [https://developers.google.com/machine-learning/decision-forests](https://developers.google.com/machine-learning/decision-forests)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/06_trees/06-trees__notes.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/06_trees/06-trees__notes.pdf)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/07_ensembles/07-ensembles__notes.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/07_ensembles/07-ensembles__notes.pdf)

- [https://medium.com/@abhaysingh71711/lightgbm-explained-faster-and-smarter-gradient-boosting-4ab549629925](https://medium.com/@abhaysingh71711/lightgbm-explained-faster-and-smarter-gradient-boosting-4ab549629925)

- [https://medium.com/@abhishekjainindore24/different-types-of-ensemble-techniques-bagging-boosting-stacking-voting-blending-b04355a03c93](https://medium.com/@abhishekjainindore24/different-types-of-ensemble-techniques-bagging-boosting-stacking-voting-blending-b04355a03c93)

- [https://www.nvidia.com/en-eu/glossary/xgboost/](https://www.nvidia.com/en-eu/glossary/xgboost/)

</details>

**Try it yourself**

The current prediction is 6 and the target is 10. A tree fits the residual perfectly. What happens with learning rate ¼?

<details>
<summary>Check my reasoning</summary>

The residual is 4. Add one quarter of it to reach 7. The next tree will see a smaller residual.

</details>

<!-- trainee-navigation -->
[← Previous — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) · [Next → — PCA, clustering, t-SNE and UMAP](ml-unsupervised.md)
<!-- /trainee-navigation -->
