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

- [A tree split lowers Gini impurity when the class proportions differ](#a-tree-partitions-feature-space)

- [Random forests benefit when trees make different mistakes](#bagging-and-random-forests)

- [AdaBoost gives the missed truck half the next round’s weight](#boosting)

- [XGBoost and LightGBM fit successive corrections to a table](#xgboost-and-lightgbm)

- [Voting counts choices. Blending and stacking learn how to combine them](#voting-blending-and-stacking)

- [Correlated errors can defeat a majority vote](#start-with-a-case)

- [Rescoring can reorder boxes but cannot recover missing ones](#what-a-useful-comparison-shows)

</details>

<a name="a-tree-partitions-feature-space"></a>

## A tree split lowers Gini impurity when the class proportions differ

The fifth crop fooled three classifiers. Suppose the crop contains a dark truck. Most dark rectangles in this camera are shadows. Would you split the data by brightness first, or by area?

![Of six detections, the three smaller ones contain one car and the three larger ones contain two. Each side has Gini impurity 4/9.](assets/atlas/12-0.svg)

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

<a name="bagging-and-random-forests"></a>

## Random forests benefit when trees make different mistakes

What if one training car can move the first split and change the entire tree? Draw N rows with replacement from N observations and fit another tree. Repeat. A row stays out of one draw with probability (1 − 1/N)ᴺ, about 37% for large N. Trees that missed it can give an out-of-bag prediction. Their training sets may still contain the neighbouring video frames, so reserve unfamiliar cameras for testing.

![Bootstrap samples repeat some tracks and leave others out.](assets/atlas/12-1.svg)

Bagging averages these trees. Random forests also limit which features compete at each split. This matters because T equally variable predictions with variance v and pairwise correlation ρ have average variance v[ρ + (1 − ρ)/T]. As T grows, the shared term survives. Remember crop five.

<a name="boosting"></a>

## AdaBoost gives the missed truck half the next round’s weight

Imagine a second teacher reading yesterday’s mistakes before preparing today’s lesson. Boosting adds small models one after another. Each gets a chance to repair what the team still gets wrong. AdaBoost gives difficult examples more influence. Gradient boosting asks the next model to predict a correction.

Instead of hoping the next tree notices the dark truck, make the oversight expensive. We’ll train on five crops. Each begins with weight 0.2. A stump, a tree with just one split, gets the first four right and misses the truck. Its weighted error e is 0.2.

![The same five crops after normalization. One missed truck now accounts for half the weight.](assets/worked/ml-trees-ensembles-0.svg)

The same five crops after normalization. One missed truck now accounts for half the weight.

For this round AdaBoost doubles the missed truck’s weight and halves each correct weight. That gives four lots of 0.1 and one lot of 0.4. Divide by the new total, 0.8. Now the truck has as much say as the other four crops combined. Try changing which crop was missed.

```python
correct = [True, True, True, True, False]
adjusted = [0.2 * (0.5 if ok else 2) for ok in correct]
print([round(w / sum(adjusted), 3) for w in adjusted])
```

```text
[0.125, 0.125, 0.125, 0.125, 0.5]
```

The four correct crops now weigh 0.125 each. Crop five weighs 0.5. Consider two possible second stumps. One still misses only the truck. The other rescues it but misses crops one and two. Which has smaller weighted error?

![Stump B makes two mistakes, yet their combined weight is smaller than the truck alone.](assets/worked/ml-trees-ensembles-1.svg)

Stump B makes two mistakes, yet their combined weight is smaller than the truck alone.

The second wins, 0.25 against 0.5. The final prediction combines votes from the whole team, giving stronger learners more say. One correction may not be enough. And if crop five was mislabelled, we just gave a clerical mistake half the training budget.

Try the same idea on a counter. It predicts six cars and there are ten. With squared error the next tree tries to predict the missing four. Take just a quarter of that correction and the prediction moves to seven. What should the next tree try to add? Three.

<a name="xgboost-and-lightgbm"></a>

## XGBoost and LightGBM fit successive corrections to a table

XGBoost and LightGBM are tools for training boosted trees on tables. Give them track length, speed and apparent area. Each new tree can separate a group where earlier trees struggled, perhaps short tracks at night. Both tools can group similar measurements into bins to try fewer splits. A tiny group can also be easy to memorize.

| Track | Frames | Speed | Label |
| --- | --- | --- | --- |
| A | 60 | 8 px/s | car |
| B | 4 | 2 px/s | person |

Use the same validation groups and stopping rule for both. Compare the best held-out score and the time to reach it, including data preparation. On a small table, a CPU run may finish while a GPU implementation is still setting up.

<a name="voting-blending-and-stacking"></a>

## Voting counts choices. Blending and stacking learn how to combine them

An ensemble combines predictions into one answer. Say three models give truck probabilities of 0.51, 0.51 and 0.01. Two vote truck at a 0.5 cutoff. The mean is only 0.343. Which rule gets to decide?

| Model | A | B | C | Result |
| --- | --- | --- | --- | --- |
| Vote | yes | yes | no | yes |
| Mean | 0.51 | 0.51 | 0.01 | 0.343 |

A hard vote gives 0.51 and 0.99 the same say. A probability average uses the difference, provided the scales are comparable. Blending learns how to combine models on separate held-out predictions. Stacking makes those predictions fold by fold. Each row reaches the combiner through models that didn’t train on it. Keep the same order of model outputs when you deploy.

<a name="start-with-a-case"></a>

## Correlated errors can defeat a majority vote

### Self-check

Your combiner learns from scores on the same frames used to fit every base model. What has it never seen?

<details>
<summary>Check your reasoning</summary>

Predictions on genuinely new events. For blending, reserve whole events to train the combiner. For stacking, hold out each group in turn to generate its scores. Both designs still need an untouched final test.

</details>

If each of three independent binary voters has a 20% error rate, the majority fails when two fail or all three fail. That’s 3 × 0.2² × 0.8 + 0.2³ = 10.4%. If all the errors coincide it stays at 20%. Count how often a second model rescues the first one by weather, object size and camera. The opening panel is the worst case.

![Three models, one shared blind spot. Model A: misses; Model B: misses; Model C: misses](assets/ml-trees-ensembles-toy.svg)

<a name="what-a-useful-comparison-shows"></a>

## Rescoring can reorder boxes but cannot recover missing ones

Freeze the detector’s boxes. Compare the original score, a size rule, one tree, a forest and a boosted model on identical candidates. Remove sensor metadata and try unfamiliar sites. Record proposal recall before rescoring. No weighting scheme can vote a box into existence if the detector never proposed it.

| Eight cars | Proposed | Best recall |
| --- | --- | --- |
| Raw scores | 6 | 75% |
| New scores | 6 | 75% |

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
