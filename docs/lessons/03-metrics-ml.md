# Evaluation and classical ML

<!-- trainee-navigation -->
[← Previous — PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.md) · [Next → — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md)
<!-- /trainee-navigation -->

## Two more correct plates. How many got worse?

![On 100 plates both readers get 83 right. Only the old one gets five right, only the new one gets seven right, and both miss five.](../reading/assets/openings/lesson-03.svg)

<details>
<summary>Check your prediction</summary>

Five previously correct plates are now wrong. Seven others improved. If you look only at 88 versus 90, twelve changed outcomes disappear into one small difference.

</details>

[ML syllabus](../syllabi/ml.md) · [Evaluation and ML](../../labs/research/03-evaluation-ml.md)

A new plate reader gets 90 plates right. Yesterday’s got 88. You can learn more from the examples where they disagree than from either total.

## One valid experiment

Write down the decision, baseline, metric and unit of independence. Keep related examples together, including tracklets from one recording, overlapping tiles and images from the same flight. Fit preprocessing on training data, choose settings on validation and run the frozen decision on a locked test set. Save data and split hashes and model versions.

Compare a [linear or logistic model](../reading/ml-foundations.md) with [neighbours and support vectors](../reading/ml-generative-neighbors.md) or [trees and boosting](../reading/ml-trees-ensembles.md). Rescaling can change regularization and distances even when ordinary least squares could compensate through its coefficients. Correlated inputs can make coefficients unstable. A large coefficient alone establishes no causal effect. Use [PCA and clustering](../reading/ml-unsupervised.md) to explore structure and check apparent separation on new data.

Show counts by class and condition. Precision divides hits by predictions. Recall divides hits by targets. Mark undefined ratios explicitly. A precision–recall curve describes a ranking across thresholds. Choosing a point on it requires knowing what a miss and a false alarm cost.

## Paired license-plate recognition evaluation

Run the same detector and recognizer on the same examples with and without Hough rectification. Freeze text normalization. Count exact matches. For character error rate, sum insertions, deletions and substitutions in the shortest edits, then divide by the total number of reference characters. State how you handle empty references.

Keep failed rectifications and fallbacks in the results. Report coverage and latency. Score supplied crops separately from the whole pipeline, where the detector can miss. Inspect wins and losses by angle, size and lighting. For uncertainty, resample independent vehicles or recordings together. With very few groups, show each result and limit the claim.

## Motion from tracklets

A tracklet links observations of one apparent object over a short time. If the decision is due after two seconds, stop there. Compute speed, turns, stops and stability from available timestamps. Specify how you handle missing frames, fragmented tracks and camera movement. Converting pixels to metres needs calibration.

Compare a majority prediction or speed rule with a small boosted model such as XGBoost. Boosting adds learners sequentially. Bootstrapping resamples observations. Limit the search, save feature order and missing-value rules, reload the winner and verify which artifact the service used.

## Detection rescoring

Freeze the detector. Match detections to independent labels once per object using class and intersection over union. Train the rescorer on predictions from held-out groups or out-of-fold models. Reserve another test set for the combined system. A missing proposal cannot be rescued by changing scores.

Try raw confidence, class, box dimensions, sensor, angle and image quality. Ground sample distance measures ground distance per pixel. Multiplying by box width estimates physical width only when geometry, clipping and metadata allow it. Record units, angle convention and missing values. Test the effect of viewing angle on your data.

Compare the raw ranking, a simple rule and the learned scores. Repeat without metadata and on unfamiliar sensors. For calibration, group predictions by score and compare each group with observed frequencies. A better Brier score can also reflect improved discrimination.

<!-- trainee-navigation -->
[← Previous — PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.md) · [Next → — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md)
<!-- /trainee-navigation -->
