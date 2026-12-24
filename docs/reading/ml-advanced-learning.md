# Retained advanced topics: learning setups, ranking and recommendation

<!-- trainee-navigation -->
[← Previous — PCA, clustering, t-SNE and UMAP](ml-unsupervised.md) · [Next → — Probabilistic models in pictures](ml-probabilistic-survey.md)
<!-- /trainee-navigation -->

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

- [One class per crop and several labels per scene need different targets](#choose-the-target-structure)

- [One brief event can explain a positive label for a whole clip](#limited-supervision)

- [Active learning can waste three labels on one car](#start-with-a-case)

- [Anomaly detection can flag snowfall before a stalled bus](#one-class-and-anomaly-detection)

- [Clicks depend on which results the reviewer saw](#metric-learning-ranking-and-recommendation)

- [Averaging over 32 scenes dilutes the loss from two labelled boxes](#multiple-inputs-outputs-and-losses)

- [A label budget must cover failure modes as well as uncertainty](#reading-the-broader-learning-setups)

</details>

<a name="choose-the-target-structure"></a>

## One class per crop and several labels per scene need different targets

You have twenty labels to spend on a rainy street. Before buying anything, decide what a label buys. “There’s a truck somewhere in this clip” may take seconds. Tracing every visible truck could consume the afternoon.

| Task | What one example can say |
| --- | --- |
| Multiclass | car OR bus |
| Multilabel | dark AND wet |
| Detection | two boxes for two cars |

If a crop must be car, bus or truck, the labels compete in one multiclass decision. If the same scene can be wet, dark and busy, give each property its own target. Predicting speed and direction together gives two numerical outputs. Returning every vehicle requires a variable number of answers and a rule for pairing each one with a label.

Write the target for an empty scene and a scene with two trucks. That pair exposes ambiguities a perfect single-truck example hides.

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

## One brief event can explain a positive label for a whole clip

A clip-level tag supplies weak supervision. Treat the frames as a bag. A positive bag tells you at least one frame contains the event. Give the clip its maximum frame score and one frame can explain everything. Average instead and the brief event can disappear in nine seconds of empty road.

![One strong frame in ten gives a max of 0.9 but a mean of 0.09.](assets/atlas/14-1.svg)

With a few labelled clips and a large unlabelled pool, a teacher can supply provisional labels. That’s semi-supervised learning. Measure how often the provisional labels are right on separate reviewed examples, especially in rain. If the teacher only recognizes sunny scenes, letting it mark its own homework can be expensive.

A few-shot experiment separates a small labelled support set from new query examples. A single unusual view can define an entire class in a one-shot run. Repeat with several support selections and keep near-identical frames out of the query set.

<a name="start-with-a-case"></a>

## Active learning can waste three labels on one car

Look back at the six scores near 0.5. The three closest to a coin toss all show the same yellow car. A model allowed to request labels is doing active learning. Give it a second rule. Once a source event is represented, move on to a new event.

![The three closest scores to 0.5 all show one car. Keeping one frame per event brings in rain and night.](assets/worked/ml-advanced-learning-0.svg)

The three closest scores to 0.5 all show one car. Keeping one frame per event brings in rain and night.

```python
pool = [(0.500,"car"), (0.501,"car"), (0.502,"car"),
        (0.503,"car"), (0.508,"rain"), (0.511,"night")]
ranked = sorted(pool, key=lambda x: abs(x[0]-.5))
events = [event for score, event in ranked]
print(events[:3])
print(list(dict.fromkeys(events))[:3])
```

```text
['car', 'car', 'car']
['car', 'rain', 'night']
```

Compare the two requests on equal annotation time. Start both learners from the same weights. Evaluate on an untouched sample chosen independently of the requests. Keep a small random slice of the budget for mistakes the model makes with great confidence. Those will never win an uncertainty contest.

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

<a name="one-class-and-anomaly-detection"></a>

## Anomaly detection can flag snowfall before a stalled bus

If almost all your examples are ordinary traffic, try modelling what ordinary looks like. A one-class SVM learns a boundary around the reference examples. An isolation forest asks how quickly random splits separate a point from its neighbours. An autoencoder can expose inputs it reconstructs badly.

| Novel scene | Unusual? | Needs help? |
| --- | --- | --- |
| First snow | yes | maybe |
| Stalled bus | maybe | yes |

The first snowfall may outrank every broken-down bus. Sample the top alerts and identify why they are unusual. Set the threshold using the review budget and the events the operator actually wants. Novelty alone gives no guarantee of importance.

<a name="metric-learning-ranking-and-recommendation"></a>

## Clicks depend on which results the reviewer saw

A reviewer says “more like this.” Show the query beside a good match and a distracting lookalike. A metric learning objective can ask for a gap between their distances. A ranking loss can ask only that the preferred result earn the higher score. A recommender has another complication. An item never shown had no chance of earning a click.

| Ranking | First | Second | Click |
| --- | --- | --- | --- |
| Trial 1 | truck | van | truck |
| Trial 2 | van | truck | van |

Put the same three suggestions in a different order. If reviewers choose whichever appears first, an apparent preference for yellow trucks might be a preference for the top row. Record which items each reviewer saw. Ask a second reviewer to compare the pair with the positions swapped.

<a name="multiple-inputs-outputs-and-losses"></a>

## Averaging over 32 scenes dilutes the loss from two labelled boxes

Now train on 32 labelled scenes with only two annotated boxes. If their localization losses sum to eight, dividing by 32 gives 0.25. Dividing by the two supervised boxes gives four. The difference is sixteenfold. It comes entirely from the denominator.

![Dividing a total box loss of eight by thirty-two scenes gives one sixteenth the value of dividing by two labelled boxes.](assets/atlas/14-5.svg)

In L = Lclass + λLbox first decide what each term averages over. Mask unknown targets, define an empty-batch policy and inspect gradients on shared layers before choosing λ. When adding metadata, test the image alone, metadata alone and the combined model. Simulate a missing sensor field. You may have trained a surprisingly good camera-ID reader.

<a name="reading-the-broader-learning-setups"></a>

## A label budget must cover failure modes as well as uncertainty

Return to your twenty labels. You might ask for a few examples per new vehicle class, choose them actively and train a ranking model. Those decisions describe different parts of the experiment. Write down what you know, what you can afford to ask and what the next user should receive. That’s enough to turn a list of learning paradigms into an experiment.

| 20 labels | Selection |
| --- | --- |
| 15 targeted | distinct uncertain events |
| 5 random | confident mistakes can surface |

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

<!-- trainee-navigation -->
[← Previous — PCA, clustering, t-SNE and UMAP](ml-unsupervised.md) · [Next → — Probabilistic models in pictures](ml-probabilistic-survey.md)
<!-- /trainee-navigation -->
