# Evaluation and classical ML

<!-- trainee-navigation -->
[← Previous — Probabilistic models in pictures](../reading/ml-probabilistic-survey.md) · [Next → — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md)
<!-- /trainee-navigation -->

## Two more correct plates. How many got worse?

![On 100 plates both readers get 83 right. Only the old one gets five right, only the new one gets seven right, and both miss five.](../reading/assets/openings/lesson-03.svg)

<details>
<summary>Check your prediction</summary>

Five previously correct plates are now wrong. Seven others improved. If you look only at 88 versus 90, twelve changed outcomes disappear into one small difference.

</details>

[ML syllabus](../syllabi/ml.md) · [Evaluation and ML](../../labs/research/03-evaluation-ml.md)

Your new reader gained two plates. Your colleague has five photographs proving it got worse. Both of you are right. Open the twelve disagreements before anyone presents a percentage.

<a name="one-valid-experiment"></a>

## Hold out whole cameras to measure generalization to new sites

Define the decision first. Are we replacing the reader on existing cameras or deploying to new ones? For the latter, reserve entire cameras. Keep related recordings and fragments of one trajectory together. Fit preprocessing on training groups, choose settings on validation groups and open the test set after the choice.

Start with a [linear or logistic model](../reading/ml-foundations.md). Compare [neighbours and support vectors](../reading/ml-generative-neighbors.md) or [trees and boosting](../reading/ml-trees-ensembles.md) on identical splits. Changing metres to centimetres alters distances and regularization. Unpenalized least squares can compensate by rescaling a coefficient. Correlated inputs can still make the coefficients unstable. A big weight doesn’t establish a cause. Colour [PCA and clustering](../reading/ml-unsupervised.md) plots by camera and check any apparent separation on new data.

<a name="paired-license-plate-recognition-evaluation"></a>

## Seven wins and five regressions give a net gain of two plates

Freeze the detector, recognizer and text normalization. Toggle only Hough rectification. Let a win count +1, a regression −1 and a tie zero.

```python
changes = [1]*7 + [-1]*5 + [0]*88
print(sum(changes)/len(changes))
print(sum(x != 0 for x in changes))
```

A gain of 0.02 hides twelve changed outcomes. Sort them by angle, size and light. Count exact strings. To distinguish one bad digit from an unreadable plate, sum minimum insertions, deletions and substitutions and divide by total reference characters. Document empty references and report an undefined rate when the denominator vanishes.

Keep failures and fallbacks. Report coverage and latency. Evaluate provided crops separately from the whole system so detection misses stay visible. Resample independent vehicles or recordings with both methods together to estimate uncertainty. With very few groups, show each and keep the claim narrow.

<a name="motion-from-tracklets"></a>

## A two-second tracklet decision cannot use a later frame

A tracklet is a short sequence of observations believed to belong to one object. If the decision is due at two seconds, hide the rest. Estimate turns, stops, speed and stability from timestamps. A 12-pixel displacement over 0.4 seconds gives 30 pixels per second. Converting that to metres takes calibration. Check gaps, fragments and camera movement.

Compare a majority guess and a speed rule with a small boosted model such as XGBoost. Boosting adds learners in sequence. Bootstrapping draws new samples with replacement. Limit tuning, save feature order and missing-value rules, reload the winner and verify the service loads that artifact.

<a name="detection-rescoring"></a>

## Rescoring changes the ranking of existing detections

Freeze the detector. Match predictions to independent annotations by class and intersection over union, crediting an object once. Train on held-out or out-of-fold predictions and reserve separate groups to test the combined system. A rescorer can move a box up the list. It cannot rank a missing box.

![Precision can fall and recover while recall increases as more predictions enter.](../reading/assets/worked/ml-metrics-1.svg)

At each cutoff divide hits by predictions for precision and by available targets for recall. Mark zero denominators. Show the precision–recall curve and average precision under the same matching convention. Choose a working threshold using the costs of false alarms and misses. Break counts down by class and condition.

Compare raw scores, a rule and learned scores using confidence, class, box dimensions, angle, image quality and sensor. Ground sample distance gives ground length per pixel. A ten-pixel width at 0.2 metres per pixel suggests two metres only if projection, clipping and orientation allow it. Record units and missing metadata. Remove sensor features and retest on unfamiliar sensors. For calibration, compare score bins with observed frequencies. A lower mean squared probability error (Brier score) can also come from separating positives and negatives better.

<!-- trainee-navigation -->
[← Previous — Probabilistic models in pictures](../reading/ml-probabilistic-survey.md) · [Next → — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md)
<!-- /trainee-navigation -->
