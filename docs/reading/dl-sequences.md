# RNNs, LSTMs, temporal models and video understanding

<!-- trainee-navigation -->
[← Previous — Detection, segmentation, OCR and the retained paper families](dl-detection.md) · [Next → — The Transformer: from translation to self-attention](dl-attention.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Can two clips have identical frames and opposite labels?** A door moves from closed to open. Play the clip backward. Every frame detector returns exactly the same set of opening angles, yet an alarm for a closing gate should change its answer.

Companion lab: [Ordinary-camera video](../../labs/research/05-video.md).

A video is a sequence of frames. A frame classifier can answer a question about one picture. A clip model also has to decide what information to preserve across time. Average appearance is enough for some questions, while direction, duration and order are essential for others.

<details>
<summary>Jump to a concept</summary>

- [Time changes the task](#time-changes-the-task)

- [A state update preserves evidence of direction](#worked-dl-sequences)

- [RNNs update a state and LSTMs learn how much to keep](#recurrent-state)

- [Video representations](#video-representations)

- [Sampling can erase a short event before the model runs](#sampling-and-realistic-evaluation)

- [Pseudo-labels and teacher models](#pseudo-labels-and-teacher-models)

- [From clip classification to a working video path](#from-clip-classification-to-a-working-video-path)

</details>

## Time changes the task

A frame model sees appearance at one time. A video model may need action order, duration, motion and interactions. A sequence has timestamps, sampling rate and possibly gaps. Uniformly taking every tenth frame means a different temporal interval at different frame rates. Define whether the output is per clip, per frame, per track or an event with start/end boundaries.

<a name="start-with-a-case"></a>

## The same frames can describe opening or closing

A clip shows a door moving from closed to open. Reverse the frames and it shows the opposite action. The individual appearances are unchanged; only their order differs.

![Same frames. Opposite action. Closed; Half open; Open](assets/dl-sequences-toy.svg)

A baseline that averages independent frame embeddings loses that order. It may recognize the door or the scene very well while lacking the information needed to distinguish these two actions. Temporal models provide ways to preserve or combine evidence across time, each with its own assumptions.

The useful starting point is therefore the temporal information the output requires: order, motion, duration or context.

<a name="worked-dl-sequences"></a>

## A state update preserves evidence of direction

Use 0 for closed, 1 for halfway and 2 for open. Compare [0, 1, 2] with [2, 1, 0]. At each step keep half the old state and add half the new measurement. Expanding the recurrence gives h₃ = x₁/8 + x₂/4 + x₃/2 when h₀ = 0. Later frames count more. Compare the two passes.

![Opening state · Closing state — frame 1 → 0, 1 / frame 2 → 0.5, 1 / frame 3 → 1.25, 0.5](assets/probe-sequences.svg)

Both clips have mean opening angle 1. Their final states differ by 0.75. The filter remembers recency, which alone cannot prove motion.

```python
def trace(xs):
    h = 0
    for x in xs:
        h = (h + x) / 2
        yield h
rows = list(zip(trace([0,1,2]), trace([2,1,0])))
assert rows[-1] == (1.25, .5)
print(rows)
```

Can a closing door tie our opening clip exactly? Try [2, 2, 1]. The states are 1, 1.5 and 1.25. The final state matches even though the door went the other way. If direction matters, compare endpoint differences and test clips from different starting angles. A learned recurrent cell can learn what to retain, but the evaluation still has to catch this shortcut.

<a name="recurrent-state"></a>

## RNNs update a state and LSTMs learn how much to keep

What is an RNN? Watch a door open one frame at a time. A recurrent neural network combines each frame with a short summary of earlier frames. It passes the updated summary to the next step. A simple cell computes `h = tanh(a × old_h + b × x + c)`. It reuses the same learned weights at every step. The function tanh squeezes values into the range from −1 to 1. Training follows the chain of updates backward and adds each step’s contribution to the shared weights. In our simpler filter the influence of an old measurement halves every frame. After ten more frames only 1/1,024 of its original influence remains.

What does a long short-term memory network (LSTM) add? A memory cell with learned gates controls which information to keep, which to replace and which to expose. Each gate produces a fraction between zero and one from the current input and previous hidden state. The candidate proposes a new value to write. The cell carries its memory forward separately from the hidden state it exposes.

![Forget gate · how much survives? — old memory 0.8 × keep fraction 0.5 = 0.4 · Input gate · what enters? — candidate 0.6 × write fraction 0.5 = 0.3 · Cell update · add the two paths — retained 0.4 + written 0.3 = memory 0.7 · Output gate · what reaches the next reader? — 0.5 × tanh(0.7) ≈ 0.302](assets/gate-update.svg)

Trace one coordinate. Retain 0.8 × 0.5 and write 0.6 × 0.5 to get 0.7. The hidden state is 0.5 × tanh(0.7) ≈ 0.302. Close just the output gate to zero. The hidden value drops to zero but the memory passed to the next step still holds 0.7.

Cover the last frame. If the door is halfway open, the previous memory can still distinguish a door moving toward closed from one moving away. If both clips start halfway through the motion, the network may need more observations before it can decide.

## Video representations

A frame encoder with temporal pooling is a simple baseline. It can recognize static context but may discard order: opening and closing a door can have similar pooled features. A 3D convolution filters across space and time, while factorized spatial/temporal layers trade capacity and cost. Two-stream approaches combine appearance and motion representations such as optical flow, whose preprocessing has its own failure modes and compute. Temporal attention can connect distant frames but requires explicit timing/position and can be expensive with many spatial tokens.

### What information does the clip representation keep?

Consider two three-frame clips with a tracked position sequence `[0, 1, 2]` and `[2, 1, 0]`. Both have mean position 1. If the task asks whether an object appears near the centre on average, that feature can be useful. If it asks which way the object moves, the first-to-last difference distinguishes the clips immediately. A model cannot recover order from an average that discarded it.

Frame sampling can remove evidence even before the model combines it. If an object is visible for only one of ten frames, a sampler taking every fifth frame may miss it. Increasing the sampling rate can improve coverage and increase compute. Preserve timestamps so that the same number of frames is not silently treated as the same duration when clips have different frame rates.

In an evaluation, compare clips on which order matters with clips on which appearance alone suffices. A strong average-frame baseline on a road-presence question does not tell you whether it can recognize an action. Split by source video before sampling clips to keep related frames together.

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

<a name="sampling-and-realistic-evaluation"></a>

## Sampling can erase a short event before the model runs

A barrier drops at 2.1 seconds and rises again at 2.4. A sampler taking frames at 2.0 and 2.5 sees it raised twice. Move the sampling clock by 0.25 seconds and the same model now gets a useful frame. Evaluate several offsets before attributing a missed event to the recurrent state.

![At two frames per second a 0.25 second offset changes a miss to a hit for a barrier closed between 2.1 and 2.4 seconds.](assets/barrier-sampling.svg)

Both clocks sample twice a second. Only the second clock samples inside the yellow interval. The missing observation never reaches the sequence model.

Short clips can miss rare events; long clips increase context but mix irrelevant content. Sample using the deployment event duration, preserve actual timestamps and evaluate sensitivity to speed and gaps. Split by source video/session/camera as appropriate. Random frame splits reward memorizing backgrounds. Report latency from observed input to a decision, not just the model forward time. A clip-level score does not establish accurate event boundaries or stable online alerts.

A **tracklet** is a short, time-ordered fragment of observations that a tracker has linked to one apparent object. An **identity switch** happens when the tracker begins following a different object under the same track ID. A missed detection can leave a gap or split the fragment. Camera motion can make a stationary object move in pixel coordinates. For event systems, define when repeated detections become one event and how cooldown periods affect precision and recall. A person appearing in many adjacent frames should not count as dozens of independent successes. Include empty scenes, partial actions and camera transitions among qualitative cases.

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

A strong teacher can generate candidate annotations at scale, but its errors become training data. Audit randomly selected frames as well as high-confidence proposals so missed objects become visible. Keep teacher identity, prompt, confidence filters and export geometry with the dataset version. Do not evaluate on the same unverified pseudo-labels used for training. Measure the student on independently checked frames from held-out videos.

## From clip classification to a working video path

The ordinary-camera project introduces temporal decisions separately from the satellite and airborne tasks. Its baseline gives a concrete place to examine sampling and event definitions. The RabbitMQ/SAM3 exercise adds batch processing and pseudo-labels, where durable outputs and independently checked, source-separated evaluation frames matter as much as model training.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://colah.github.io/posts/2015-08-Understanding-LSTMs/](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)

- [https://cs231n.stanford.edu/slides/2025/lecture_10.pdf](https://cs231n.stanford.edu/slides/2025/lecture_10.pdf)

- [https://cs231n.stanford.edu/slides/2025/lecture_7.pdf](https://cs231n.stanford.edu/slides/2025/lecture_7.pdf)

</details>

<!-- trainee-navigation -->
[← Previous — Detection, segmentation, OCR and the retained paper families](dl-detection.md) · [Next → — The Transformer: from translation to self-attention](dl-attention.md)
<!-- /trainee-navigation -->
