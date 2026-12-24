# Classification, detection, regression, ranking and selective prediction

<!-- trainee-navigation -->
[← Previous — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) · [Next → — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Would you want to read these alerts?

A detector checks 1,000 frames. Ten contain smoke. It catches eight and raises twelve false alarms. Before calculating accuracy, count the messages a person would open.

![Raising the threshold removes six false alarms and two real alerts. Both rows come from the same ten positive frames.](assets/alert-counts.svg)

Raising the threshold removes six false alarms and two real alerts. Both rows come from the same ten positive frames.

<details>
<summary>Jump to a concept</summary>

- [Begin with the decision unit](#begin-with-the-decision-unit)

- [Confusion counts and operating points](#confusion-counts-and-operating-points)

- [Curves, prevalence and aggregation](#curves-prevalence-and-aggregation)

- [Detection and segmentation](#detection-and-segmentation)

- [Selective prediction and calibration](#selective-prediction-and-calibration)

- [Regression](#regression)

- [Ranking and retrieval](#ranking-and-retrieval)

- [One hand calculation](#one-hand-calculation)

</details>

## Begin with the decision unit

We’re scoring one yes or no per frame. A fire lasting ten frames could instead count as one incident. Pick the unit before counting mistakes or comparing systems.

A 30-second alarm can span 900 frames. A model that fires once near the start has poor frame recall and may still warn the operator in time. Define an incident window, an acceptable delay and whether repeated warnings count as duplicates. Then count matched incidents and false alerts per hour of monitored footage. Changing the unit changes the denominator and the decision you can defend.

## Confusion counts and operating points

Eight true positives and twelve false positives give precision 8/20 = 40%. Two misses give recall 8/10 = 80%. Of the 990 clear frames, 978 stay quiet. Accuracy is (978 + 8)/1,000 = 98.6%.

Draw a table with actual class down the side and prediction across the top. Correct positives and negatives occupy the diagonal. False positives are unnecessary actions and false negatives are missed opportunities. Read down the predicted-positive column for precision and across the actual-positive row for sensitivity, another name for recall.

Specificity is the fraction of negatives left alone. Its complement is the false positive rate. Twenty false alerts per hour is a workload, whose meaning depends on traffic volume. For a model that never alerts, precision has denominator zero. Decide how to display undefined values before aggregating classes.

$$
\mathrm{Accuracy}=\frac{TP+TN}{N},\qquad\mathrm{Precision}=\frac{TP}{TP+FP},\qquad\mathrm{Recall}=\frac{TP}{TP+FN}
$$

$$
\mathrm{Specificity}=\frac{TN}{TN+FP},\qquad\mathrm{FPR}=\frac{FP}{FP+TN}
$$

<a name="start-with-a-case"></a>

## What 97.8% accuracy looks like in an alert inbox

An always-quiet system scores 99% accuracy here. It catches zero fires. For a reviewer who can open twenty messages, a more useful question is how many incidents those twenty messages reveal.

Now increase the false alarms from twelve in the opening example to twenty, keeping eight hits and two misses. Among 990 negative cases, 970 remain quiet. Add the eight hits to obtain 978 correct decisions. A reviewer opens 28 messages and finds eight true events. The code below computes the two ratios the reviewer and the incident owner will care about.

For this inbox the false positive rate (FPR) is 20/990, about 2%. Precision is about 29%. The same twenty mistakes look modest against all negatives and overwhelming against the 28 messages someone must open. The F1 score combines precision P and recall R as 2PR/(P + R), here 16/38 ≈ 0.421. F-beta uses (1 + β²)PR/(β²P + R). Choosing β = 2 gives recall more influence. Neither score charges for review time. For a fixed staffing budget, compare recall at the maximum number of reviews you can afford.

![98% accurate. Still drowning in alerts. 8 correct alerts; 20 false alerts; 2 missed positives](assets/ml-metrics-toy.svg)

```python
tp, fp, fn = 8, 20, 2
precision = tp / (tp + fp)
recall = tp / (tp + fn)
print(round(precision, 3))
print(round(recall, 3))
```

```text
0.286
0.8
```

### Self-check

A system emits 20 alerts, of which 5 are correct. There are 10 real positives in total. What is its precision?

- A. 50%

- B. 20%

- C. 25%

- D. 75%

<details>
<summary>Show answer and explanation</summary>

**C. 25%**

Precision divides correct alerts by all alerts, so 5/20 = 25%. The denominator of 10 real positives is used for recall.

</details>

## Curves, prevalence and aggregation

Sort scores high to low and admit one prediction at a time. Plot precision against recall as the threshold falls. A ROC curve uses false alarms divided by all actual negatives on its horizontal axis. Pooling counts weights busy sites heavily. Averaging site scores gives each site an equal vote.

Rank five predictions from high to low with labels [1, 0, 1, 0, 1]. Keeping one yields precision 1 and recall ⅓. Keeping three yields ⅔ for both. Keeping all yields precision 0.6 and recall 1. Non-interpolated average precision averages precision at the three positive ranks. Other protocols interpolate, so name the convention.

With prevalence π, sensitivity t and false positive rate f, expected precision is πt divided by πt + (1 − π)f. A rarer event can swamp an unchanged classifier with false alarms. Micro averaging pools decisions. Macro averaging gives each class equal weight. A weighted mean uses specified supports. Always show which rare classes contribute.

| Accepted predictions | True positives | False positives | Precision | Recall |
| --- | --- | --- | --- | --- |
| Top 1 | 1 | 0 | 1 | 1/3 |
| Top 3 | 2 | 1 | 2/3 | 2/3 |
| All 5 | 3 | 2 | 3/5 | 1 |

## Detection and segmentation

A box must also land in the right place. Intersection over union divides shared area by total covered area. Match predictions to eligible objects once under the stated protocol. A second box around the same object can be a false alarm. For masks count pixels in the overlap and union.

Suppose two area-100 boxes intersect over 60 pixels. The union is 140 because the overlap was counted twice. IoU is about 0.429. That passes a 0.4 criterion and fails 0.5. Compute overlap using the actual geometry, including orientation for rotated boxes.

Sort detections by confidence and apply the benchmark’s class and one-to-one matching rules. A second detection of an already claimed object usually adds a false positive. There is no natural count of every possible negative box. Report AP with its overlap thresholds and maximum detection count.

For masks, Dice divides twice the intersection by the sum of the two areas. Here it is 0.6. Specify how to handle two empty masks, ignored pixels and whether you pool pixels or average image scores.

$$
\mathrm{IoU}(A,B)=\frac{|A\cap B|}{|A\cup B|}
$$

### Self-check

Two high-overlap predictions refer to the same single labelled truck. Both pass the score threshold. Under score-ordered one-to-one matching, how are they counted?

- A. Two false positives

- B. Two true positives

- C. One true positive and one false positive

- D. One true positive and one false negative

<details>
<summary>Show answer and explanation</summary>

**C. One true positive and one false positive**

The first eligible prediction claims the object. The second is a duplicate prediction, so it counts as a false positive.

</details>

## Selective prediction and calibration

Among predictions near 0.8, about eight in ten should be correct if probabilities are calibrated for that event. If uncertain cases go to people, report coverage, the fraction handled automatically, alongside errors on that fraction.

A model accepts 80 of 100 cases and makes four errors among those accepted. Coverage is 80% and selective risk is 5%. Plot risk as you change coverage and count the remaining twenty cases as human work. For calibration, group examples by predicted probability and compare each group mean with the observed frequency. A Brier score averages squared probability errors. It can improve through better separation even when some groups remain miscalibrated.

## Regression

For signed errors −1 and 3, mean absolute error is 2 and root mean square error is √5. Squaring gives the larger miss more influence.

A constant prediction minimizing mean squared error is the mean. With absolute error a median is optimal. For targets 1, 2 and 30, these choices are 11 and 2. The outlier pulls the mean far away from a typical example. R² compares squared residuals with the variation around the target mean. On held-out data it can be negative. Percentage errors become unstable for targets near zero.

For the errors −1 and 3, MAE averages magnitudes, MSE averages squares to get 5, and RMSE takes the square root to return to the target units. Compare the median absolute error when a few observations dominate the mean. MAPE averages absolute error divided by absolute target size, so even a tiny miss near zero can dominate. When every target is identical, the usual R² denominator vanishes. Flag that slice explicitly.

## Ranking and retrieval

If relevant results appear at ranks two and five, reciprocal rank is ½. Precision at five is 2/5. To compute recall you also need the number of relevant items available.

A search engine may need one usable match or every matching example. Reciprocal rank rewards finding the first quickly. Recall at K rewards recovering the collection. For graded relevance, discounted cumulative gain gives higher ranks more weight, often dividing each gain by log₂(rank + 1). Divide by the ideal ordering’s gain for normalized DCG. Define the policy for queries with no relevant results.

For multiple queries, average the reciprocal ranks to obtain MRR and the average precisions to obtain mAP. Hit rate at K counts the fraction of queries with any relevant result in the first K. For graded labels, one common DCG contribution is (2ʳ − 1)/log₂(k + 1) for relevance r at rank k. With r = 2 this contributes 3 at rank one and 1.5 at rank three. NDCG divides total gain by the best attainable total for that query. Specify tie handling and what happens when that ideal total is zero.

## One hand calculation

Move the smoke threshold high enough to remove six false alarms and two true alarms. You now have six hits in twelve alerts. Precision rose to 50% while recall fell to 60%.

For [1, 0, 1, 0] and exactly two relevant items in the gallery, precision at two is ½ and recall at two is ½. At three they become ⅔ and 1. Reciprocal rank is 1. Average precision is (1 + ⅔)/2 = 5/6. If another relevant item lies outside this shortlist, recall and full-ranking AP must be reconsidered even though the displayed results are identical.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://adamyedidia.files.wordpress.com/2014/11/f_score.pdf](https://adamyedidia.files.wordpress.com/2014/11/f_score.pdf)

- [https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)

- [https://developers.google.com/machine-learning/crash-course/classification/precision-and-recall#:~:text=all%20malignant%20tumors.-,Precision%20and%20Recall%3A%20A%20Tug%20of%20War,-To%20fully%20evaluate](https://developers.google.com/machine-learning/crash-course/classification/precision-and-recall#:~:text=all%20malignant%20tumors.-,Precision%20and%20Recall%3A%20A%20Tug%20of%20War,-To%20fully%20evaluate)

- [https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc](https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc)

- [https://developers.google.com/machine-learning/crash-course/classification/thresholding](https://developers.google.com/machine-learning/crash-course/classification/thresholding)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/12_eval5-metrics/12_eval5-metrics__slides.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/12_eval5-metrics/12_eval5-metrics__slides.pdf)

- [https://queirozf.com/entries/evaluation-metrics-for-ranking-problems-introduction-and-examples](https://queirozf.com/entries/evaluation-metrics-for-ranking-problems-introduction-and-examples)

- [https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html#sklearn.metrics.r2_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html#sklearn.metrics.r2_score)

- [https://scikit-learn.org/stable/modules/model_evaluation.html#mean-absolute-error](https://scikit-learn.org/stable/modules/model_evaluation.html#mean-absolute-error)

- [https://scikit-learn.org/stable/modules/model_evaluation.html#mean-absolute-percentage-error](https://scikit-learn.org/stable/modules/model_evaluation.html#mean-absolute-percentage-error)

- [https://scikit-learn.org/stable/modules/model_evaluation.html#mean-squared-error](https://scikit-learn.org/stable/modules/model_evaluation.html#mean-squared-error)

- [https://scikit-learn.org/stable/modules/model_evaluation.html#median-absolute-error](https://scikit-learn.org/stable/modules/model_evaluation.html#median-absolute-error)

- [https://stats.stackexchange.com/a/7210](https://stats.stackexchange.com/a/7210)

- [https://twitter.com/capeandcode/status/1450666977236713480](https://twitter.com/capeandcode/status/1450666977236713480)

- [https://www.cs.technion.ac.il/users/wwwb/cgi-bin/tr-get.cgi/2019/PHD/PHD-2019-09.pdf](https://www.cs.technion.ac.il/users/wwwb/cgi-bin/tr-get.cgi/2019/PHD/PHD-2019-09.pdf)

</details>

**Try it yourself**

How many more fires does the reviewer miss at the higher threshold, counting one event per positive frame?

<details>
<summary>Check my reasoning</summary>

Two more. Misses rose from two to four, even though the inbox became more precise.

</details>

<!-- trainee-navigation -->
[← Previous — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) · [Next → — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md)
<!-- /trainee-navigation -->
