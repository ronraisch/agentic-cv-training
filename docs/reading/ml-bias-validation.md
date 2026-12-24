# Bias, variance, dataset shift and trustworthy validation

<!-- trainee-navigation -->
[← Previous — Learning paradigms, probability, estimation and linear models](ml-foundations.md) · [Next → — Classification, detection, regression, ranking and selective prediction](ml-metrics.md)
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

- [Three meanings of bias](#three-meanings-of-bias)

- [Bias and variance in prediction](#bias-and-variance-in-prediction)

- [How datasets acquire bias](#how-datasets-acquire-bias)

- [Shift and drift](#shift-and-drift)

- [Split by the actual independence unit](#split-by-the-actual-independence-unit)

- [Uncertainty and comparison](#uncertainty-and-comparison)

- [What an honest comparison leaves visible](#what-an-honest-comparison-leaves-visible)

</details>

## Three meanings of bias

Bias can mean a constant added to a model score, a systematic estimation error, or a distortion in who gets represented. A camera facing only the sunny lane creates the third kind even if the model has no intercept.

Suppose a counter always predicts two cars too many. That is a systematic estimation error. Its learned intercept could be negative if the feature contributions already overshoot. If reviewers label only crowded scenes, the data collection itself favours high counts. Changing the intercept, changing the estimator and sampling new scenes address different causes. Diagnose each with a separate comparison.

## Bias and variance in prediction

Imagine training on many fresh datasets. If the average prediction misses the target, that’s statistical bias. If predictions jump around between datasets, that’s variance. Under squared loss the expected error separates into squared bias, variance and irreducible noise.

Fix one input and imagine many training samples. Write each prediction error as its deviation from the average prediction plus the average prediction’s deviation from the true conditional mean plus observation noise. Under independent zero-mean test noise the cross terms vanish in expectation. The remaining terms are variance, squared bias and noise variance.

Plot training and validation error against training size. Both high and close suggests an inadequate representation or noisy target. Very low training error and a large validation gap suggests sensitivity to the sample. Repeat across splits before deciding whether more data or a different model is likely to help.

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

## How datasets acquire bias

Review how an example gets into the table. If only detector alerts reach annotators, missed objects rarely acquire labels. Randomly splitting that table preserves the blind spot.

Follow an event from occurrence to the final report. A camera installed only near busy roads selects which events enter the sample. A reviewer who sees the model answer may lean toward confirming it. A team that publishes only successful runs distorts the evidence again. Separate selection, measurement and reporting bias. Blind a subset of labels and sample raw footage independently of detector alerts.

## Shift and drift

Compare training and deployment. New weather changes the inputs. More traffic changes class frequencies. A new definition of illegal parking changes what the same image should mean. Each calls for a different investigation.

Write the joint distribution as P(x)P(y given x). Covariate shift changes the input mix while the conditional rule holds. Label shift changes class proportions while the distribution of inputs within a class stays fixed. Concept drift changes the conditional rule. Comparing input histograms can reveal the first warning signs, but a new labelled sample is needed to test whether the decision rule still works.

## Split by the actual independence unit

Write down what will be new tomorrow. Hold out whole cameras for a new-site claim, or later time periods for a forecasting claim. Compute normalization and select settings inside the training portion.

Twelve clips from each camera can be stratified to preserve class frequencies and still leak nearly identical backgrounds. Group by the unit that must generalize. If there are too few sites for a stable fixed split, rotate the held-out site and show the spread. A class seen at only one site creates a genuine coverage problem that shuffling cannot solve.

Fit imputation, feature scaling and dimensionality reduction separately inside each training fold. If you choose hyperparameters by cross-validation and also need an independent performance estimate, use an outer split or a separate untouched test set.

<a name="start-with-a-case"></a>

## When the test set contains a familiar background

Adjacent frames share the same road, lighting and often the same vehicle. Try predicting with background alone. Strong performance suggests a shortcut worth testing on the held-out sites.

Imagine a camera where almost every observed vehicle stops and another where none do. A classifier can learn the horizon line and score well on random frames. Test a still background crop, then evaluate on new sites. A performance drop supports a shortcut hypothesis, although the new sites may also have different weather or traffic. Compare matched conditions to narrow the explanation.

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

## Uncertainty and comparison

Compare models on identical groups. For a bootstrap interval, sample sites with replacement, recompute the paired difference and repeat. Ten thousand frames from one site still provide only one site for this exercise.

For n independent binary outcomes, the standard deviation of their average is $\sqrt{\frac{p(1-p)}{n}}$. With p near 0.8 and n = 100 this is 0.04. A rough normal interval spans about eight percentage points on either side. Near zero or one use an interval suited to binomial data.

Frames within a recording share errors. Resample whole recordings, keeping both models’ predictions together, and compute the difference for each resample. With only a handful of independent recordings, include the individual differences. Repeating the resampling thousands of times cannot create more sites.

## What an honest comparison leaves visible

Report the difference at each site alongside the combined result. Keep a final test set untouched until the model and threshold are chosen. Repeatedly choosing the best test score turns the test into validation.

Build a split table with one row per source, dates, class counts and a split name. Look for shared IDs, overlapping crops and near-identical images across splits. Record every choice made after seeing validation results. For a final comparison, publish denominators and paired gains and losses alongside the aggregate. A reader should be able to reconstruct which population each number describes.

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
[← Previous — Learning paradigms, probability, estimation and linear models](ml-foundations.md) · [Next → — Classification, detection, regression, ranking and selective prediction](ml-metrics.md)
<!-- /trainee-navigation -->
