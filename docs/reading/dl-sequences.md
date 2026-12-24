# RNNs, LSTMs, temporal models and video understanding

<!-- trainee-navigation -->
[← Previous — Detection, segmentation, OCR and the retained paper families](dl-detection.md) · [Next → — The Transformer: from translation to self-attention](dl-attention.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## A security camera hands you three photos. Did anyone open the door?

![Three unordered stills show the same door wide open, closed and partly open. The timestamps are missing.](assets/openings/dl-sequences.svg)

The camera lost its timestamps. Put the photos in one plausible order, then try another.

<details>
<summary>Check your prediction</summary>

Put the closed frame first and the open frame last. Now reverse them. Every pixel in the collection is unchanged, yet the event has reversed. A model that averages the frames gets exactly the same evidence in both directions.

</details>

Companion lab: [Ordinary-camera video](../../labs/research/05-video.md).

<details>
<summary>Jump to a concept</summary>

- [Time changes the task](#time-changes-the-task)

- [The same frames can describe opening or closing](#start-with-a-case)

- [Recurrent state](#recurrent-state)

- [Video representations](#video-representations)

- [Sampling and realistic evaluation](#sampling-and-realistic-evaluation)

- [Pseudo-labels and teacher models](#pseudo-labels-and-teacher-models)

- [From clip classification to a working video path](#from-clip-classification-to-a-working-video-path)

</details>

## Time changes the task

A door seen at 45° gives you a good answer to “is it ajar?” It gives you a terrible answer to “did it just open?” A frame label describes one moment. A clip label can describe a transition. A localization task also asks when it began and ended.

If an alert must fire before a person steps inside, put that deadline beside the label. A model allowed to inspect the whole visit has an easier job than the one answering live.

<a name="start-with-a-case"></a>

## The same frames can describe opening or closing

Recover the three angles 0°, 45° and 90°. Average them and you get 45°. Reverse the order. The mean is still 45°. The signed differences tell a completely different story.

![Each door passes through 45 degrees. Only the ordered frames tell us which way it moves.](assets/worked/dl-sequences-0.svg)

Each door passes through 45 degrees. Only the ordered frames tell us which way it moves.

```python
angles = [0, 45, 90]
for a in [angles, angles[::-1]]:
    print(sum(a)/len(a), [y-x for x,y in zip(a,a[1:])])
```

```text
45.0 [45, 45]
45.0 [-45, -45]
```

Averaging image embeddings has exactly the same problem. It doesn’t matter how clever the frame encoder is. A sum has forgotten the order. Subtraction works here because we measured one angle from a fixed viewpoint. The next question is how to learn which history to keep when our input is a whole image.

![Same frames. Opposite action. Closed; Half open; Open](assets/dl-sequences-toy.svg)

## Recurrent state

What must we remember to distinguish opening from closing? Think of a guard writing one note after every frame. At the start the note says closed. At the next frame it says partly open, previously closed. That tiny piece of state makes direction visible. A recurrent neural network (RNN) learns how to update a vector in place of the note using the current frame and previous state.

A long short-term memory network (LSTM) adds a memory cell. Learned gates control which values survive, which new evidence enters and which parts the next layer sees. Sketch two frames and the state between them. What should remain in memory if a passing person briefly blocks the door? What should be reset when we switch cameras?

## Video representations

A 3D convolution slides over time as well as space. A three-frame window spans 80 ms between its first and last centres at 25 samples per second. At five samples per second it spans 400 ms. Identical tensor shapes can represent five times as much movement.

A frame encoder followed by a temporal model lets you compare appearance and order separately. A two-stream design can give motion and colour different paths. Temporal attention lets distant moments exchange information directly if you provide their positions. Run the reversed clip through each candidate. If a direction-sensitive answer stays fixed, inspect the inputs before blaming the architecture.

### Self-check

A model averages frame embeddings. What happens to that average if the exact same frames are reversed?

- A. It becomes the last frame embedding

- B. It stays the same

- C. It gives twice the original value

- D. It changes sign

<details>
<summary>Show answer and explanation</summary>

**B. It stays the same**

A mean depends on which vectors are included, and reversing their order leaves it unchanged. A direction-sensitive task needs order information.

</details>

## Sampling and realistic evaluation

A half-second opening can fall entirely between samples one second apart. Draw the event on a timeline and slide the sampling grid. Test a few starting offsets. Read timestamps from decoded frames, especially when recordings skip frames or vary their rate.

Keep overlapping clips from one source together. For a tracklet, preserve gaps and object identity. If the transition falls inside an occlusion, let the label reflect uncertainty. Report performance for short events separately and count false alarms per hour. A model can look excellent on long clips while missing every brief entry.

### Self-check

You generate overlapping clips from long recordings. Which split best tests performance on unseen recordings?

- A. Split by recording before extracting clips

- B. Assign every other clip to validation

- C. Split individual frames independently

- D. Select clips with the highest model confidence

<details>
<summary>Show answer and explanation</summary>

**A. Split by recording before extracting clips**

Grouping by recording prevents nearby or shared frames from appearing on both sides of the evaluation.

</details>

## Pseudo-labels and teacher models

A teacher allowed to see the complete recording can infer that the visitor went inside. The online student might still be watching a hand reach for the handle. Inspect what was knowable at the student’s deadline before treating teacher disagreement as a mistake.

One bad pseudo-label can recur across hundreds of neighbouring frames. Review by event, record teacher revision, timestamps, prompt and confidence, and keep unknown frames distinct from verified negatives. In the RabbitMQ exercise, make a redelivery of one SAM3 job produce one durable training record. Split by video before exporting clips. Compare with a labelled-only baseline on independently reviewed recordings.

## From clip classification to a working video path

Choose one ten-second clip. Record which timestamps reach the encoder, the frame shapes, the pooled representation and the fields returned to the consumer. Replay it after a clean notebook restart and through the service. If the answers differ, compare the chosen timestamps first.

Finally reverse it. You now have two inputs with exactly the same pictures and a different correct answer. That’s a much harder test to bluff than a demonstration on one familiar clip.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://colah.github.io/posts/2015-08-Understanding-LSTMs/](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)

- [https://cs231n.stanford.edu/slides/2025/lecture_10.pdf](https://cs231n.stanford.edu/slides/2025/lecture_10.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_7.pdf](https://cs231n.stanford.edu/slides/2025/lecture_7.pdf)

</details>

**Try it yourself**

Can a 30 fps recording guarantee that a model sampling once per second sees a 0.4 s event?

<details>
<summary>Check my reasoning</summary>

No. The recording may contain twelve event frames while the selected sequence contains none.

</details>

<!-- trainee-navigation -->
[← Previous — Detection, segmentation, OCR and the retained paper families](dl-detection.md) · [Next → — The Transformer: from translation to self-attention](dl-attention.md)
<!-- /trainee-navigation -->
