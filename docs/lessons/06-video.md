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

A camera indoors films a street outdoors. Two annotators disagree and both have excellent eyesight. One labelled where the camera sits. The other labelled what fills the picture. Settle the wording before paying them to disagree on another hundred clips.

<a name="decide-what-the-clip-can-show"></a>

## A one-second sampling interval can hide a brief event

Define an ordinary-camera window from second 0 up to, but excluding, second 10. Sample once per second. A car enters at 3.2 and leaves at 3.8. Which frame proves it was there?

```python
for fps in (1, 5):
    times = [i/fps for i in range(10*fps)]
    print([t for t in times if 3.2 <= t < 3.8])
```

At one frame per second, none. Record decoded timestamps, sample interval, window stride and resolution. Decide what happens to short and corrupt inputs. A missing label, an undecodable file and a clear view with no car need different records.

Annotate a few varied clips. Review disagreements over sky-only and useful views. Road and sky can coexist, so independent questions deserve independent targets. Reserve a shared softmax for choices that exclude each other.

<a name="test-whether-order-matters"></a>

## Reverse the clip to separate motion from appearance

![The same three door angles can record opposite events.](../reading/assets/worked/dl-sequences-0.svg)

Reverse the sampled frames as in [the sequence lesson](../reading/dl-sequences.md). “Is the door visible?” should survive. “Does it open?” should change. A mean of frame vectors gives the same result both ways. A frozen video encoder with a small head might retain motion. Measure each question separately. Save the revision, transforms, pooling, shapes and timestamps. Keep overlapping windows together and test unfamiliar cameras.

Use the [open-model lesson](07-open-models.md) to check that text and video actually share a learned space. Try synonyms, negation and reversed events. Agree on an answer format and distinguish parsing failures from uncertain answers. Compare with independent labels.

<a name="add-a-question-without-breaking-the-old-ones"></a>

## Test cached features on the new question and replay the old questions

Can the cached vectors answer it? Compare annotation time, runtime, memory, internal availability and upkeep before replacing the encoder. A changed encoder can invalidate both vectors and heads. Replay the old questions too.

Restart the [handover notebook](../../labs/research/06-handover.md) with the service’s actual artifact and inference path. Trace decoding, sampling, transformations, representation, decision and serialization. Explain each shape and show an unreadable clip. Ask your agent about unfamiliar helpers, then trace a fresh example yourself.

<!-- trainee-navigation -->
[← Previous — Embeddings, VLMs and open-vocabulary detection](07-open-models.md) · [Next → — Answer three questions about a ten-second clip](../../labs/research/05-video.md)
<!-- /trainee-navigation -->
