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

A split sends examples down two branches. In a leaf with class proportions pᵢ, Gini impurity is 1 − Σpᵢ². A half-and-half leaf scores 0.5. A pure leaf scores zero. Choose a split by how much it reduces the size-weighted impurity.

A leaf containing equal numbers of true and false detections has impurity 0.5 under $1-\sum_i p_i^2$. Suppose six detections split into two groups of three. One group contains two hits and one miss, the other the reverse. Each child has impurity $1-\left(\frac23\right)^2-\left(\frac13\right)^2=\frac49$. The weighted gain is ½ − 4/9 = 1/18. A split creating a tiny pure child can still lose to a split that improves both large children.

At prediction time follow one path to a leaf. Its observed class fraction estimates a probability, but a leaf with one example can appear perfectly certain. Minimum leaf size limits this effect. For regression, predicting the leaf mean minimizes squared error. Compare candidate splits by the reduction in residual sum of squares.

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

A single deep tree can change dramatically if one example moves. Bagging trains trees on resampled rows and averages their predictions. Random forests also restrict which features compete at each split so trees make less similar mistakes.

Draw N rows with replacement from N examples. A given row is absent with probability (1 − 1/N)ᴺ, close to 37% for large N. Average predictions from trees that never saw that row to obtain an out-of-bag estimate. If adjacent frames are near duplicates, a tree can still have seen its neighbours. Reserve independent recordings for the final comparison.

For T predictions with common variance v and pairwise correlation ρ, their average has variance v[ρ + (1 − ρ)/T]. Extra trees shrink only the second term. Sampling candidate features at each node helps prevent one strong predictor from giving every tree the same structure.

## Boosting

What does a new tree contribute? Suppose a vehicle counter predicts six cars where there are ten. Under squared error the next tree learns from the remaining error of four. AdaBoost instead puts more emphasis on misclassified examples.

## XGBoost and LightGBM

What are these tools? Both train boosted trees efficiently. Try them on tabular features such as track length and speed. Compare them on held-out cameras with a simpler baseline.

## Voting, blending and stacking

What is an ensemble? It combines several predictions into one. Before training a model to combine them, check which examples each component has already seen.

Voting combines decisions. Blending fits a combiner on separate held-out predictions. Stacking can obtain those predictions fold by fold so every training row reaches the combiner through models that held it out.

A majority vote ignores whether a class won by 0.51 or 0.99. Averaging probabilities uses that information but assumes the numbers are comparable. In stacking, split the training set into folds and predict each fold using base models trained on the other folds. Concatenate these predictions to train the combiner. At serving time, keep the column order and preprocessing identical. Measure the full ensemble’s latency.

<a name="start-with-a-case"></a>

## What an ensemble can learn from disagreement

If one model fails in shade and another fails on roofs, a combiner could use lighting or area to decide whom to trust. If both fail on exactly the same examples, averaging may change confidence without fixing the errors.

Three voters with independent 20% error rates get a binary majority wrong when exactly two or all three fail. That probability is 3 × 0.2² × 0.8 + 0.2³ = 10.4%. If their mistakes coincide perfectly it stays at 20%. Build a disagreement table by weather and source before paying for a third model.

![Three models, one shared blind spot. Model A: misses; Model B: misses; Model C: misses](assets/ml-trees-ensembles-toy.svg)

## What a useful comparison shows

Compare the ensemble to its strongest member on the same scenes. Count rescued cases, newly introduced failures and extra milliseconds per frame.

For a rescoring experiment, freeze the candidate boxes and matching protocol. Compare detector confidence, a hand-written size rule, one shallow tree, a forest and a boosted model. Remove metadata and repeat. If the gain disappears on unseen sensors, check whether a split learned camera identity. Report object recall before rescoring to expose the best result any ranking could achieve.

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
