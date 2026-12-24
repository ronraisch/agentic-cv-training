# Retained survey: GLMs, Gaussian processes, graphical models and other learning

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Suppose several functions explain the observations you collected. Their predictions may disagree where you have no data. A probabilistic model specifies how observations and unknown quantities relate, and an inference method uses that specification to update what you know. The examples below make different choices about the kind of quantity being predicted and how uncertainty is represented.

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

These topics come from the legacy broad-reading checklist and are extensions beyond the current project core. For each, be able to state the problem it solves, its main assumptions, one computation or inference idea and a failure case. A learner taking a role-specific extension can deepen the selected section with the mentor. Do not claim these paragraphs replace a full specialist course; they keep the previously named subjects visible and give a self-contained starting explanation.
