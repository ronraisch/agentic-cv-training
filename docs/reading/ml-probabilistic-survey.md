# Retained survey: GLMs, Gaussian processes, graphical models and other learning

<!-- trainee-navigation -->
[← Previous — Limited labels and active learning](ml-advanced-learning.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
<!-- /trainee-navigation -->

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

- [What is a generalized linear model?](#generalized-linear-models)

- [What is a Gaussian process?](#gaussian-processes)

- [What is a graphical model?](#graphical-models)

- [What is MCMC?](#mcmc-and-approximate-inference)

- [What is a latent factor?](#topic-modeling-and-latent-factors)

- [How can we learn from a reward?](#reinforcement-and-evolutionary-learning)

- [Appropriate depth](#appropriate-depth)

</details>

<a name="generalized-linear-models"></a>

## What is a generalized linear model?

The counter was online for ten minutes of one hour and all sixty minutes of the next. It recorded 20 and 120 cars. Traffic increased sixfold. Or did it?

Both windows saw two cars a minute. A generalized linear model connects a weighted sum of inputs to an expected outcome through a link function. For counts, a log link keeps expected values positive. Write log(expected count) = log(minutes observed) + score. Doubling observation time doubles the expected count at the same rate.

```python
for minutes, cars in [(10, 20), (60, 120)]:
    rate = cars / minutes
    print(rate, "per minute;", rate * 60, "per hour")
```

```text
2.0 per minute; 120.0 per hour
2.0 per minute; 120.0 per hour
```

With zero minutes of exposure, the rate is unknown. A dark camera and an empty road can give the same file a very different meaning.

<a name="gaussian-processes"></a>

## What is a Gaussian process?

Draw two plausible curves through the observations before and after the outage. A Gaussian process gives a distribution over possible curves. Its kernel says how much a measurement at one time should tell you about another.

![Two forecasts agree on today’s measurements. Only the periodic one expects the same rush hour tomorrow.](assets/worked/ml-probabilistic-survey-0.svg)

Two forecasts agree on today’s measurements. Only the periodic one expects the same rush hour tomorrow.

A smooth kernel favours nearby times. A periodic one can borrow evidence from yesterday’s rush hour. A football match finishing during the outage could fool both. Hide a known hour and ask whether the observed counts fall in the predicted range.

<a name="graphical-models"></a>

## What is a graphical model?

Rain changes both driving behaviour and camera visibility. A low observed count could come from either. Draw four variables for weather, traffic, visibility and the observed count. Weather affects both traffic and visibility, and those affect the count. A graphical model records such dependencies so you know which extra observation could help. A second counter with a clear view is suddenly quite valuable.

<a name="mcmc-and-approximate-inference"></a>

## What is MCMC?

You might have many possible combinations of true traffic and visibility that explain the recorded count. Markov chain Monte Carlo, or MCMC, explores them through a sequence of dependent samples. A candidate near the current explanation is often easy to propose. The hard part is reaching a second plausible explanation far away. Start several chains from different guesses and inspect whether they cover the same regions. Ten thousand nearly identical draws offer little reassurance.

<a name="topic-modeling-and-latent-factors"></a>

## What is a latent factor?

Across many cameras, arrivals surge near railway stations together. A hidden commuter pattern could explain their co-movement. A latent factor is a pattern inferred from observations that nobody measured directly. Topic models use a similar idea to explain words in a document through a mixture of unobserved topics. Check whether the interpretation survives a different week.

<a name="reinforcement-and-evolutionary-learning"></a>

## How can we learn from a reward?

So far the camera watched. Give the system control of the lights and its prediction changes tomorrow’s data. A reinforcement learning policy chooses actions using rewards over time. Letting one busy lane run forever might make its count look excellent while another lane starves. Score the entire intersection over a full sequence before comparing policies.

## Appropriate depth

Hide a real hour at several sites and report the absolute count errors and interval coverage. If nominal 90% intervals catch only half the real counts, you have a useful reason to change the model. If the camera truly failed, keep the original gap visible next to any estimate. An estimate shouldn’t turn into a fictional observation in next week’s training table.

Which model could suggest several plausible curves through sparse observations?

<details>
<summary>Check</summary>

A Gaussian process.

</details>

<!-- trainee-navigation -->
[← Previous — Limited labels and active learning](ml-advanced-learning.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
<!-- /trainee-navigation -->
