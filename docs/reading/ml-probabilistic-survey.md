# Retained survey: GLMs, Gaussian processes, graphical models and other learning

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A tracker loses a truck behind a building. The last observation placed it on the east side of the road. How far should we trust that observation five seconds later? We can pose several questions about this one gap. Each requires a different choice about what is random, what we know and what a wrong answer costs.

<details>
<summary>Jump to a concept</summary>

- [A log link turns a linear score into a positive count rate](#generalized-linear-models)

- [A Gaussian process spreads evidence across nearby times](#gaussian-processes)

- [A hidden position can connect two noisy measurements](#graphical-models)

- [A chain of samples can miss an entire route](#mcmc-and-approximate-inference)

- [Shared patterns in reports suggest hidden topics](#topic-modeling-and-latent-factors)

- [The best camera action depends on the next observation](#reinforcement-and-evolutionary-learning)

- [Choose the uncertainty that matters for the decision](#appropriate-depth)

</details>

<a name="generalized-linear-models"></a>

## A log link turns a linear score into a positive count rate

First ask how often this camera loses tracks. A straight line can predict a negative count. A generalized linear model (GLM) lets us fit a linear score to a transformed mean. With a Poisson count model and a log link, ln μ = b + wx, where x equals 1 at night and 0 by day. Then the expected number of failures per hour is μ = exp(b + wx). Setting b = ln 2 and w = ln 3 gives two by day and six at night. Night multiplies the mean by three.

Double the recording duration and the expected count should double too. Add the log of exposure in hours to the score. If one obstruction makes failures occur in bursts, the Poisson assumption of variance equal to the mean can badly understate uncertainty. For a single track’s yes/no failure, logistic regression instead models log odds.

<a name="gaussian-processes"></a>

## A Gaussian process spreads evidence across nearby times

Now estimate the truck’s sideways offset. A Gaussian process puts a distribution over functions. At any finite set of times the offsets have a joint Gaussian distribution. Think of drawing a whole possible path, then reading its height at several times. Repeat with many paths. At each time the readings form a bell curve. Correlation describes how strongly readings on the same path move together across draws. Start with mean zero and standard deviation one metre. Let the correlation at separation t seconds be r = exp(−t²/2), so nearby times usually have similar offsets.

![Offset mean decreases from two metres toward zero away from the observation. The uncertainty band widens.](assets/ml-probabilistic-survey-experiment.svg)

The line is the conditional mean. The band extends one conditional standard deviation on either side. A noiseless observation pins the center. Far away the prior takes over. A sensor with noise would leave uncertainty even at time zero.

To see the update, write the unknown offset as rX + √(1 − r²)Z, where X is the offset at zero and Z is an independent standard normal in metre units. The two variance contributions add to one and only the first part is correlated with X. For example, if r = 0.6, the offset is 0.6X + 0.8Z. The variances add to 0.36 + 0.64 = 1. Fixing X at 2 leaves 1.2 + 0.8Z, with mean 1.2 m and standard deviation 0.8 m. Once X = 2 is known, the mean is 2r and the remaining variance is 1 − r². This construction describes one query at a time. Sampling several times together requires their full joint covariance.

1 s · mean 1.213 m · standard deviation 0.795 m

```python
from math import exp, sqrt
for seconds in [0, 1, 5]:
    r = exp(-seconds**2 / 2)
    print(round(2*r, 3), round(sqrt(1-r*r), 3))
```

The three pairs are (2, 0), (1.213, 0.795) and approximately (0, 1). A truck changing lanes abruptly violates our smoothness assumption. To deploy this model, check the frequency with which real positions fall inside its reported bands.

<a name="graphical-models"></a>

## A hidden position can connect two noisy measurements

Suppose the truck is on the east side with probability 0.8. It stays on its current side with probability 0.9. Before the next image, the east probability is 0.8 × 0.9 + 0.2 × 0.1 = 0.74. A camera reporting east with probability 0.9 on east and 0.1 on west raises that to 0.666 / (0.666 + 0.026) ≈ 0.962.

![Two mutually exclusive side states contribute 0.666 and 0.026 to the evidence.](assets/ml-probabilistic-survey-evidence.svg)

Each bar measures a joint probability. Divide the long bar by the sum of both to get the probability of east after the report arrives. An east report is strong evidence because a west-side false alarm is rare in this model.

In a graphical model each hidden side points to the next side and to its own observed report. We assumed the latest report depends only on the current side. Repeated errors caused by glare could make successive reports dependent even after conditioning on side. Treating those reports as fresh evidence would produce unwarranted confidence.

<a name="mcmc-and-approximate-inference"></a>

## A chain of samples can miss an entire route

Two side states are easy to enumerate. For a whole missing route we may need an approximation. Markov chain Monte Carlo (MCMC) constructs dependent samples whose target distribution is the one we want to study. With symmetric proposals, one Metropolis step accepts a proposed route with probability min(1, new density / current density). A move from density 0.8 to 0.2 succeeds one time in four on average. Rejections leave the current route in the sample.

### A rejected proposal repeats the current road in the sample

Try two possible roads, A and B. Always propose the other road, then draw a random number uniformly from zero to one. Move when the number is below the acceptance probability. Read the sample row from left to right.

![A proposal from density 0.8 to 0.2 has acceptance probability 0.25. A rejected move repeats the current road.](assets/route-chain.svg)

Change the first draw from 0.60 to 0.15 and the first move succeeds. A rejection counts as another sample of A. Drop repeats and the roads must alternate. Even after a million moves you would estimate about 50% on B, though its target share is 20%. Keep repeats and the expected flows balance at the target shares, since 0.8 × 0.25 moves from A to B and 0.2 × 1 moves back.

A second road might explain the observations equally well, yet every small move between roads could pass through implausible buildings. Compare chains started on both roads before trusting a route average. Even agreement cannot prove that every plausible road was explored.

<a name="topic-modeling-and-latent-factors"></a>

## Shared patterns in reports suggest hidden topics

Operators write reports after each loss. A topic model can explain word counts through a mixture of hidden topics. If “glare” has probability 0.10 under lighting and 0.01 under obstruction, a report mixing them 60/40 gives it probability 0.064. Fitting estimates these hidden patterns from repeated co-occurrences. A common reporting template may form its own topic. Read the reports before treating a topic as a physical cause.

<a name="reinforcement-and-evolutionary-learning"></a>

## The best camera action depends on the next observation

Would you pan the camera to the exit now? Waiting gives one unit of reward immediately. Panning costs one now and gives five next step with probability 0.6. With future rewards discounted by 0.9 and no further payoff, its expected return is −1 + 0.9 × 0.6 × 5 = 1.7. At probability 0.3 it falls to 0.35. The preferred action reverses.

Reinforcement learning can estimate such returns through interaction, accounting for how the action changes later observations. An evolutionary search can instead vary entire camera policies and retain those with higher episode returns. Both can exploit a flawed reward. Giving credit for uninterrupted tracks alone may reward following an easy vehicle while ignoring every difficult one.

<a name="appropriate-depth"></a>

## Choose the uncertainty that matters for the decision

If the tracker reports a precise route after a long gap, first ask whether other routes were plausible. A narrow band may reflect an overly smooth motion model or a sampler trapped on one road. Test the model on hidden segments with known positions, then repeat inference with different initial routes. The first check probes predictive behavior. The second probes the computation used to obtain it.
