# 3 · Machine learning and evaluation

<!-- trainee-navigation -->
[← Previous — Rectify a licence plate and stitch two airborne images](../../labs/research/02-classical-cv.md) · [Next → — Machine Learning course videos and reading](../reading/ml.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md)

Learn how to tell whether a change actually helped. You'll compare results before and
after the image change you made in Computer Vision, train small models and look at the
examples they get wrong.

## Topics and local reading

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Paradigms, estimation and linear models | [Learning paradigms, probability, estimation and linear models](../reading/ml-foundations.md) | Explain MLE/MAP, linear/polynomial/logistic regression, regularization and dimensionality. |
| Bias, validation and shift | [Bias, variance, dataset shift and trustworthy validation](../reading/ml-bias-validation.md) | Distinguish statistical bias and human/data biases; design grouped splits, bootstrap/CV and drift audits. |
| Evaluation across task types | [Classification, detection, calibration, regression and retrieval](../reading/ml-metrics.md) | Compute classification and regression metrics. Check calibration, detection AP and precision–recall curves. Use mean reciprocal rank (MRR) for retrieval. |
| Generative classifiers, neighbors and SVM | [Naive Bayes, Gaussian discriminants, KNN and kernels](../reading/ml-generative-neighbors.md) | Explain Gaussian discriminants, Naive Bayes, KNN, kernel regression and margin/kernel choices. |
| Trees and ensembles | [Trees, forests, AdaBoost, gradient boosting and model combination](../reading/ml-trees-ensembles.md) | Compare voting, blending and stacking without leakage. Explain bagging and what a new tree corrects in boosting. Recognize AdaBoost, XGBoost and LightGBM. |
| Unsupervised learning and visualization | [PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.md); [NumPy, Pandas, data contracts and visual exploration](../reading/arrays-data.md) | Use PCA, K-means, hierarchical/DBSCAN/spectral clustering, t-SNE/UMAP and clear plots. |
| Learning with scarce observations | [Limited labels and active learning](../reading/ml-advanced-learning.md); [Probabilistic models in pictures](../reading/ml-probabilistic-survey.md) | Choose diverse examples to label. Explain Gaussian processes, graphical models, MCMC and latent factors using the traffic counter. No derivations required. |

## Practical work

- [LPR evaluation, tracklets and rescoring](../../labs/research/03-evaluation-ml.md)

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
