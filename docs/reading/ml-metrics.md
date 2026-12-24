# Classification, detection, calibration, regression and retrieval

<!-- trainee-navigation -->
[← Previous — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) · [Next → — Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Which smoke alarm deserves the job?

![Over 1,000 frames with ten fires, alarm A catches eight with twelve false alarms. Alarm B never rings.](assets/openings/ml-metrics.svg)

Both alarms watched 1,000 frames. Ten contained smoke. Which alarm has higher accuracy, and which would you hire?

<details>
<summary>Check your prediction</summary>

B wins on accuracy, 99% against 98.6%, by ignoring every fire. If you’re the person on call, which number would you want printed on the box?

</details>

![Raising the threshold removes six false alarms and two real alerts. Both rows come from the same ten positive frames.](assets/alert-counts.svg)

Raising the threshold removes six false alarms and two real alerts. Both rows come from the same ten positive frames.

<details>
<summary>Jump to a concept</summary>

- [A frame, a fire and a warning are three different counting units](#begin-with-the-decision-unit)

- [Precision counts useful alerts. Recall counts fires found](#confusion-counts-and-operating-points)

- [97.8% accuracy can still mean 20 false alerts out of 28](#start-with-a-case)

- [Lowering the threshold can move precision in either direction](#curves-prevalence-and-aggregation)

- [Detection AP rewards new matches and penalizes early duplicates](#detection-and-segmentation)

- [Calibration asks whether eight in ten predictions at 80% are right](#calibration)

- [Squared error gives large misses more weight](#regression)

- [MRR rewards the first useful result](#ranking-and-retrieval)

- [A search with no result contributes zero to MRR](#one-hand-calculation)

</details>

<a name="begin-with-the-decision-unit"></a>

## A frame, a fire and a warning are three different counting units

The smoke alarm wins a medal for silence. Let’s see exactly how. Ten of a thousand frames contain smoke. Alarm B rejects every frame. Its 990 correct rejections buy it 99% accuracy and it misses every warning.

| 30 seconds | What gets counted? |
| --- | --- |
| At 30 fps | 900 frames |
| Incident log | 1 fire |
| One early warning | 1 alert |

Before fixing the metric, decide what a warning is. A thirty-second fire can span 900 frames. One early alert could be excellent incident detection and dreadful frame recall. Define the incident window, acceptable delay and duplicate policy. For the next calculation stick to one decision per frame.

<a name="confusion-counts-and-operating-points"></a>

## Precision counts useful alerts. Recall counts fires found

Alarm A catches eight of ten and sends twelve extra messages. Put the actual condition down the side of a grid and the decision across the top. Complete the missing cells by subtraction.

![Read down the alert column for precision and across the smoke row for recall.](assets/worked/ml-metrics-0.svg)

Read down the alert column for precision and across the smoke row for recall.

Follow the alert column. Of twenty messages, eight are useful. That’s precision. Now follow the smoke row. Of ten positive frames, eight triggered an alert. That’s recall, also called sensitivity. True positives (TP) occupy their intersection. False positives (FP) fill the rest of the column and false negatives (FN) the rest of the row. The remaining 978 are true negatives (TN).

$$
\mathrm{Accuracy}=\frac{TP+TN}{N},\qquad\mathrm{Precision}=\frac{TP}{TP+FP},\qquad\mathrm{Recall}=\frac{TP}{TP+FN}
$$

Turn to the row of 990 clear frames. Specificity asks how many stayed quiet. Its complement, the false positive rate, asks how many rang.

$$
\mathrm{Specificity}=\frac{TN}{TN+FP},\qquad\mathrm{FPR}=\frac{FP}{FP+TN}
$$

An operator asking about false alarms per hour needs a time denominator. If the model never rings, precision divides by zero. Tell readers how you report undefined cases.

<a name="start-with-a-case"></a>

## 97.8% accuracy can still mean 20 false alerts out of 28

Now make the alarm a little noisier. Keep eight hits and two misses but increase the false positives to twenty. You have 970 correct rejections. Add the eight hits and the system is right 978 times. At the inbox, though, you’ll open 28 messages for eight real events.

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

A false positive rate of 20/990, about 2%, coexists with precision below 29%. Both numbers are honest. They answer different questions. F1 combines precision P and recall R as 2PR/(P + R), here 16/38. F-beta uses (1 + β²)PR/(β²P + R). Choose β above one to give recall more influence. Neither measure knows how long it takes you to open a message.

![97.8% accurate. Still drowning in alerts. 8 correct alerts; 20 false alerts; 2 missed positives](assets/ml-metrics-toy.svg)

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

## Lowering the threshold can move precision in either direction

Sort five alerts from strongest to weakest. Their true labels are [1, 0, 1, 0, 1]. Lower the threshold one item at a time. A true alert increases recall. A false one leaves recall alone and pulls precision down. Trace those steps before running the loop.

![At ranks two and four precision drops while recall stays fixed. Horizontal positions are accepted counts.](assets/worked/ml-metrics-1.svg)

At ranks two and four precision drops while recall stays fixed. Horizontal positions are accepted counts.

```python
labels = [1, 0, 1, 0, 1]
hits = 0
for k, y in enumerate(labels, 1):
    hits += y
    print(k, round(hits/k, 2), round(hits/sum(labels), 2))
```

```text
1 1.0 0.33
2 0.5 0.33
3 0.67 0.67
4 0.5 0.67
5 0.6 1.0
```

Non-interpolated average precision takes the mean of precision at the three positive ranks. Check the interpolation rule when comparing published results. A ROC curve instead puts false positive rate on the horizontal axis and sensitivity on the vertical.

Suppose the event frequency is π, sensitivity t and false positive rate f. Out of one unit of traffic, πt produces real alerts and (1 − π)f produces false ones. Precision is the former divided by their sum. Change the neighbourhood’s fire rate and the inbox changes even if t and f stay fixed. Micro averaging pools counts. Macro averaging gives each class a vote. Report which rare classes were included.

| Accepted predictions | True positives | False positives | Precision | Recall |
| --- | --- | --- | --- | --- |
| Top 1 | 1 | 0 | 1 | 1/3 |
| Top 3 | 2 | 1 | 2/3 | 2/3 |
| All 5 | 3 | 2 | 3/5 | 1 |

<a name="detection-and-segmentation"></a>

## Detection AP rewards new matches and penalizes early duplicates

A detector has another way to be wrong. It can recognize the car and point beside it. Two boxes of area 100 overlap by 60. Their union is 100 + 100 − 60 because the overlap was counted twice. The resulting overlap fraction is about 0.429.

![The second detection hits the first car again. Precision drops to one half while recall stays at one half.](assets/atlas/10-4.svg)

$$
\mathrm{IoU}(A,B)=\frac{|A\cap B|}{|A\cup B|}
$$

It passes a 0.4 cutoff and fails at 0.5. Use the right geometry for rotated boxes and masks. Match predictions in descending confidence under the benchmark’s class and one-to-one rules. A second claim on the same object can become a false positive. There’s no natural count of every possible negative box, so a frame-level false positive rate doesn’t carry over automatically.

### A duplicate spends a prediction without increasing recall

Two cars, A and B, are labelled. Read the predictions from highest to lowest score. The first box matches A. The second also covers A. The third matches B. At a fixed intersection over union (IoU) threshold of 0.5, each car gets credit once.

| Score | Decision | Precision | Recall |
| --- | --- | --- | --- |
| 0.96 | A found | 1 | ½ |
| 0.90 | Duplicate A | ½ | ½ |
| 0.72 | B found | ⅔ | 1 |

Each new find buys half a unit of recall. Multiply each gain by precision there and add. Non-interpolated average precision (AP) is ½ × 1 + ½ × ⅔ = 5/6. If B never appears, AP is ½. A missed object still counts in the denominator. Move the duplicate below B and AP reaches 1, even though the final list still contains a mistake.

For mean AP (mAP), state which classes and overlap thresholds you average over. Some benchmarks interpolate the precision–recall curve on a fixed grid. Use the benchmark evaluator for comparisons and this three-box trace to check duplicate handling.

For masks, Dice divides twice the intersection by the sum of the areas. Return to the two regions of area 100 with 60 pixels in common. Dice is 120/200 = 0.6. State what happens when both masks are empty, how ignored pixels are treated and whether you average images or pool pixels.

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

<a name="calibration"></a>

## Calibration asks whether eight in ten predictions at 80% are right

Calibration asks whether predictions mean what their numbers promise. A model calls every alert on a foggy night 80% likely to be real. Six out of ten turn out to be real. Should we rewrite the model tonight? Ten observations leave room for luck, especially if all ten came from one camera. Repeat the check across independent nights and report how many observations went into each group.

![At nominal probability 0.8, eight positives out of ten match the forecast and five fall short.](assets/atlas/10-5.svg)

If an answer is labelled 80% confident, look across many such answers. Were about eight in ten correct? Compare observed frequency with average confidence in each bin. A Brier score averages squared probability errors. It can improve when ranking improves even if one region of the reliability plot gets worse.

<a name="regression"></a>

## Squared error gives large misses more weight

For errors −1 and 3, mean absolute error (MAE) is 2. Mean squared error (MSE) is 5, and its square root (RMSE) restores the original units. Decide which mistake hurts. For targets 1, 2 and 30, predicting the median 2 minimizes absolute loss. Predicting the mean 11 minimizes squared loss.

| Residual | −1 | +3 | Mean loss |
| --- | --- | --- | --- |
| Absolute | 1 | 3 | 2 |
| Squared | 1 | 9 | 5 |

Compare median absolute error if a few huge misses dominate. Percentage error (MAPE) divides by target size, so near-zero targets are treacherous. R² compares squared error against predicting the evaluation mean. It can go negative, and a constant target leaves the usual denominator zero.

<a name="ranking-and-retrieval"></a>

## MRR rewards the first useful result

Imagine finding one usable tile at rank two. Its reciprocal rank is ½ even if twenty more useful tiles follow. For three searches with first matches at positions two, four and nowhere in the first ten, mean reciprocal rank (MRR) at ten is (½ + ¼ + 0)/3 = ¼. Keep the same cutoff and tie rule when comparing systems.

| Query | A | B | C |
| --- | --- | --- | --- |
| First useful rank | 2 | 4 | miss |
| Credit | ½ | ¼ | 0 |

Move the fourth-place tile to first. The mean rises to ½. Add five useful tiles below it and the score stays put. Ask whether your user needs one example or a whole collection before choosing this measure.

<a name="one-hand-calculation"></a>

## A search with no result contributes zero to MRR

Three searches return a first useful item at ranks 1, 3 and 6. Their reciprocal ranks sum to 1½, so MRR is ½. Now stop after five results. The last query earns zero and stays in the denominator. The new mean is (1 + ⅓ + 0)/3 ≈ 0.444. Dropping failed searches would make the system look better precisely when it disappoints someone.

| Cutoff | A | B | C | MRR |
| --- | --- | --- | --- | --- |
| Top 6 | 1 | ⅓ | ⅙ | 0.500 |
| Top 5 | 1 | ⅓ | 0 | 0.444 |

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
