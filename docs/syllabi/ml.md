# 3 · Machine learning and evaluation

<!-- trainee-navigation -->
[← Previous — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md) · [Next → — Machine Learning course videos and reading](../reading/ml.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md) · [Study plan and self-checks](../reading/chapter-index.md#stage-ml) · [Open the offline syllabus](../reading/chapter-index.html#stage-ml)

Learn how to tell whether a change actually helped. You'll compare results before and
after the image change you made in Computer Vision, train small models and look at the
examples they get wrong.

Start with [examples, features and labels](../../readings/ml-introduction.html). Work through [Google’s regression exercises and quiz](../../readings/regression-course.html) before [gradient descent in one and several dimensions](../../readings/gradient-descent.html). Later, use [Google’s fairness cases](../../readings/fairness-course.html) to decide who might be missing from your evaluation.

## Topics and local reading

Use the [study plan](../reading/chapter-index.md#stage-ml) to choose between reading and watching, see which materials go together and check your understanding. Use the other references below for extra practice.

Start with the [illustrated readings for this stage](../../readings/README.md#machine-learning).

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Paradigms, estimation and linear models | [Learning paradigms, probability, estimation and linear models](../reading/ml-foundations.md) · [Introducing scikit-learn](../../readings/introducing-sklearn.md) · [Feature scaling](../../readings/ml-scaling.md) · [Maximum likelihood and regularization](../../readings/maximum-likelihood.md) | Explain MLE/MAP, linear/polynomial/logistic regression, regularization and dimensionality. |
| Bias, validation and shift | [Bias, variance, dataset shift and trustworthy validation](../reading/ml-bias-validation.md) | Distinguish statistical bias and human/data biases; design grouped splits, bootstrap/CV and drift audits. |
| Evaluation across task types | [Classification, detection, regression, ranking and selective prediction](../reading/ml-metrics.md) | Compute classification/detection, regression, calibration and mean reciprocal rank (MRR). |
| Generative classifiers, neighbors and SVM | [Naive Bayes, Gaussian discriminants, KNN and kernels](../reading/ml-generative-neighbors.md) | Explain Gaussian discriminants, Naive Bayes, KNN, kernel regression and margin/kernel choices. |
| Trees and ensembles | [Trees, forests, AdaBoost, gradient boosting and model combination](../reading/ml-trees-ensembles.md) | Compare trees, forests, bagging, AdaBoost, gradient boosting, XGBoost/LightGBM, voting and stacking. |
| Unsupervised learning and visualization | [PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.md); [NumPy, Pandas, data contracts and visual exploration](../reading/arrays-data.md) · [HDBSCAN](../../readings/ml-hdbscan.md) | Use PCA, K-means, hierarchical/DBSCAN/spectral clustering, t-SNE/UMAP and clear plots. |

## Practical work

1. Before you [compare plate recognition](../../labs/research/03-evaluation-ml.md#task-1-did-plate-rectification-help), read about [grouped validation](../reading/ml-bias-validation.md). Keep related frames together. Agree on eligible IDs and how to count misses before looking at the results. Compare the same plates with and without correction. Does your conclusion change if you leave one scene out?
2. [Classify motion](../../labs/research/03-evaluation-ml.md#task-2-classify-tracklet-motion). Make one row per decision using only observations available at that time. Fit scaling on each training fold. Compare against a simple rule on held-out groups.
3. [Rescore the same detections](../../labs/research/03-evaluation-ml.md#task-3-rescore-frozen-detections). Try the [truck queue](../lessons/03-metrics-ml.md#detection-rescoring) before opening a metrics toolkit. Keep the training labels fixed. Match predictions again in each new score order and compare the precision–recall curves and average precision.

<a name="what-if-the-best-box-comes-second"></a>

### Duplicate detections at two overlap thresholds

Before [oriented detection](../../labs/research/04-oriented-detection.md), take [one truck and two predictions](../reading/ml-metrics.md#one-object-can-produce-two-detections). In descending score order their overlaps with the truck are 0.60 and 0.85. Keep both boxes. Which one gets credit when evaluation requires an intersection over union (IoU) of 0.50? What changes at 0.75?

At 0.50 the first box matches and the second is a duplicate. At 0.75 the first misses and the second matches. You still find one truck, but precision at the first correct result falls from 1 to ½. You changed the evaluation rule while keeping confidence filtering and duplicate suppression fixed.

Companion lesson: [Evaluation and ML lesson](../lessons/03-metrics-ml.md).

## Viewing and study

Recommended first-pass study: 14–22 h; viewing/reflection: 3–5 h. These ranges are estimates, not hard caps or measured course runtimes. Record actual effort and deepen unfamiliar subjects.
See [course videos](../reading/ml.md#videos-and-course-selection).

## Mentor conversations

Session 1: estimation, model choice, leakage and bias. Session 2: metric hand calculation, comparison uncertainty and error analysis; probe unsupervised assumptions and explain an alternative model. The mentor selects deeper chains from the existing question bank.

The mentor continues using the existing theory questions. Understanding is assessed, not reading completion.

<!-- trainee-navigation -->
[← Previous — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md) · [Next → — Machine Learning course videos and reading](../reading/ml.md)
<!-- /trainee-navigation -->
