# Trees, forests, AdaBoost, gradient boosting and model combination

<!-- trainee-navigation -->
[← Previous — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) · [Next → — PCA, clustering, EM/GMM, t-SNE and UMAP](ml-unsupervised.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Can two bad rules make a good detector?

A shiny roof looks like a car until you measure its area. A small shadow has the right area but the wrong brightness. A tree can ask a different second question depending on the first answer.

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

Boosting builds a sequence. AdaBoost raises the influence of misclassified examples. Gradient boosting fits a new tree to a direction that reduces the current loss. With half squared error that direction is the residual.

For binary AdaBoost, a learner with weighted error e receives vote $\alpha=\tfrac12\log\left(\frac{1-e}{e}\right)$. At e = 0.5 its vote is zero. At e = 0.2 it is about 0.693. Misclassified examples gain weight relative to correct ones before the next learner is fit. Persistently wrong annotations can attract disproportionate attention.

Gradient boosting uses the negative derivative of the loss with respect to the current prediction. For half squared loss this is y − ŷ. For binary cross-entropy differentiated with respect to the logit it is y − p. Fit a tree to these directions and scale the update. A small learning rate generally needs more rounds, so monitor validation loss across rounds.

### Self-check

For squared-error gradient boosting, what does the next regression tree learn to approximate?

- A. The feature means across all examples

- B. Residual corrections to the current ensemble

- C. A fresh random labeling of the data

- D. A separate prediction that will replace every earlier tree

<details>
<summary>Show answer and explanation</summary>

**B. Residual corrections to the current ensemble**

For squared error the negative gradient is the residual. The next tree contributes a correction to the current prediction.

</details>

## XGBoost and LightGBM

XGBoost uses loss curvature and regularization to score candidate changes. LightGBM can grow the leaf with the greatest available improvement next. Limit capacity on small datasets and choose the stopping round on validation data.

In a second-order approximation, a leaf with summed gradients G, summed curvature H and L2 penalty λ gets an optimal correction −G/(H + λ). Increasing the penalty shrinks a poorly supported update. XGBoost uses quantities like these to evaluate splits. Histogram methods group values into bins to reduce candidate search. LightGBM’s leaf-wise growth can spend many splits on one branch. Compare leaf limits, stopping round, memory and elapsed time on the same split.

On a small table, CPU training may finish before a GPU implementation has transferred and prepared the data. Compare both using the same validation metric, stopping rule and feature encoding. Include preprocessing and transfer time when the whole run matters.

## Voting, blending and stacking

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
[← Previous — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) · [Next → — PCA, clustering, EM/GMM, t-SNE and UMAP](ml-unsupervised.md)
<!-- /trainee-navigation -->
