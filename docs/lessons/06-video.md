# Video representations and consumer questions

<!-- trainee-navigation -->
[← Previous — Embeddings, VLMs and open-vocabulary detection](07-open-models.md) · [Next → — Answer three questions about a ten-second clip](../../labs/research/05-video.md)
<!-- /trainee-navigation -->

## Is this camera indoors?

![A camera in a dark garage sees a sunny street through a wide rectangular doorway.](../reading/assets/openings/lesson-06.svg)

<details>
<summary>Check your prediction</summary>

The camera is inside. Most of its view is outside. Two annotators can disagree and both describe the scene truthfully. Choose whose question the label is meant to answer.

</details>

[Deep Learning syllabus](../syllabi/deep.md) · [Ordinary-camera video](../../labs/research/05-video.md) · [Operational handover](../../labs/research/06-handover.md)

Stand inside a garage and point a camera through an open door. Is this an indoor video? The answer changes depending on whether the user cares about the camera’s location or what fills the frame. Agree on examples like this before annotating a hundred clips.

## Decide what the clip can show

Use ordinary-camera recordings. Define the ten-second window, timestamps, sample interval, stride and resolution. Decide what to do with short or corrupt inputs. One frame can establish that a road is visible. To establish that a car passed, you need observations over time.

Road and sky can appear together. Give independent questions separate targets and reserve softmax for mutually exclusive choices. Keep missing labels, uncertain evidence and decoding errors distinct. Label a small diverse sample and review disagreements about sky-only or useful views.

## Test whether order matters

Try a frozen video encoder and a small head. Record the revision, transforms, sampled timestamps, pooling and intermediate shapes. Reverse a clip as in [the sequence lesson](../reading/dl-sequences.md). Evaluate each question separately, keep overlapping clips together and look for shortcuts tied to one camera.

Use the required [open-model lesson](07-open-models.md) to check whether text and video share a learned space. Equal vector lengths alone tell you little. Test synonyms, negation and event order. For generated answers, specify a format, parse failures and uncertainty. Check the answers against independent labels.

## Add a question without breaking the old ones

Compare annotation time, latency, memory, internal availability and maintenance. A new encoder can invalidate cached vectors and trained heads. Replay existing questions after any change and distinguish measured behaviour from expectations.

Build the [handover notebook](../../labs/research/06-handover.md) around the same artifact and inference path as the service. Restart it cleanly. Show decoding, sampling, transforms, representation, decision and serialization. Explain the shape at each step and what happens on an unreadable clip. Ask your agent about unfamiliar helpers, then trace a fresh example yourself.

<!-- trainee-navigation -->
[← Previous — Embeddings, VLMs and open-vocabulary detection](07-open-models.md) · [Next → — Answer three questions about a ten-second clip](../../labs/research/05-video.md)
<!-- /trainee-navigation -->
