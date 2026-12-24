# 3 · Machine learning and evaluation

<!-- trainee-navigation -->
[← Previous — Machine Learning syllabus](../syllabi/ml.md) · [Next → — Learning paradigms, probability, estimation and linear models](ml-foundations.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## You can review five alerts. Where would you stop?

![Eight candidates are ranked by confidence. Two of the top five are false alarms. A real event sits sixth.](assets/openings/ml.svg)

<details>
<summary>Check your prediction</summary>

Reviewing five finds three real events and misses the sixth-ranked one. Lowering a score threshold could catch it, but somebody still has to open the extra alert. To improve the first five, change the ranking.

</details>

Suppose you move the fifth alert to the top. The list contains exactly the same five events. Does the change help? It depends on whether a reviewer stops after the first useful alert or checks all five. Decide what to measure, hold back entire cameras for a fair test and compare the errors made by different models.

Use the chapters offline. The video links below are optional companions for study. Check the syllabus for your assigned work.

<details>
<summary>On this page</summary>

- [Learning route and expected understanding](#learning-route-and-expected-understanding)

- [Practical work](#practical-work)

- [Videos and course selection](#videos-and-course-selection)

- [Mentor conversations](#mentor-conversations)

- [Original learner material](#original-learner-material)

</details>

## Learning route and expected understanding

Recommended first-pass study: 14–22 active hours; viewing/reflection: 3–5 active hours. These are planning ranges, not deadlines or measured full-course runtimes. Skip known explanations; deepen gaps. Record actual time.

| Topic | Local reading | What to understand and apply |
| --- | --- | --- |
| Paradigms, estimation and linear models | [Learning paradigms, probability, estimation and linear models](ml-foundations.md) | Explain MLE/MAP, linear/polynomial/logistic regression, regularization and dimensionality. |
| Bias, validation and shift | [Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md) | Distinguish statistical bias and human/data biases; design grouped splits, bootstrap/CV and drift audits. |
| Evaluation across task types | [Classification, detection, calibration, regression and retrieval](ml-metrics.md) | Compute classification and regression metrics. Check calibration, detection AP and precision–recall curves. Use mean reciprocal rank (MRR) for retrieval. |
| Generative classifiers, neighbors and SVM | [Naive Bayes, Gaussian discriminants, KNN and kernels](ml-generative-neighbors.md) | Explain Gaussian discriminants, Naive Bayes, KNN, kernel regression and margin/kernel choices. |
| Trees and ensembles | [Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) | Compare voting, blending and stacking without leakage. Explain bagging and what a new tree corrects in boosting. Recognize AdaBoost, XGBoost and LightGBM. |
| Unsupervised learning and visualization | [PCA, clustering, t-SNE and UMAP](ml-unsupervised.md)<br>[NumPy, Pandas, data contracts and visual exploration](arrays-data.md) | Use PCA, K-means, hierarchical/DBSCAN/spectral clustering, t-SNE/UMAP and clear plots. |
| Learning with scarce observations | [Limited labels and active learning](ml-advanced-learning.md)<br>[Probabilistic models in pictures](ml-probabilistic-survey.md) | Choose diverse examples to label. Explain Gaussian processes, graphical models, MCMC and latent factors using the traffic counter. No derivations required. |

## Practical work

Follow the [current syllabus assignment sequence](../syllabi/ml.md#practical-work).

Read selectively before and during implementation; discuss hypotheses with your agent, verify one counterexample and explain the evidence yourself. The manual Python capstone and first SAM2 service retain their existing manual rules.

## Videos and course selection

Use the original topic videos below, pausing to derive an example or inspect your experiment. Do not replace substantial theory with four short generic media windows. A familiar learner can choose relevant sections; no duplicate viewing is required.

- [Itay’s lecture](https://www.youtube.com/watch?v=aClpa7VORrE&list=PLuS9MY73SUnKeZQBk5LWxZah_-njyk-gV&index=12)

- [Ron’s AAAI](https://youtu.be/-KWgXpDZVoI?si=Za38DBG7d9ppzUdZ)

## Mentor conversations

Session 1: estimation, model choice, leakage and bias. Session 2: metric hand calculation, comparison uncertainty and error analysis; probe unsupervised assumptions and explain an alternative model. The mentor selects deeper chains from the existing question bank.

The mentor keeps the existing theory questions and probes your reasoning with a new example. Reading-page completion is not assessed. If you can answer and explain the assigned concepts yourself, your learning route is sufficient. Gaps lead to targeted study and another discussion, not an obligation to reread every source.

## Original learner material

Historical handouts are available locally. Their reading links point to the current chapters. Historical project requirements are not added to the current workload.

- [Original ML training handout](legacy-ml.md)

- [Original ML topics and links](legacy-ml-topics.md)

- [Original earlier ML program](legacy-ml-program.md)

- [Original additional ML readings](legacy-ml-additional.md)

- [Original team metrics notes](legacy-metrics.md)

- [Original broad ML topic checklist](legacy-hundred-page-topics.md)

<!-- trainee-navigation -->
[← Previous — Machine Learning syllabus](../syllabi/ml.md) · [Next → — Learning paradigms, probability, estimation and linear models](ml-foundations.md)
<!-- /trainee-navigation -->
