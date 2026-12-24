# Retained advanced topics: learning setups, ranking and recommendation

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## You can afford three labels. Spend them here.

![The six most uncertain crops include four almost identical views of a yellow car, a red car in rain and a white car at night.](assets/openings/ml-advanced-learning.svg)

Each number estimates the chance of a vehicle. The model is most unsure near 0.5. You can pay to label three crops.

<details>
<summary>Check your prediction</summary>

The top three scores buy three views of one event. Sampling by event buys a rainy scene and a night scene too. Try both policies at the same cost and let a separate evaluation set decide.

</details>

For a refresher on features and targets, see [ML foundations](ml-foundations.md).

<details>
<summary>Jump to a concept</summary>

- [Choose the target structure](#choose-the-target-structure)

- [Limited supervision](#limited-supervision)

- [One-class and anomaly detection](#one-class-and-anomaly-detection)

- [Metric learning, ranking and recommendation](#metric-learning-ranking-and-recommendation)

- [Multiple inputs, outputs and losses](#multiple-inputs-outputs-and-losses)

- [Reading the broader learning setups](#reading-the-broader-learning-setups)

</details>

## Choose the target structure

You have 50,000 unlabelled frames and enough time to annotate twenty. Your model is least confident about a single rainy minute. Should that minute consume the entire budget?

First choose what a label buys you. A frame-level tag answers whether a vehicle appears. A box teaches location. A pairwise preference tells a ranking system which result should appear first.

A frame containing a person and a truck needs two positive labels. A single object forced into exactly one category needs a multiclass decision. Predicting both speed and direction is multi-output regression. Returning all objects requires a variable-size set and a matching rule. Start with two concrete ground-truth records. Their structure often determines which loss and evaluation protocol make sense.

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

## Limited supervision

Weak supervision uses imperfect clues such as a clip tag applied to a bag of frames. Semi-supervised learning combines labelled and unlabelled data. A teacher can propose labels, but systematic mistakes can spread through the student.

A clip labelled “contains a truck” tells you at least one frame is positive. Treat the clip as a bag of instances. Max pooling lets the strongest frame explain the label, but gradients then concentrate on that frame. Averaging can dilute a brief appearance. Inspect which frames actually supply evidence before trusting clip-level accuracy.

In few-shot learning, the support set provides labelled examples of the categories and a separate query set tests generalization. With one example per class, an unusual viewpoint can define the entire prototype. Repeat with different support selections. For semi-supervised learning, track pseudo-label precision by class on a manually reviewed subset.

<a name="start-with-a-case"></a>

## Choosing the next few examples to label

Active learning chooses examples to send for annotation. Rank by uncertainty, then group near duplicates and take representatives. Reserve a random sample to measure how much this strategy misses.

Rank six uncertain crops. The first four come from one vehicle and the other two from new cameras. With three labels, compare the three highest scores with one representative per source event. Retrain from the same starting checkpoint. Measure gain per minute on an independent test sample. Keep some randomly chosen items because a confidently wrong model rarely asks for help.

![You can label only three more images. Three near-duplicates; Three distinct groups; Same label budget](assets/ml-advanced-learning-toy.svg)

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

## One-class and anomaly detection

When you mostly have normal traffic, fit a description of normality and flag unusually distant observations. A one-class boundary can alert on a new camera angle. Inspect false alarms before interpreting distance as danger.

A one-class SVM seeks a boundary containing most examples in a feature space. An isolation forest instead measures how quickly random splits isolate an observation. An autoencoder can flag unusually high reconstruction error. Each method can rank corrupted inputs ahead of meaningful rare events. Validate on the kinds of anomalies the operator actually needs and set the alert budget before choosing a threshold.

## Metric learning, ranking and recommendation

Metric learning brings useful pairs closer and pushes mismatched pairs apart. A ranking loss can reward the correct match for outranking a distractor. Recommendations also depend on which items users were shown in the first place.

A triplet contains an anchor, a relevant example and a distractor. Training can enforce that the distractor lies farther away by a margin. For ranking, compare two candidate scores for the same query and penalize reversed preferences. Unseen recommendations are ambiguous because a user may never have had a chance to select them.

For a basket rule A implies B, support is the fraction containing both, confidence is P(B given A) and lift divides that confidence by P(B). If B occurs in 90% of baskets, 90% confidence provides no gain over its base rate.

## Multiple inputs, outputs and losses

A model can read an image and metadata and predict both type and location. With total loss L = Ltype + λLbox, λ changes the influence of localization. Mask missing labels so unknown locations never become invented targets.

Imagine a batch with 32 class labels and only two known boxes. Dividing the summed box loss by 32 makes its influence depend heavily on annotation coverage. Average over supervised boxes when that matches your objective and define the zero-box case. Compare gradient magnitudes on shared layers. A large numerical loss can still produce a small gradient.

When joining image and metadata features, test a missing sensor field at inference. Train a fallback or expose an explicit missingness indicator. Compare image-only and metadata-only models to reveal shortcuts.

## Reading the broader learning setups

Compare strategies at equal annotation time. Keep the evaluation sample independent of the selection policy. Track performance after each round and show which kinds of cases gained coverage.

A useful way to distinguish learning setups is to specify what can be observed at training time, what a prediction must contain and who decides which example arrives next. A system can use a few labelled crops, ask for more through active learning and rank results with a metric loss. Those terms describe three independent design choices.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://file.ai100.com.cn/files/file-code/original/cd136ebe-0e34-4e43-966b-224acff83005/100MLBOOK/The+Hundred-Page+Machine+Learning+Book.pdf](https://file.ai100.com.cn/files/file-code/original/cd136ebe-0e34-4e43-966b-224acff83005/100MLBOOK/The+Hundred-Page+Machine+Learning+Book.pdf)

</details>

**Try it yourself**

Why might high uncertainty select twenty copies of the same failure?

<details>
<summary>Check my reasoning</summary>

Nearby frames share lighting and objects. One unfamiliar event can occupy the whole top twenty. Group by event before sampling.

</details>
