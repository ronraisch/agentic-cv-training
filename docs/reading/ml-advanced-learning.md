# Retained advanced topics: learning setups, ranking and recommendation

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Only three more labels fit in today’s budget. The three most uncertain crops show the same truck. Would you still choose all three? Before spending the budget, decide which prediction these labels will teach. You will need the distinction between features and targets from [ML foundations](ml-foundations.md).

<details>
<summary>Jump to a concept</summary>

- [Can a crop have two correct answers?](#choose-the-target-structure)

- [The next label is valuable only relative to what you already know](#limited-supervision)

- [An unfamiliar camera can look like an anomaly](#one-class-and-anomaly-detection)

- [Learning distances changes which example appears first](#metric-learning-ranking-and-recommendation)

- [A second training target changes the shared update](#multiple-inputs-outputs-and-losses)

- [Separate the training budget from the audit budget](#reading-the-broader-learning-setups)

</details>

<a name="choose-the-target-structure"></a>

## Can a crop have two correct answers?

A cement truck can be both *moving* and *partly hidden*. A classifier forced to pick exactly one loses information even with perfect supervision. Give each property its own yes/no output. If the task instead asks for one of stationary, moving or unknown under a fixed annotation rule, a single choice makes sense.

Multiclass classification chooses among mutually exclusive labels. Multilabel classification permits multiple labels per example and needs both per-label and per-example evaluation. Multiple-output regression predicts several numerical targets. A sequence-labeling system emits a label per token or time step, while sequence-to-sequence learning produces an output sequence with a potentially different length. Input/output structure determines losses, masks and metrics; replacing a final layer alone may not define the correct task.

### Self-check

A clip can contain both a road and an outdoor scene. How should those two targets be represented?

- A. Two labels that can independently be present

- B. A single mutually exclusive two-class label

- C. An unlabeled cluster index

- D. One continuous price prediction

<details>
<summary>Show answer and explanation</summary>

**A. Two labels that can independently be present**

The two properties can co-occur. A multilabel target permits both to be present in one example.

</details>

<a name="limited-supervision"></a>

## The next label is valuable only relative to what you already know

### Which ten labels would you buy?

You have a thousand proposed boxes and time to label ten. If you sample at random, you may get eight common cars, one truck and one background patch. That batch is useful for estimating what the stream usually contains. It may teach the current model very little about the classes it struggles with.

Active learning spends labels where they could improve the model. One heuristic picks boxes near the current decision boundary. If fifty near-boundary boxes come from consecutive frames of one truck, their labels are likely to repeat the same lesson. You could cap the number per track and spread the rest across distinct scenes or visual groups.

Keep a separate evaluation set before making those choices. Measuring on the same uncertain cases you selected for labeling answers how well the model does on that selection. A held-out sample that reflects deployment answers how well the whole system does on its ordinary stream. You can keep an additional hard-case slice and report both results.

Active learning chooses which examples to label next, often using uncertainty, diversity or expected gain. Uncertainty-only selection can oversample outliers and overlook confidently wrong regions. Evaluate label efficiency on independent data and retain random sampling as an audit. Semi-supervised learning combines labeled and unlabeled observations through assumptions such as smoothness, consistency or low-density class boundaries. Pseudo-label thresholds can reinforce existing biases; unlabeled data is not guaranteed to improve a misspecified task.

One-shot/few-shot learning uses very few labeled supports for a new task or class. Meta-learning can optimize adaptation across tasks, while pretrained embeddings with prototypes are a simpler alternative. Zero-shot learning uses semantic descriptions or other transferable supervision without task-class examples in the declared adaptation set. Clarify whether “unseen” means unseen during a small adaptation run or unseen anywhere in pretraining. Test novel categories and acquisition conditions separately.

### Choose three labels from a correlated pool

Imagine six uncertain crops. Four are adjacent frames of the same cement truck, one is a partly occluded crane truck and one is an unusual road sign. If you label the three most uncertain frames and all belong to the same truck, the model receives repeated information about one object. If you use the three labels on separate groups, you can investigate a broader set of errors. That is useful when the goal is coverage of failure modes. If the deployment question is how one specific truck behaves over a sequence, the repeated frames can instead be useful evidence.

![Three labels cover only A under uncertainty ranking and A, B and C with the source cap.](assets/ml-advanced-learning-experiment.svg)

The letter identifies the object track. The scores are estimated probabilities of a truck. With one label per track we give up two near-ties to see a crane truck and a sign. This increases track coverage. Whether it improves the model still needs testing.

To reproduce the choice, score uncertainty by proximity to 0.5 for this binary task. Sort by |p − 0.5|, smallest first. Keep a count for each track, skip a full track and stop after three selections. A damaged tracker that gives every frame a new ID would defeat the cap.

A1, B1, C1 · three tracks

```python
rows = {"A1":.50, "A2":.51, "A3":.48,
        "A4":.53, "B1":.59, "C1":.20}
chosen = []
for key in sorted(rows, key=lambda k: abs(rows[k]-.5)):
    if any(key[0] == old[0] for old in chosen):
        continue
    chosen.append(key)
    if len(chosen) == 3:
        break
assert chosen == ["A1", "B1", "C1"]
print(chosen)
```

Here each first character stands for one track. The output is A1, B1 and C1. If all six frames came from the same track the loop would stop with one label. You would have to request new candidates or explicitly relax the cap.

Sampling strategy changes the distribution of reviewed data. Cases selected for uncertainty are not a representative estimate of overall error. Keep a separate random or deployment-matched audit for evaluation. Use the selected labels for training, and record the selection policy so any improvement can be interpreted.

<a name="start-with-a-case"></a>

## A confident miss can stay invisible to active learning

Imagine that every nighttime truck gets probability 0.02 while hundreds of daytime crops sit at 0.5. Even with a track cap, a batch of three near-ties can pass over every night failure. Keep a separate random audit. If you deliberately sample night cases more often, report their error separately or weight them back to their share of the stream.

### Self-check

Most uncertain examples are adjacent crops of one truck. Your labeling goal is to cover distinct failure modes. Which change fits that goal?

- A. Always select the highest three uncertainties

- B. Spread the selected labels across distinct sources or error groups

- C. Label only crops with the largest boxes

- D. Treat uncertain predictions as verified negatives

<details>
<summary>Show answer and explanation</summary>

**B. Spread the selected labels across distinct sources or error groups**

Selecting for diversity reduces repeated review of nearly identical evidence. A representative audit is still needed to estimate overall error.

</details>

<a name="one-class-and-anomaly-detection"></a>

## An unfamiliar camera can look like an anomaly

One-class methods model accepted/normal observations and score departures. Density estimation, one-class SVMs, isolation approaches and reconstruction-based methods define normality differently. A high-dimensional Gaussian can have most of its probability mass far from its mean; density at a point is not an intuitive universal typicality score. Set thresholds against the operational false-alarm budget and a representative reference population. New legitimate conditions may look anomalous.

<a name="metric-learning-ranking-and-recommendation"></a>

## Learning distances changes which example appears first

Suppose you want other views of the cement truck at the top of a search. For one query, the same truck is 0.7 units away in feature space and the sign is 0.8 away. The ranking is right but fragile. Demand a gap of 0.3. A triplet loss charges max(0, 0.7 − 0.8 + 0.3) = 0.2. Moving the positive to distance 0.5 eliminates the penalty. If the “sign” crop contains a second view of the truck too, this loss rewards separating a genuine match. Check the pair labels before changing the margin.

![Moving the same-truck match closer by 0.2 meets the required separation from the sign.](assets/ml-advanced-learning-evidence.svg)

The sign stays at distance 0.8. A rank-only evaluation already places the match first in both cases. The loss still changes because the gap has grown.

Metric learning shapes a space so selected relationships correspond to distance or similarity. Pair/triplet construction defines the supervision and can leak identity or acquisition context. Learning to rank optimizes ordering, with pointwise relevance, pairwise comparisons or listwise objectives. Recommendation adds user/item interaction data, exposure effects and cold-start constraints. A missing interaction is not always a negative preference: a user may never have seen an item.

Market-basket analysis finds co-occurring items. Support measures how often an itemset appears; confidence estimates a conditional frequency; lift compares that confidence to the consequent's base frequency. A high-confidence rule can merely predict a very common item. Co-occurrence is not causality, and repeated exploratory searches need independent validation. These ideas were present in the legacy primer even though they are not required current projects.

<a name="multiple-inputs-outputs-and-losses"></a>

## A second training target changes the shared update

Take one shared weight. The motion loss has slope +2 there and the occlusion loss has slope −6. With total loss L = L₁ + λ L₂, where the subscripts denote motion and occlusion respectively, the combined slope is 2 − 6λ. At λ = ⅓ the two requests cancel. At λ = 1 the update runs opposite to what the motion task alone would prefer. Monitor each task on held-out tracks whenever you change λ.

$$
\frac{\partial L}{\partial w}=2-6\lambda
$$

Combining image, metadata and text can improve predictions but also introduces missingness, synchronization and leakage risks. A multi-task network shares some parameters and has task-specific outputs. Loss weights, sampling frequencies and gradient scales determine which task dominates. Apparent regularization from auxiliary supervision can disappear if the auxiliary target leaks the main answer. Evaluate each output and relevant subgroups, not only a weighted training objective.

<a name="reading-the-broader-learning-setups"></a>

## Separate the training budget from the audit budget

Suppose your next batch contains only nighttime images scored confidently as background. The uncertainty rule may never request them. Spend a separate random audit on the stream, compare night and day errors, and use the finding to design the next training batch. Once you have used an audit to make that decision, reserve new evidence for the final evaluation.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://file.ai100.com.cn/files/file-code/original/cd136ebe-0e34-4e43-966b-224acff83005/100MLBOOK/The+Hundred-Page+Machine+Learning+Book.pdf](https://file.ai100.com.cn/files/file-code/original/cd136ebe-0e34-4e43-966b-224acff83005/100MLBOOK/The+Hundred-Page+Machine+Learning+Book.pdf)

</details>
