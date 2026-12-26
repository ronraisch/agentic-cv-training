# Classification, detection, regression, ranking and selective prediction

<!-- trainee-navigation -->
[← Previous — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) · [Next → — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Your reviewer can check six alerts per shift. Five events deserve attention. Can you catch all five without exceeding the budget? Follow the alerts from a ranked list to a queue, then see what breaks when two alerts point to the same truck.

<details>
<summary>Jump to a concept</summary>

- [Decide whether one mistake means a frame, an event or an object](#begin-with-the-decision-unit)

- [Precision counts useful alerts. Recall counts recovered events.](#confusion-counts-and-operating-points)

- [Sweeping the threshold traces precision against recall](#curves-prevalence-and-aggregation)

- [Detection adds a second test — does the box match an unclaimed object?](#detection-and-segmentation)

- [Does a score of 0.8 mean eight successes in ten?](#selective-prediction-and-calibration)

- [Regression makes the size of a miss count](#regression)

- [Retrieval rewards finding the first useful match early](#ranking-and-retrieval)

- [Three ranks become one mean reciprocal rank](#one-hand-calculation)

</details>

<a name="begin-with-the-decision-unit"></a>

## Decide whether one mistake means a frame, an event or an object

The alert example treats each case as one binary decision. Detection changes that unit: one image may contain many objects and many proposed boxes. Video can change it again, because the useful output may be a track or an event rather than a frame. Before comparing numbers, the evaluation needs to say which of these decisions it counts, how predictions match labels and which cases are excluded. Failed samples matter too: silently dropping them can make a broken pipeline look better.

<a name="confusion-counts-and-operating-points"></a>

## Precision counts useful alerts. Recall counts recovered events.

### Work through one page of alerts

Imagine a reviewer receives 20 camera events. Five really show a vehicle entering a restricted area. At your current threshold the system flags six events. Four are real violations and two are false alarms. One real violation stays below the threshold. The remaining thirteen events are correctly ignored.

Precision asks what fraction of the six alerts the reviewer can use. Here it is 4/6. Recall asks what fraction of the five violations reached the reviewer. Here it is 4/5. Accuracy is 17/20 because it includes the thirteen correctly ignored events. Each denominator comes from a different question.

Suppose lowering the threshold sends the missed violation and four other events to the reviewer. You now catch all five violations but send eleven alerts, so precision falls to 5/11. This is an operating point. The right choice depends on how costly missed events are and how many alerts a reviewer can check. Repeating the count across thresholds gives the points behind a precision–recall curve.

TP and TN are correct positive and negative predictions; FP and FN are the two errors. Let *N* be the number of evaluated examples.

```math
\mathrm{Accuracy}=\frac{TP+TN}{N},\qquad\mathrm{Precision}=\frac{TP}{TP+FP},\qquad\mathrm{Recall}=\frac{TP}{TP+FN}
```

```math
\mathrm{Specificity}=\frac{TN}{TN+FP},\qquad\mathrm{FPR}=\frac{FP}{FP+TN}
```

Recall is also called sensitivity. FPR is the false positive rate. False alarm rate is ambiguous in practice: it can mean FPR or a count per image/hour/area. State which is meant. Undefined ratios need an explicit convention rather than an unnoticed default.

Could we win on accuracy by switching the detector off? Try it on the next shift.

<a name="start-with-a-case"></a>

## What 97.8% accuracy looks like in an alert inbox

Imagine 1,000 cases containing ten real positives. The system finds eight, misses two and raises twenty false alarms. It correctly ignores 970 cases, so accuracy is (970 + 8)/1,000 = 97.8%. Its false positive rate is 20/990 ≈ 2%. Turn it off and accuracy rises to 99% while recall falls to zero. Precision now has a zero denominator.

![98% accurate. Still drowning in alerts. 8 correct alerts; 20 false alerts; 2 missed positives](assets/ml-metrics-toy.svg)

Someone reviewing its 28 alerts sees a different picture: only eight are useful. Precision is about 29%, while recall is 80%. Both describe this system correctly; they answer different operational questions. A reviewer may care about alert workload, while an analyst searching for rare objects may care more about misses.

```python
tp, fp, fn = 8, 20, 2
precision = tp / (tp + fp)
recall = tp / (tp + fn)
print(round(precision, 3))
print(round(recall, 3))
```

This prints:

```text
0.286
0.8
```

The denominators encode two different questions: how useful are the alerts, and how many real positives did we find? These toy denominators are nonzero.

The F1 score combines precision P and recall R using their harmonic mean, 2PR/(P+R). Here that gives 2 × 8/(2 × 8 + 20 + 2) ≈ 0.42. F-beta gives recall more weight when beta exceeds one. Neither counts true negatives or tells you whether 28 alerts will fit into a shift.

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

<a name="curves-prevalence-and-aggregation"></a>

## Sweeping the threshold traces precision against recall

One threshold gives one operating point, like the 28 alerts in the example. Sweeping the threshold gives a broader picture. A ROC curve plots true-positive rate against false-positive rate; ROC AUC summarizes ranking across positive/negative pairs. It does not describe probability calibration or guarantee a useful point at the required false-alarm budget. A precision–recall curve focuses on the yield and coverage of positive predictions. Its baseline depends on positive prevalence, so PR scores from different populations need care when compared.

Lowering a threshold cannot reduce recall for a fixed score list, while precision need not change monotonically at every step. Average precision sums precision weighted by recall increments under one common convention. Trapezoidal PR area, interpolated AP and detection benchmark AP may differ. Record the implementation and tie handling.

### Can a classifier miss every truck and still get 80% recall?

| Actual class | Predicted car | Predicted truck |
| --- | --- | --- |
| Car | 8 | 1 |
| Truck | 1 | 0 |

Read across each row. Its total is the class **support**, the number of true examples. We found eight of nine cars and zero of one truck. **Macro recall** gives each class one vote, so (8/9 + 0/1) / 2 = 4/9. **Micro recall** pools the counts first, giving (8 + 0) / (9 + 1) = 80%.

Weighting the class recalls by their support gives the same 80%. Does that shortcut work for precision? The model called nine vehicles cars and one a truck. Here the predicted totals happen to match the actual totals. Change the lone truck prediction to car. Car precision becomes 9/10. With undefined truck precision set to zero, support-weighted precision becomes 0.9 × 0.9 = 0.81 while micro precision is 9/10.

### Calculate two points on the same precision–recall curve

Take five predictions sorted by descending score. Their labels in that order are positive, negative, positive, negative, positive. There are three positives in total. A threshold accepting only the highest score gets precision 1 and recall 1/3. A threshold accepting the top three gets two true positives and one false positive, so precision is 2/3 and recall is 2/3. Accepting all five gets precision 3/5 and recall 1. A threshold changes which predictions count as decisions while the ordering stays fixed. That answers our opening question. If the first six alerts include only four of five violations, no threshold on the same strict ordering can catch all five within six reviews. We need a better order or more reviewers.

| Accepted predictions | True positives | False positives | Precision | Recall |
| --- | --- | --- | --- | --- |
| Top 1 | 1 | 0 | 1 | 1/3 |
| Top 3 | 2 | 1 | 2/3 | 2/3 |
| All 5 | 3 | 2 | 3/5 | 1 |

![Positive ranks are 1, 3 and 5. Negative ranks cut precision without changing recall.](assets/ml-metrics-experiment.svg)

Each column includes all alerts to its left. At ranks two and four the queue grows but recall stays flat. These columns receive zero weight when we sum precision over gains in recall.

Top 3 · 2 true, 1 false · precision 0.667 · recall 0.667

Each additional positive increases recall by 1/3 here. Average precision with the step-wise convention is therefore `(1 + 2/3 + 3/5) / 3 ≈ 0.756`. Interpolated AP definitions used by detection benchmarks can differ. Reporting a number without its convention makes comparisons hard to reproduce.

```python
hits = [1, 0, 1, 0, 1]
found = 0
area = 0
for rank, hit in enumerate(hits, start=1):
    found += hit
    if hit:
        area += (found / rank) / sum(hits)
assert round(area, 3) == .756
print(round(area, 3))
```

Swap ranks two and three. The final queue still has three hits in five, but average precision rises to (1 + 1 + 0.6)/3 ≈ 0.867. In this calculation the list contains every positive. For a detector, a missing proposal can leave a real object outside the list entirely. Divide by the number of labeled objects when measuring recall. If there are none, specify how that case enters the evaluation.

<a name="detection-and-segmentation"></a>

## Detection adds a second test — does the box match an unclaimed object?

Intersection over union measures the overlap between predicted region *A* and labeled region *B*.

```math
\mathrm{IoU}(A,B)=\frac{|A\cap B|}{|A\cup B|}
```

Match detections to ground truth using a declared class and overlap rule, generally one-to-one, then accumulate TP/FP as confidence decreases. A second prediction of an already matched object is normally a duplicate FP. Detection has no obvious count of all background TN boxes, so generic binary FPR is not automatically meaningful. AP at IoU 0.5 and AP averaged over several IoUs answer different localization questions. Horizontal boxes, oriented boxes and masks require the appropriate overlap geometry.

For segmentation, suppose a mask marks 12 pixels and the label contains 10. Eight are shared. Pixel IoU is 8/(12 + 10 − 8) = 8/14. Dice counts shared pixels twice and divides by the sum of mask sizes, giving 16/22. Both summarize set overlap. Other measures such as boundary metrics and object-level recall reveal other failure modes. A large background or large object can dominate a pooled metric. State whether averaging is per pixel, per image, per class or per instance. Incomplete annotation complicates FP counts and may need ignored regions or audited subsets.

### One object can produce two detections

Suppose an image has one labelled truck and two predictions of that truck. The first has score 0.9 and overlaps the label well. The second has score 0.8 and also overlaps it well. Under the usual one-to-one matching rule the first can claim the object and become a true positive. The second is a duplicate and counts as a false positive. Accepting both therefore gives precision 1/2 and recall 1 on this image. The geometry of the boxes and the ranking of their scores both affect the evaluation.

Changing the overlap threshold can turn a candidate match into a miss. Changing the score threshold can remove the duplicate without changing overlap at all. These are two different knobs. When comparing a localization change, hold the matching rule fixed. When comparing rescoring, hold the detector outputs and matching geometry fixed and examine what the changed ordering does.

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

### Why a stricter overlap test can change which box gets credit

![Two contained boxes cover 12 and 17 of the same 20 width units, at equal height.](assets/ml-metrics-evidence.svg)

The full rectangle is the labeled truck in each row. Each proposal lies inside it and spans its height, so the matching fraction is simply covered width divided by 20. The more confident box covers less.

Give those two proposals overlaps of 0.60 and 0.85 with the truck. With a cutoff of 0.50, the first earns credit. At 0.75 the first fails and the second succeeds. Both runs finish at precision ½ and recall 1. Stepwise AP drops from 1 to ½ because the only rise in recall now occurs at rank two. If the reviewer sees just one prediction, that difference is the whole result.

<a name="selective-prediction-and-calibration"></a>

## Does a score of 0.8 mean eight successes in ten?

Suppose ten alerts each scored 0.8 and only six proved correct. The observed frequency is 0.6. A small batch can fluctuate, so repeat the check with enough independent cases in each score band. If a policy sends uncertain examples for review and accepts the rest automatically, count errors in the automatic decisions and report the number sent to review. Rejecting everything would leave no automatic decisions to evaluate.

If a downstream decision uses a score as a probability, ranking is only part of the story. Calibration asks whether predicted probabilities agree with observed frequencies. A reliability plot puts our group at (0.8, 0.6), below the diagonal where prediction equals frequency. The binary Brier score averages squared probability errors. Here it is (6 × 0.2² + 4 × 0.8²)/10 = 0.28. Log loss penalizes confident mistakes especially heavily. Binning affects reliability diagrams and expected calibration error. A model can rank every positive above every negative while still assigning poor probabilities, so calibration needs separate or cross-fitted data and another check after distribution shift.

<a name="regression"></a>

## Regression makes the size of a miss count

One vehicle counter misses by 0, 0 and 6 cars. Another misses by 2, 2 and 2. Both average two cars of absolute error, yet their mean squared errors are 12 and 4 cars squared. A single large miss may matter if six uncounted vehicles overflow the waiting area.

MAE averages absolute residuals; MSE averages squared residuals and penalizes large errors strongly; RMSE restores target units. Median absolute error is resistant to a few extreme residuals. MAPE divides absolute error by target magnitude and is problematic near zero. R-squared compares squared error with predicting the evaluation-set mean and can be negative. Constant targets need a defined convention. Report units, residual distributions and relevant slices alongside a scalar.

<a name="ranking-and-retrieval"></a>

## Retrieval rewards finding the first useful match early

What does mean reciprocal rank (MRR) measure? Imagine searching for a matching aerial tile. The first useful result is second, so the query earns 1/2. A first-place match earns 1 and a search with no match earns 0. Average these three scores to get (0.5 + 1 + 0)/3 = 0.5.

Would finding another relevant tile at rank four change the score? No. MRR only cares about the first useful result. State how many results you searched and apply the same cutoff to every model.

<a name="one-hand-calculation"></a>

## Three ranks become one mean reciprocal rank

Try ranks 1, 3 and 6. Their reciprocals sum to 1.5, so the mean is 0.5.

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

<!-- trainee-navigation -->
[← Previous — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) · [Next → — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md)
<!-- /trainee-navigation -->
