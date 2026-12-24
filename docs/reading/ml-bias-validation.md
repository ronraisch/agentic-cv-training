# Bias, variance, dataset shift and trustworthy validation

<!-- trainee-navigation -->
[← Previous — Learning paradigms, probability, estimation and linear models](ml-foundations.md) · [Next → — Classification, detection, calibration, regression and retrieval](ml-metrics.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Spot the leak before the model does.

![Two training photos and one test photo show successive frames of the same car at the same junction, just 40 ms apart.](assets/openings/ml-bias-validation.svg)

You need to predict how well a classifier will work at a new junction. Is this a fair test?

<details>
<summary>Check your prediction</summary>

The split held out a frame. It gave the model the same car, camera and junction during training. To test a new camera, keep every frame from that camera together.

</details>

Companion lab: [Evaluation and ML](../../labs/research/03-evaluation-ml.md).

<details>
<summary>Jump to a concept</summary>

- [A model intercept, systematic error and biased sampling are different problems](#three-meanings-of-bias)

- [Bias shifts the average prediction. Variance spreads predictions apart](#bias-and-variance-in-prediction)

- [Reviewing only alerts hides the detector’s misses](#how-datasets-acquire-bias)

- [New weather, new class frequencies and new rules change different distributions](#shift-and-drift)

- [Split by camera to test a new camera](#split-by-the-actual-independence-unit)

- [The skyline alone can predict the label in a leaky split](#start-with-a-case)

- [A hundred adjacent frames give less evidence than a hundred independent trials](#uncertainty-and-comparison)

- [Audit split membership before trusting a score gain](#what-an-honest-comparison-leaves-visible)

</details>

<a name="three-meanings-of-bias"></a>

## A model intercept, systematic error and biased sampling are different problems

A model gets tomorrow’s junction wrong because it has never seen that junction. A teammate blames “bias.” Before changing a line, ask which of three things they mean.

| Question | What to inspect |
| --- | --- |
| Where does the line start? | intercept |
| Do we miss low every time? | systematic error |
| Who never entered the data? | sampling bias |

The intercept is a constant in the model, often called a bias parameter. An estimator has statistical bias when its average prediction across repeated training sets misses the target systematically. And if cameras only cover busy roads, the collection procedure itself favours high counts. An intercept, an average error and a sampling process call for three different experiments.

<a name="bias-and-variance-in-prediction"></a>

## Bias shifts the average prediction. Variance spreads predictions apart

Freeze one test image and train the model on five different samples. Plot its five predicted vehicle counts. Do they land in a tight group around the wrong number, or wander all over the place?

![The top predictions are consistently low. The lower ones average ten but move around much more.](assets/worked/ml-bias-validation-0.svg)

The top predictions are consistently low. The lower ones average ten but move around much more.

The distance from the average to the target measures bias. The spread around that average tells you about variance. To see why they add under squared loss, write a prediction error as a deviation from the average prediction plus the average prediction’s deviation from the true mean. When you square and average, the cross term vanishes because the deviations sum to zero. Independent, zero-mean observation noise adds its own variance.

Plot training and validation error against training size. Two high curves that approach each other suggest checking features and noisy targets. A low training curve and a high validation curve suggest sensitivity to the sample. Repeat the split before diagnosing either from one plot.

### Self-check

A high-degree model fits training prices closely but performs poorly on independent sales from the same population. Which explanation should you investigate first?

- A. The model may be fitting details specific to the training sample

- B. The model must have high approximation bias

- C. The true targets have no variation

- D. The validation loss is part of the training objective

<details>
<summary>Show answer and explanation</summary>

**A. The model may be fitting details specific to the training sample**

A large gap under comparable sampling is consistent with overfitting. Check the split and data first, then compare a simpler or more strongly regularized fit.

</details>

<a name="how-datasets-acquire-bias"></a>

## Reviewing only alerts hides the detector’s misses

Follow a missed car through the annotation process. If only detector alerts reach the reviewer, a car that never triggered an alert cannot become a labelled miss. That’s selection bias. If the reviewer sees the model’s guess and tends to agree with it, measurement has changed too. If you publish just the best of twenty runs, reporting creates a third distortion.

| Review source | Alerts | Silent misses |
| --- | --- | --- |
| Alerts only | visible | invisible |
| Random frames | visible | visible |

Draw a random sample from raw footage, hide the model’s answers from a second reviewer and record the runs that failed. Each intervention tests a different link in the chain.

<a name="shift-and-drift"></a>

## New weather, new class frequencies and new rules change different distributions

Imagine three changes at the same junction. It rains more often. More of the vehicles are buses. The city changes its definition of illegal parking.

| What shifted? | Example |
| --- | --- |
| Inputs | more rain |
| Class frequency | more buses |
| Label rule | new stop duration |

The idealized case where the mix of x changes while P(y given x) stays fixed is covariate shift. A change in class frequencies while P(x given y) stays fixed is label shift. When the same evidence now demands a different answer, the conditional rule has changed. That’s concept drift. Real changes can mix them. An input histogram alone can’t tell you whether the label rule still holds.

<a name="split-by-the-actual-independence-unit"></a>

## Split by camera to test a new camera

Read the filenames in this split. Which part of each ID survives the split?

![Frame splitting shares backgrounds across train and test. Holding out a camera keeps them separate.](assets/atlas/9-4.svg)

```python
train = ["east/001", "north/013"]
test = ["east/002", "south/003"]
def sites(records):
    return {r.split("/")[0] for r in records}
print(sorted(sites(train) & sites(test)))
```

```text
['east']
```

The intersection contains the same camera. Stratification can balance positives and negatives while leaving that overlap untouched. For a claim about a new site, split by site. For a claim about next week, split by time and remove overlapping windows. Fit scaling, imputation and dimensionality reduction inside each training fold.

If there are few cameras, rotate the held-out camera and report each result. When the only bus examples come from one site, grouping exposes a real gap in the data. Shuffling hides it. Use an outer split or untouched test set to evaluate choices made during tuning.

<a name="start-with-a-case"></a>

## The skyline alone can predict the label in a leaky split

Suppose almost every vehicle stops at camera A and almost none stop at camera B. A model that recognizes the skyline can look like an astonishingly good motion detector. Give it just the background. If it still wins, the scene deserves some credit.

Compare a new site under similar weather and traffic. A drop on new footage alone doesn’t prove which shortcut the model learned. The background control provides a much sharper test.

![Your model recognizes the camera. Random frame split; Camera shortcut; Split by source](assets/ml-bias-validation-toy.svg)

### Self-check

A motion classifier will run on previously unseen cameras. Which validation design targets that use?

- A. Evaluate only the easiest training videos

- B. Put nearby frames in different sets

- C. Normalize using all cameras before splitting

- D. Hold out whole cameras and fit preprocessing on training cameras

<details>
<summary>Show answer and explanation</summary>

**D. Hold out whole cameras and fit preprocessing on training cameras**

Grouping by camera tests generalization to unseen installations and keeps validation information out of fitted preprocessing.

</details>

<a name="uncertainty-and-comparison"></a>

## A hundred adjacent frames give less evidence than a hundred independent trials

For n independent yes-or-no outcomes with success probability p, the standard deviation of the observed fraction is $\sqrt{\frac{p(1-p)}{n}}$. At 80% across 100 independent outcomes that’s 0.04. A rough normal interval reaches about eight percentage points on either side. Use a binomial interval suited to the problem near zero or one.

| 100 observations | Independent groups |
| --- | --- |
| 100 separate drives | 100 drives |
| 100 adjacent frames | 1 drive |

Now replace the hundred trials with a hundred neighbouring frames. The formula’s independence assumption just broke. Resample whole recordings, keep both models’ results paired and recompute the difference on each bootstrap draw. Ten thousand draws from three sites still give you three sites.

<a name="what-an-honest-comparison-leaves-visible"></a>

## Audit split membership before trusting a score gain

Hand a colleague one row per source with dates, class counts and split membership. Can they find a repeated recording, a near-identical crop or a test example that influenced threshold selection? Record individual gains and losses alongside the average. In the opening picture the answer to “what did the model generalize to?” was forty milliseconds. Make your final claim just as specific.

| Source audit | Train | Test |
| --- | --- | --- |
| Camera A | 180 frames | 0 |
| Camera B | 42 frames | 18 frames |

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://scott.fortmann-roe.com/docs/BiasVariance.html](http://scott.fortmann-roe.com/docs/BiasVariance.html)

- [http://www.r2d3.us/visual-intro-to-machine-learning-part-1/](http://www.r2d3.us/visual-intro-to-machine-learning-part-1/)

- [http://www.r2d3.us/visual-intro-to-machine-learning-part-2/](http://www.r2d3.us/visual-intro-to-machine-learning-part-2/)

- [https://abhishek-reddy.medium.com/detecting-and-managing-data-distribution-shifts-in-the-mlops-lifecycle-for-machine-learning-models-1ea33ce84c3c](https://abhishek-reddy.medium.com/detecting-and-managing-data-distribution-shifts-in-the-mlops-lifecycle-for-machine-learning-models-1ea33ce84c3c)

- [https://datascience.stackexchange.com/questions/32264/what-is-the-difference-between-bootstrapping-and-cross-validation](https://datascience.stackexchange.com/questions/32264/what-is-the-difference-between-bootstrapping-and-cross-validation)

- [https://daviddalpiaz.github.io/r4sl/biasvariance-tradeoff.html](https://daviddalpiaz.github.io/r4sl/biasvariance-tradeoff.html)

- [https://developers.google.com/machine-learning/crash-course/fairness/types-of-bias](https://developers.google.com/machine-learning/crash-course/fairness/types-of-bias)

- [https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets#additional_problems_with_test_sets](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets#additional_problems_with_test_sets)

- [https://developers.google.com/machine-learning/crash-course/overfitting/imbalanced-datasets](https://developers.google.com/machine-learning/crash-course/overfitting/imbalanced-datasets)

- [https://developers.google.com/machine-learning/crash-course/overfitting/overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/08_model-eval-1/08-model-eval-1-intro__notes.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/08_model-eval-1/08-model-eval-1-intro__notes.pdf)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/09_eval2-ci/09-eval2-ci__notes.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/09_eval2-ci/09-eval2-ci__notes.pdf)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/10_eval3-cv/10-eval3-cv__notes.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/10_eval3-cv/10-eval3-cv__notes.pdf)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/11_eval4-algo/11-eval4-algo__notes.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/11_eval4-algo/11-eval4-algo__notes.pdf)

- [https://medium.com/data-science/understanding-the-bias-variance-tradeoff-165e6942b229](https://medium.com/data-science/understanding-the-bias-variance-tradeoff-165e6942b229)

</details>

**Try it yourself**

Does holding out cars from one camera prove transfer to new cameras?

<details>
<summary>Check my reasoning</summary>

No. It tests unseen cars against a familiar background. Hold out the entire camera to examine transfer.

</details>

<!-- trainee-navigation -->
[← Previous — Learning paradigms, probability, estimation and linear models](ml-foundations.md) · [Next → — Classification, detection, calibration, regression and retrieval](ml-metrics.md)
<!-- /trainee-navigation -->
