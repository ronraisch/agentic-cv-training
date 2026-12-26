# Bias, variance, dataset shift and trustworthy validation

<!-- trainee-navigation -->
[← Previous — Learning paradigms, probability, estimation and linear models](ml-foundations.md) · [Next → — Classification, detection, regression, ranking and selective prediction](ml-metrics.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A vehicle counter has seen 24 clips. You have 12 left for testing. If those clips come from a camera it already knows, can you promise the same accuracy on a fourth installation? The answer depends on which parts of the experiment you let repeat.

A model is trained on one collection of examples and judged on another. Its score depends on what the collections contain and what they share. Imagine evaluating a motion classifier on videos from cameras it will encounter later. The validation setup needs to make that deployment question explicit before any model comparison can answer it.

[Use this split in the evaluation lab.](../../labs/research/03-evaluation-ml.md)

<details>
<summary>Jump to a concept</summary>

- [Separate a rigid model from biased sampling and an optimistic split](#three-meanings-of-bias)

- [Repeat the fit to separate a systematic miss from a moving prediction](#bias-and-variance-in-prediction)

- [A reviewer who sees only proposals cannot find missing objects](#how-datasets-acquire-bias)

- [A change in inputs need not imply a change in errors](#shift-and-drift)

- [Hold out the unit that will be new at deployment](#split-by-the-actual-independence-unit)

- [Resample whole recordings to preserve correlated mistakes](#uncertainty-and-comparison)

- [What an honest comparison leaves visible](#what-an-honest-comparison-leaves-visible)

</details>

<a name="three-meanings-of-bias"></a>

## Separate a rigid model from biased sampling and an optimistic split

### One optimistic report, three different causes

A vehicle counter predicts about 15 cars on streets where the true count ranges from 3 to 40. If you repeatedly trained the same deliberately simple model and averaged its predictions for a busy street, it might still predict far too few cars. That systematic error is the kind of bias discussed alongside variance.

Now inspect the training images and find that nearly all came from clear days. Predictions at night can fail because the examples you collected underrepresent the conditions you care about. To test this explanation, report day and night results separately and record how many images each group contains.

Finally, suppose your validation set was made by randomly splitting video frames. A model can see nearly identical frames during training and validation. The optimistic score then comes from the measurement procedure. Splitting by recording is a concrete way to remove that particular path for leakage. These failures can coexist, and each suggests changing a different part of the experiment.

The word bias describes several different things in this discussion. A model can have an additive intercept called a bias. An estimator can have statistical bias, meaning its expectation differs systematically from the quantity being estimated. A dataset can also reflect biased collection, labels or human decisions. These meanings should stay separate: fitting a more flexible model may reduce approximation bias without making the collected sample more representative.

<a name="bias-and-variance-in-prediction"></a>

## Repeat the fit to separate a systematic miss from a moving prediction

For squared-error regression, expected prediction error can be decomposed into squared bias, variance and irreducible noise under stated assumptions. A rigid model can underfit even its training set. A very flexible model can fit noise and vary strongly between training samples. More data often reduces variance; a better representation can reduce approximation bias. The familiar U-shaped curve is a teaching pattern, not a universal law for every modern model and training regime. Diagnose with learning curves and independent errors instead of assigning a model to a slogan.

### Two models can miss by the same amount for different reasons

Imagine a street where the true mean count is 20. A rigid model always predicts 18. A second model predicts 18 or 22 with equal probability across training sets. Both have mean squared distance 4 from the true mean. The first has bias −2 and variance zero. The second has zero bias and variance 4. Averaging many independent fits helps only the second.

![Four repeated predictions are always 18 for one model and equally split between 18 and 22 for another.](assets/ml-bias-validation-evidence.svg)

Each dot is a fit on a different training sample. Dots at the same count are nudged apart for visibility. The average of the second row lands on 20 even though none of its predictions do.

Here is why the terms add. Call the training-dependent prediction F, its average m, and the fresh count Y with mean μ. At this fixed input, write the error as **(F − m) + (m − μ) + (μ − Y)**. Square and average. The first and last pieces each average to zero, and their product averages to zero if the fresh observation is independent of training. We are left with prediction variance, squared bias and observation variance. Reusing a near-duplicate test frame puts that independence in doubt.

```math
\mathbb{E}[(F-Y)^2]=\mathrm{Var}(F)+(m-\mu)^2+\mathrm{Var}(Y)
```

### Read a learning curve with a specific hypothesis

Return to predicting prices from floor area. Suppose both training and validation errors stay high as you add data. A straight line might be too restrictive, or the input might omit information such as location. Increasing the number of rows will not add a missing feature. Try a representation change and compare both curves under the same validation split.

Now suppose a high-degree polynomial fits the training prices almost perfectly but does badly on held-out sales. The large train–validation gap is consistent with fitting details specific to the training sample. Adding independent examples, using a simpler function or increasing regularization can each help. The curves are evidence about behaviour, and you still have to check other causes. Validation prices might also come from a different time period, when the market shifted.

Try a fix that makes the average prediction *worse*. Suppose regularization pulls 18 and 22 to 18 and 20 respectively. Their new mean is 19, one car too low. But the mean squared miss against 20 falls from 4 to (4 + 0)/2 = 2. The extra squared bias of 1 buys a drop in variance from 4 to 1.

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

## A reviewer who sees only proposals cannot find missing objects

Reporting bias arises when recorded events differ from actual frequencies: a log of reported incidents omits unreported ones. Historical bias carries earlier inequities or policies into labels. Automation bias is undue trust in an automated suggestion; annotators accepting every SAM mask can reinforce its systematic misses.

Selection bias comes from who or what is sampled. Coverage bias leaves parts of the target population out; nonresponse bias reflects who fails to provide data; sampling bias reflects a nonrepresentative collection process. Group attribution bias generalizes properties of individuals to groups or assumes group averages describe each individual. Implicit assumptions can influence category definitions and ambiguous labels.

For imagery, imagine a vehicle dataset collected only in clear weather and labeled from detector proposals. It underrepresents clouds and occlusion, and objects missed by the proposal model may never be reviewed. Add random spatial audits rather than inspecting predictions alone. Record sensor, geography, time and annotation protocol so performance can be stratified. A balanced class count does not guarantee representative nuisance conditions or equivalent label quality.

<a name="shift-and-drift"></a>

## A change in inputs need not imply a change in errors

Write x for the features and y for the answer. Under pure covariate shift, the input mix P(x) changes while P(y|x) stays fixed. Under label shift, the class mix P(y) changes while P(x|y) stays fixed. Concept shift means P(y|x) changes, as it could after redefining what counts as moving. Real deployments can combine changes. Data drift describes observed distribution change over time, while performance degradation requires labels or an appropriate audit to establish. A different embedding histogram is an alert, not proof of reduced recall. Monitor input quality, scores, subgroup errors and delayed labels. Changing class prevalence can change precision even if class-conditional score behavior stays the same.

<a name="split-by-the-actual-independence-unit"></a>

## Hold out the unit that will be new at deployment

Once the intended deployment is clear, the data can be divided around it. Training fits parameters; validation guides model and policy choices; a final held-out test estimates the selected system’s performance. A new-camera deployment, a future-time deployment and a new-geography deployment can require different splits. Near-duplicate tiles and neighbouring frames are particularly easy ways to share scene information across a nominal boundary. Imputation, scaling, feature selection and calibration belong inside the training folds too. If extensive tuning consumes the available evaluation data, nested cross-validation can separate selection from performance estimation.

In three-fold **cross-validation**, train on A and B and score C, then train on A and C and score B, then train on B and C and score A. Refit every step each time. If these scores helped choose the model, all three cameras influenced the choice. Reserve a fourth for a final test. In nested cross-validation you repeat that entire selection process inside each larger split, rotating which camera stays untouched.

Stratification preserves class proportions but does not enforce group independence. A temporal split asks about future data and may legitimately expose distribution shift. The same benchmark can become an implicit validation set through repeated manual decisions. Keep an independent final check and record what influenced model selection.

### What the split knows about the deployment

Imagine 12 clips from each of cameras A, B and C. A random clip split can put clips from all three cameras into both training and validation. That may fit an application that sees new clips from the same installations. If deployment adds cameras the model has never seen, set aside a whole camera or group of installations. This reveals whether the model learned motion features that survive a change of background, viewpoint and capture settings.

![Three cameras each have twelve clips. The mixed split shares all cameras, while the grouped split shares none.](assets/ml-bias-validation-experiment.svg)

Both experiments spend 12 clips on validation. In the upper split every validation background has training examples. Below, all 12 clips test just one unseen camera. They cannot tell us how variable performance is across new installations.

```python
def shared_sources(train, valid):
    return sorted(set(train) & set(valid))

mixed = shared_sources("ABC"*8, "ABC"*4)
grouped = shared_sources("AB"*12, "C"*12)
assert mixed == ["A", "B", "C"] and not grouped
print(mixed, grouped)
```

Use a list of camera IDs per partition for real clips. The first intersection contains A, B and C. The second is empty. This check will miss two camera IDs looking at the same junction. Group by junction if that is what deployment changes.

There is no guarantee that a grouped split will have the same label proportions as the original data. For instance, only one camera may record stationary objects at night. Record which groups contain those cases and interpret the held-out result accordingly. Randomly moving clips across the boundary to make the counts nicer could recreate the leakage. More independent sources are a better basis for a confident claim when a behaviour appears in very few groups.

Preprocessing follows the same boundary. If you standardize features, calculate training means and standard deviations from the training groups. Apply those values to validation groups as they would be applied to a future camera. The same principle applies to feature selection, threshold tuning and calibration.

<a name="start-with-a-case"></a>

## A background shortcut survives a random frame split

Suppose all parked vehicles come from a depot and all moving vehicles from a highway. A model that recognizes asphalt markings can classify every randomly held-out frame correctly without observing motion. Film a parked truck beside the highway. A classifier relying on the background now calls it moving.

Holding out the depot alone exposes a second problem. Training would contain no parked vehicles. Collect both behaviors at several sites before asking whether motion generalizes. An honest split can reveal that the dataset cannot yet answer the question.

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

## Resample whole recordings to preserve correlated mistakes

A split tells us what population a result is testing; uncertainty asks how much the result might vary across samples from that population. A bootstrap approximates this by resampling observed units with replacement. For correlated frames, the relevant units may be videos or sessions rather than individual frames. Cross-validation serves a different role: estimating performance and supporting model selection under a chosen split design. Neither procedure repairs a sampling design that does not represent deployment.

Count hits in n independent yes/no trials (Bernoulli trials). If the fraction of hits is p, the rough standard error is $`\sqrt{\frac{p(1-p)}{n}}`$. This approximation can be poor for small n or rare events; use suitable intervals and report counts. At 80 hits in 100 trials the estimated standard error is 0.04, roughly four percentage points of typical fluctuation across repeated samples. Halving that takes about four times as many independent trials. Zero misses among n positives does not prove perfect recall. Correlation reduces effective sample size. Decide test-set size from the precision needed around the operating point, not from a fixed percentage of the whole dataset.

### One bad recording can reverse a comparison

Suppose the new counter reduces mean absolute error by 2 cars on A and 1 on B but increases it by 4 on C. Weight cameras equally. The mean improvement is −⅓ car. A bootstrap draw can contain A twice and B once, giving +5/3. Draw C twice with B and the result becomes −7/3. Each draw retains both models’ results on the same cameras, so scene difficulty stays paired.

ABC · (2 + 1 − 4) / 3 = −0.333 cars

Change the draw and watch the sign. Three cameras make a useful demonstration but a weak basis for estimating uncertainty across a city. Adding frames at A will never expose a new installation.

## What an honest comparison leaves visible

A split audit can be small: inspect the source IDs of a few examples on each side, check how preprocessing was fitted and look for overlapping scenes. The resulting evaluation may be less flattering, but its failures are more informative. They describe what the system still struggles with when familiar context no longer helps it.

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

<!-- trainee-navigation -->
[← Previous — Learning paradigms, probability, estimation and linear models](ml-foundations.md) · [Next → — Classification, detection, regression, ranking and selective prediction](ml-metrics.md)
<!-- /trainee-navigation -->
