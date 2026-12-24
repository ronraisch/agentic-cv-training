# Retained survey: GLMs, Gaussian processes, graphical models and other learning

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## What happened while the camera was offline?

A traffic counter goes dark for an hour. You need both an estimate of the missing count and a way to describe how uncertain it is. Different models make different promises about that gap.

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

## Generalized linear models

A generalized linear model links an expected outcome to a linear score. For counts a Poisson model often uses log μ = wx + b. Increasing the score by log 2 doubles the expected count and keeps it positive.

A generalized linear model combines a distribution for the observation with a linear predictor and a link between that predictor and the conditional mean. For counts observed over unequal durations, include log(duration) as an offset with coefficient one. Doubling observation time doubles expected count at fixed rate. A Poisson model ties conditional variance to the mean. Persistent extra variability may call for a negative-binomial model.

### Self-check

A Poisson regression predicts log expected count as a linear score s. How do you recover the expected count?

- A. exp(s)

- B. s² for every model

- C. log(s)

- D. 1/s

<details>
<summary>Show answer and explanation</summary>

**A. exp(s)**

The log link relates the log of the mean to the score, so exponentiation maps the score back to a positive mean.

</details>

## Gaussian processes

A Gaussian process puts a probability distribution over functions. Its kernel says how strongly values at two times should co-vary. Conditioning on observed counts or transformed rates narrows the possibilities nearby under a suitable observation model.

At a finite set of times a Gaussian process specifies a jointly Gaussian vector of function values. In the simplest zero-mean case, suppose the value at noon has variance one and covariance 0.8 with the value one minute later. Observing 2 at noon without noise gives a conditional mean of 1.6 and variance 1 − 0.8² = 0.36 at the next minute.

Observation noise weakens this update. The kernel sets which times can inform one another. Standard dense exact fitting factorizes an N × N covariance matrix, using roughly cubic time and quadratic storage.

<a name="start-with-a-case"></a>

## What a model assumes between observations

A smooth kernel prefers gradual changes. A periodic kernel can borrow information from yesterday’s rush hour. Neither automatically knows that a football match ended during the outage.

Three readings can agree with a straight line, a smooth bend or a rapid oscillation. A long length scale suppresses rapid changes. A short one lets the prediction revert toward its prior mean between samples. Hide an entire contiguous interval and compare coverage and error. Randomly hiding isolated points mostly tests interpolation next to observations.

![Two curves agree exactly where you looked. Observed points; Plausible function A; Plausible function B](assets/ml-probabilistic-survey-toy.svg)

## Graphical models

A graphical model represents dependencies among variables. If weather affects both traffic and visibility, observing low counts alone leaves two explanations. A weather observation can help separate them.

A directed graph factors a joint distribution into one conditional distribution per node given its parents. If weather influences both traffic and visibility, the two can be associated even without a direct link. A hidden Markov model uses a chain of hidden states, each emitting an observation. Filtering estimates the current state from past evidence. Smoothing uses later evidence too, which changes whether the estimate is available live.

## MCMC and approximate inference

When summing over every hidden state is too expensive, Markov chain Monte Carlo samples a sequence whose long-run distribution targets the posterior. Check whether chains explore the same regions. Variational inference fits a simpler distribution by optimization.

A Metropolis sampler proposes a move, compares target density and proposal probabilities, then accepts or stays put. With symmetric proposals the acceptance probability is the smaller of one and the new-to-old density ratio. The unknown normalization constant cancels. Staying put counts as a sample.

Nearby draws can be highly correlated. Run dispersed chains, examine traces, compare effective sample sizes and check whether they visit the same modes. Variational inference instead optimizes a tractable family of distributions. It can be faster while missing a separated mode or underestimating uncertainty.

### Self-check

A chain has many draws but stays near only one of two plausible posterior regions. Which conclusion is warranted?

- A. The chain's draws are independent

- B. The posterior is necessarily unimodal

- C. The large sample count proves convergence

- D. The draws may poorly represent the full posterior

<details>
<summary>Show answer and explanation</summary>

**D. The draws may poorly represent the full posterior**

Repeated samples from one region leave the other region unexplored. Raw sample count does not measure independent coverage.

</details>

## Topic modeling and latent factors

A latent factor is an unseen quantity inferred from repeated patterns. Topic models explain word counts using mixtures of topics. An analogous traffic model might mix commuter and weekend patterns across sites.

In a topic model, each document has a mixture of topics and each topic a probability distribution over words. To generate a word, draw a topic from the document mixture and then a word from that topic. Topic names come from readers interpreting high-probability words. In matrix factorization, low-dimensional user and item vectors play a related role. Their dot product predicts an observed preference. Missing entries may reflect lack of exposure.

In latent Dirichlet allocation (LDA), a Dirichlet prior describes plausible topic mixtures. Smaller symmetric concentration parameters tend to favour documents dominated by fewer topics. The same initials also stand for linear discriminant analysis, a supervised classifier. Check whether the observations are word counts or labelled feature vectors.

## Reinforcement and evolutionary learning

If the system can change the traffic lights, its decisions affect later observations. Reinforcement learning optimizes cumulative reward. Evolutionary methods can instead score a population of timing plans and vary the strongest candidates.

For a traffic controller, state includes current queues, actions select a signal phase and rewards might penalize waiting. A discount γ weights a reward k steps away by γᵏ. Maximizing immediate flow on one lane can starve another. Evaluate complete trajectories under varying arrival patterns.

An evolutionary search can encode a timing plan as a vector, evaluate a population, retain promising plans and generate variants through mutation and recombination. Use common traffic scenarios to compare candidates and separate unseen scenarios to check generalization.

## Appropriate depth

Hide a known hour and predict it. Repeat at different times. If intervals labelled 90% cover only half the hidden counts, identify which assumptions break before relying on them.

Choose a missing-hour estimate and state what distribution it predicts. A point forecast can minimize average error yet give no warning about rare surges. Score both location and uncertainty on held-out gaps. Then ask whether the prediction merely informs a person or changes the future observations by controlling the lights. The second case needs a policy evaluation as well.

**Try it yourself**

Why might a smooth model report a narrow interval and still miss the true count?

<details>
<summary>Check my reasoning</summary>

Its interval depends on the assumed function and noise. An unmodelled surge can violate both assumptions.

</details>
