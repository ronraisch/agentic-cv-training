# Trees, forests, AdaBoost, gradient boosting and model combination

<!-- trainee-navigation -->
[← Previous — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) · [Next → — PCA, clustering, t-SNE and UMAP](ml-unsupervised.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A detector scores a narrow box 0.65. Would you send it to a reviewer? A large, clean box at the same score might be a much safer bet. We can learn when width changes the answer by following six labeled boxes through a tree. Keep an eye on the two boxes whose scores put them on the wrong side of 0.5.

<details>
<summary>Jump to a concept</summary>

- [This tree checks width on the high-score branch](#a-tree-partitions-feature-space)

- [Bagging changes the rows. A random forest also varies the available questions.](#bagging-and-random-forests)

- [AdaBoost makes the next tree pay for the previous miss](#boosting)

- [XGBoost and LightGBM compress the search for splits](#xgboost-and-lightgbm)

- [Voting, blending and stacking use different evidence to combine predictions](#voting-blending-and-stacking)

- [What a useful comparison shows](#what-a-useful-comparison-shows)

</details>

<a name="a-tree-partitions-feature-space"></a>

## This tree checks width on the high-score branch

### Follow a new box to a prediction

Imagine a tiny tree whose first question is whether the detector score is at least 0.5. A score of 0.65 goes right. The next question on that branch asks whether the box is at least ten pixels wide. If the box is only eight pixels wide, it takes the other branch and reaches a leaf. A leaf is where the questions stop and the prediction comes from.

For this first illustration, imagine a larger training archive than our six-box exercise. Suppose two training boxes reached that leaf and only one was correct. The leaf can return a correctness score of 1/2. A different leaf might contain four correct boxes and return 1. That apparent certainty depends on four examples. Test it on other scenes before treating the score as a probability you can act on.

To build a tree, the algorithm looks at the available training labels and tests possible questions. A good question tends to move different labels into different branches. The next calculation measures that separation for one candidate question. After a split, each branch can consider its own next question. This is how a tree can learn that width matters only on the high-score branch.

A decision tree recursively chooses a feature and threshold to split observations into more homogeneous subsets. Classification commonly reduces Gini impurity or entropy; regression reduces squared-error variation. A leaf stores a prediction or class distribution. Greedy local split selection does not guarantee a globally optimal tree. Restrict depth, minimum leaf size or pruning to control variance. Threshold rules can capture interactions without explicit polynomial features, but extrapolation beyond observed values is limited.

A deep tree can memorize small data changes. Missing-value routing and categorical-feature handling depend on the implementation and must match inference. Impurity-based importance can favor high-cardinality features and does not establish causality. Permutation importance on independent data asks how predictions suffer when a feature is disrupted, but correlated features can share or hide their importance. Feature selection and importance-driven redesign can leak validation information if repeated without a fresh evaluation plan.

### Work through the first split

Suppose six detector candidates have scores 0.2, 0.3, 0.4, 0.6, 0.7 and 0.9. Their correctness labels are false, false, true, false, true and true. The root contains three of each label. A split at score 0.5 puts two false and one true on the left, and one false and two true on the right. Each child is more concentrated in one label than the root. A tree can test another feature, such as object size, separately inside each child.

Gini impurity uses $`1-\sum_i p_i^2`$, where the probabilities are observed class proportions in the node. The root has impurity 0.5. Both children have impurity $`1-\left(\frac23\right)^2-\left(\frac13\right)^2=\frac49`$, so this split lowers weighted impurity by about 0.056. A fitting algorithm evaluates candidate splits and chooses one according to its criterion. Would 0.35 do better? The left child is pure and the right has three positives and one negative. Weight each impurity by the fraction of rows reaching that child. The result is (2/6) × 0 + (4/6) × (1 − 9/16 − 1/16) = 0.25. That beats 4/9 even though the groups are less evenly sized. A small leaf can appear very pure by chance, which is why depth and leaf-size limits are useful model settings.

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

## Bagging changes the rows. A random forest also varies the available questions.

### Why two trees disagree about the same box

Suppose the training list has six examples A through F. Draw six times from that list, allowing repeats. You might get A, A, C, D, F, F. Another draw could give A, B, C, C, E, F. Both draws have six rows but emphasize different examples. These are bootstrap samples. A tree fitted to the first draw can choose a different first question from one fitted to the second.

If one tree returns 0.8 for a new box and the other returns 0.4, averaging their scores gives 0.6. A third tree can move that average again. If every tree makes the same mistake on the box, averaging preserves it. A random forest encourages a wider range of decisions by giving each split a random subset of features to consider.

Example B was absent from the first draw. The first tree can contribute to B's out-of-bag prediction, while the second tree cannot. With many trees you can average the predictions from trees that did not train on B. If B is a video frame and a near-identical frame is in the draw, B is still easier to predict than a frame from a new recording. Use held-out recordings for that comparison.

How much can you gain by adding trees? Bagging averages models fitted to bootstrap samples. Copy one tree a hundred times and its predictions still move together perfectly across training sets. You pay the extra memory and inference cost for no gain. A random forest tries to make those movements less alike. Correlation ρ measures how closely they track one another, from −1 for perfectly opposite movements to +1 for perfectly aligned ones.

Suppose each tree has variance σ² and every pair has correlation ρ. In the variance of their sum, there are M diagonal terms σ² and M(M − 1) ordered cross terms ρσ². Divide by M² for the average. Its variance is σ²[ρ + (1 − ρ)/M]. Even a thousand trees retain about half the original variance when ρ = 0.5. Ensemble quality depends on both useful members and complementary errors, not diversity alone.

<a name="boosting"></a>

## AdaBoost makes the next tree pay for the previous miss

What does a new tree contribute? Suppose a vehicle counter predicts six cars where there are ten. Under squared error the next tree learns from the remaining error of four. AdaBoost instead puts more emphasis on misclassified examples.

### One mistake among six takes half the next round’s weight

Keep the six scores from the split calculation. Give a correct box the label +1 and a bad proposal −1. A one-split tree, or stump, predicts +1 at or above its threshold. For this experiment we allow only two thresholds, 0.35 and 0.65, and choose the one with less weighted error. Both miss one box initially. Break the tie in favor of 0.35.

![The box at .6 gains weight first. The box at .4 gains weight next.](assets/ml-trees-ensembles-experiment.svg)

Area shows training weight. The first stump accepts the bad box at 0.6. The second rejects it but loses the good box at 0.4. Each new miss, highlighted in orange, takes half the total area.

Why half? Start from the signed score F, the sum of the votes so far. Multiply it by the true label y. A large positive value of yF means a confident correct decision, so give it a small cost exp(−yF). Here exp means raising e to a power. Add a stump predicting h with vote α and the cost is multiplied by exp(−αyh). When the stump is wrong, yh = −1 and the multiplier is exp(α). When it is right, the multiplier is exp(−α).

Use each box’s current cost as its weight after dividing by the total. With current error fraction ε, the new total before normalization is ε exp(α) + (1 − ε) exp(−α). Call the two positive terms a and b. Their product stays fixed as α changes. Since a + b = 2√(ab) + (√a − √b)², their sum is smallest when they are equal. At that point each accounts for half the total. Take the logarithm of both sides to solve for the vote below. The same α is the stump’s vote at prediction time. This is binary AdaBoost with exponential loss.

```math
\alpha=\frac12\ln\frac{1-\varepsilon}{\varepsilon}
```

Here ε = 1/6, so α ≈ 0.805. Split half the mass evenly among the five correct boxes and the other half goes to the lone error. Now the old stump costs 0.5 while the 0.65 stump costs just 0.1. The second vote is ½ ln 9 ≈ 1.099. The 0.4 box now weighs 0.5, and the 0.6 box keeps 0.5 × 0.5 / 0.9 ≈ 0.278.

Round 2 · weights 0.056, 0.056, 0.500, 0.278, 0.056, 0.056

Try round three. Our two rules always disagree between 0.35 and 0.65. Their weighted vote must give 0.4 and 0.6 the same label, however many rounds we buy. A new feature such as width could separate them. Before fitting a deeper tree, check the labels too. An annotation mistake can absorb a large share of the next round.

```python
from math import exp, log

scores = [.2, .3, .4, .6, .7, .9]
labels = [-1, -1, 1, -1, 1, 1]
weights = [1/6] * 6
votes = []
for _ in range(2):
    def error(cut):
        return sum(w for x, y, w in zip(scores, labels, weights)
                   if (x >= cut) != (y == 1))
    cut = min([.35, .65], key=error)
    e = error(cut)
    assert 0 < e < .5
    alpha = .5 * log((1-e)/e)
    votes.append((cut, alpha))
    raw = [w * exp(-alpha * y * (1 if x >= cut else -1))
           for x, y, w in zip(scores, labels, weights)]
    weights = [w / sum(raw) for w in raw]
margin = sum(a if .55 >= cut else -a for cut, a in votes)
assert round(margin, 3) == -.294
print(round(margin, 3))
```

A fresh 0.55 scores −0.294, so we reject it. The signed sum is a decision score. A probability would require a separate calibration check. The assertion guards this demonstration. In a general trainer stop if a stump is perfect or if no rule beats chance, before taking the logarithm.

### Gradient boosting fits the correction in prediction space

Return to the car count. Write F for the current prediction and y for the target. The slope of ½(F − y)² with respect to F is F − y. A tree trained on its negative sees +4 for the six-car prediction. If its leaf predicts +4 and we take a quarter step, the count moves to seven. The next target is +3. In a shared leaf the tree must compromise among several examples. Changing the loss changes what correction we ask it to fit.

<a name="xgboost-and-lightgbm"></a>

## XGBoost and LightGBM compress the search for splits

What are these tools? Both train boosted trees efficiently.
 Histogram training places nearby feature values in bins and accumulates loss derivatives by bin. A split can then be scored from cumulative totals. If 0.4 and 0.6 fall in the same bin, no cut inside that bin is available. LightGBM typically expands the leaf with the largest gain first. Limit the leaf count and minimum data per leaf when that strategy chases rare errors. XGBoost also offers histogram training and can regularize the size of leaf corrections.
 Try them on tabular features such as track length and speed. Compare them on held-out cameras with a simpler baseline.

<a name="voting-blending-and-stacking"></a>

## Voting, blending and stacking use different evidence to combine predictions

What is an ensemble? It combines several predictions into one. Before training a model to combine them, check which examples each component has already seen.

Hard voting combines class decisions; soft voting averages scores/probabilities whose interpretation and calibration need attention. Blending fits a combination on a held-out subset. Stacking learns a meta-model from out-of-fold base-model predictions so it sees predictions made without training on those same targets. Training a meta-model on in-sample base predictions encourages it to trust overfit behavior. Group boundaries apply to the folds of every layer.

Measure the cost of the whole ensemble, including all feature extractors, preprocessing, model loads and output merging. A second model is worthwhile only if its gain at the relevant operating point justifies the latency, memory and maintenance. In detection rescoring, distinguish changing scores from adding proposals: a rescorer cannot recover an object absent from the frozen detector's candidate set.

<a name="start-with-a-case"></a>

## A majority repairs isolated misses but preserves the shared blind spot

All four crops contain trucks. A plus means a tree recognized one. The first three crops each fool a different tree. A cement mixer fools every tree.

![Each tree recognizes two of four trucks. The majority recognizes three, but misses the mixer.](assets/ml-trees-ensembles-evidence.svg)

Read down any column to count votes. Each tree has recall ½ and the majority reaches ¾. Adding copies of these voters can never fix the final column. Check background crops separately before inferring anything about precision.

For soft voting, try probabilities 0.51, 0.51 and 0.01 with threshold 0.5. Two trees say yes but the mean is about 0.343. Which rule helps depends on how well the scores represent probabilities. For stacking, generate a row of three scores for each crop using trees fitted without that crop’s entire recording. Only then fit the model that combines the three scores.

## What a useful comparison shows

For the rescorer, a small comparison can include a shallow tree, a forest and one boosted model. Their operating points, runtime and disagreement examples explain more than a single winner. The frozen detector also sets a boundary on the experiment: changing scores may improve which candidates survive, but cannot recover an object that never entered the candidate set.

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

<!-- trainee-navigation -->
[← Previous — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) · [Next → — PCA, clustering, t-SNE and UMAP](ml-unsupervised.md)
<!-- /trainee-navigation -->
