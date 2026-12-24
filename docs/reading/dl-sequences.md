# RNNs, LSTMs, temporal models and video understanding

<!-- trainee-navigation -->
[← Previous — Feature maps: what the backbone keeps](dl-feature-maps.md) · [Next → — The Transformer: from translation to self-attention](dl-attention.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Did the door open or close?

Print three frames showing a closed door, a half-open door and an open door. Reverse their order. Every image is still there, yet the answer has changed.

Companion lab: [Ordinary-camera video](../../labs/research/05-video.md).

<details>
<summary>Jump to a concept</summary>

- [Time changes the task](#time-changes-the-task)

- [Recurrent state](#recurrent-state)

- [Video representations](#video-representations)

- [Sampling and realistic evaluation](#sampling-and-realistic-evaluation)

- [Pseudo-labels and teacher models](#pseudo-labels-and-teacher-models)

- [From clip classification to a working video path](#from-clip-classification-to-a-working-video-path)

</details>

## Time changes the task

A frame label describes a moment. A clip label can describe a transition. A temporal localization model must also find when it starts and ends. Choose the shortest piece of video that actually contains the evidence.

A clip label such as “someone entered” can be correct even if the event occupies only half a second. Frame classification asks what is visible at an instant. Temporal localization predicts an interval. Online detection must decide using only the past. When you define the target, include the latest acceptable decision time and whether a later correction counts as success.

<a name="start-with-a-case"></a>

## The same frames can describe opening or closing

Average the three frame vectors. Reversing them leaves the sum unchanged. Subtract the first opening angle from the last instead. The sign now distinguishes opening from closing, provided the camera and angle estimate are stable.

Give the three frames opening angles 0°, 45° and 90°. Their mean is 45° in either order. The signed changes are +45° twice for opening and −45° twice for closing. A model using two successive frames can represent that difference. A model receiving only the mean cannot reconstruct it. Reversing a held-out clip is a direct test when reversal changes the correct label.

![Same frames. Opposite action. Closed; Half open; Open](assets/dl-sequences-toy.svg)

## Recurrent state

A recurrent network updates a hidden state hₜ using the current frame and hₜ₋₁. An LSTM maintains a memory with learned gates controlling what to forget, add and expose. Across long clips, even a good memory needs useful sampled frames.

To count a crossing, store the last reliable side of a line for each identity. A recurrent network generalizes that hand-written state through $h_t=\phi(W_xx_t+W_hh_{t-1}+b)$. The matrices map the new input and previous state into a common width. The same parameters are reused at each step. During backpropagation through time, repeated Jacobian products can shrink or amplify gradients.

An LSTM updates memory through $c_t=f_t\odot c_{t-1}+i_t\odot g_t$. The forget gate f controls retained memory. The input gate i controls how much candidate g enters. The symbol ⊙ means elementwise multiplication. The output gate exposes $h_t=o_t\odot\tanh(c_t)$. If f stays near one and i near zero, memory can persist through many frames. Reset state when a new recording begins.

A gated recurrent unit (GRU) keeps one state. A reset gate controls how much old information enters the proposed update. An update gate blends the old state with the candidate. In the convention h = (1 − z)h_old + z h_candidate, z = 0.1 keeps 90% of the previous state. Check the convention in the implementation before interpreting a gate plot.

## Video representations

A 3D convolution slides across time as well as space. A frame encoder followed by a temporal model separates appearance from sequence reasoning. Temporal attention can connect distant moments at the cost of comparing many pairs.

A 3D filter of temporal width three reads three adjacent samples. At 25 sampled frames per second the first and last centres are 80 ms apart. At five per second the same filter spans 400 ms. A two-stream model can process appearance and motion separately. A temporal Transformer can connect distant observations directly, provided it receives time or position information. Compare the actual seconds seen by each architecture.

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

Sampling every second can skip a half-second event entirely. Try several starting offsets. Keep overlapping clips from the same recording in one split and restrict live predictions to frames available at decision time.

Inspect decoded timestamps because nominal frame rate can hide variable timing or missing frames. Keep windows from a shared recording together during splitting. For a tracklet, preserve identity and gaps. If an object disappears during the key transition, mark uncertainty instead of assuming the path between observations. Evaluate short and long events separately and count false alarms per monitored hour.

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

A teacher using the full recording can suggest labels for a smaller online model. Inspect transitions where future frames resolve ambiguity. A student seeing only the past may be unable to reproduce those labels.

Teacher errors are often correlated across adjacent frames. A single confident mistake can therefore generate hundreds of training targets. Review examples by event, retain confidence and model provenance and distinguish unlabelled frames from verified negatives. Hold out manually annotated recordings for evaluation. Compare the student against the teacher and a labelled-only baseline so you can measure what the extra data contributed.

In the RabbitMQ exercise, tie each SAM3 pseudo-label to its video, timestamp, prompt and model revision. A redelivered message must leave one training example. Otherwise repeated frames can gain extra weight and leak into another split if the split happens after export.

## From clip classification to a working video path

Run one clip forward, reversed and with shuffled middle frames. Compare event times and scores. If all three answers agree, inspect whether a static cue predicts the training labels.

Trace a ten-second source through decoding, timestamp selection, frame transforms, temporal pooling and the final answer. Store a small reproducible record of which timestamps actually reached the encoder. Run the same clip through the service and the restarted notebook. If answers differ, compare the selected frames before investigating model weights.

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
[← Previous — Feature maps: what the backbone keeps](dl-feature-maps.md) · [Next → — The Transformer: from translation to self-attention](dl-attention.md)
<!-- /trainee-navigation -->
