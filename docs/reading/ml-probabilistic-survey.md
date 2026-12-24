# Retained survey: GLMs, Gaussian processes, graphical models and other learning

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## How bad was rush hour while the camera was offline?

![Two possible traffic curves agree outside a missing hour. One stays flat inside it and one peaks sharply.](assets/openings/ml-probabilistic-survey.svg)

Nobody recorded the missing hour. How could two predictions disagree so much and fit the sensor readings equally well?

<details>
<summary>Check your prediction</summary>

Both curves touch every observation. The taller peak might reflect a stadium emptying. The gentler curve might be a normal Tuesday. Your model’s assumptions decide which explanation wins inside the gap.

</details>

<details>
<summary>Jump to a concept</summary>

- [Generalized linear models](#generalized-linear-models)

- [Gaussian processes](#gaussian-processes)

- [Graphical models](#graphical-models)

- [MCMC and approximate inference](#mcmc-and-approximate-inference)

- [Topic modeling and latent factors](#topic-modeling-and-latent-factors)

- [Reinforcement and evolutionary learning](#reinforcement-and-evolutionary-learning)

- [Appropriate depth](#appropriate-depth)

</details>

<a name="generalized-linear-models"></a>

## What is a generalized linear model?

It connects a weighted sum of features to a suitable prediction. Logistic regression predicts a probability. Poisson regression can predict a count.

<a name="gaussian-processes"></a>

## What is a Gaussian process?

Imagine drawing many plausible curves through a handful of noisy measurements. A Gaussian process describes a distribution over functions. Predictions can become less certain far from observed points.

<a name="graphical-models"></a>

## What is a graphical model?

Nodes stand for variables and edges describe dependencies. In a tracker, the position now helps predict the next position.

<a name="mcmc-and-approximate-inference"></a>

## What is MCMC?

It explores a probability distribution by drawing a sequence of related samples. A chain can get stuck in one region and miss other plausible explanations.

<a name="topic-modeling-and-latent-factors"></a>

## What is a latent factor?

It is a hidden pattern inferred from observations. A topic model might group words about runways and aircraft into an aviation topic.

<a name="reinforcement-and-evolutionary-learning"></a>

## How can we learn from a reward?

Reinforcement learning improves decisions using rewards from interaction. Evolutionary methods try variants and retain better performers.

## Appropriate depth

Hide a known hour and predict it. Repeat at different times. If intervals labelled 90% cover only half the hidden counts, identify which assumptions break before relying on them.

Choose a missing-hour estimate and state what distribution it predicts. A point forecast can minimize average error yet give no warning about rare surges. Score both location and uncertainty on held-out gaps. Then ask whether the prediction merely informs a person or changes the future observations by controlling the lights. The second case needs a policy evaluation as well.

Which model could suggest several plausible curves through sparse observations?

<details>
<summary>Check</summary>

A Gaussian process.

</details>
