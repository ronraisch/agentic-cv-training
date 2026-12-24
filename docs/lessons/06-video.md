# Video representations and consumer questions

<!-- trainee-navigation -->
[← Previous — Embeddings, VLMs and open-vocabulary detection](07-open-models.md) · [Next → — Answer three questions about a ten-second clip](../../labs/research/05-video.md)
<!-- /trainee-navigation -->

[Deep Learning syllabus](../syllabi/deep.md) · [Ordinary-camera video](../../labs/research/05-video.md) · [Operational handover](../../labs/research/06-handover.md)

Begin with the required [open-model introduction and intuition probe](07-open-models.md). This short companion is optional when you can already explain the decisions below.

## Ten clear frames can give the wrong answer about ten seconds

A handheld camera points at the sky, dips toward a road at 4.25 seconds and points upward again at 4.75 seconds. Suppose the consumer counts any visible road and requires sky throughout the entire clip for “sky only.” Which answers can you justify if you inspect one frame per second?

![Timeline A samples integer seconds and misses the shaded half-second interval. Timeline B samples half seconds and catches it at 4.5.](../reading/assets/cv-sampling-phase.svg)

The orange interval is the only road view. Both rows take ten samples. Moving the first sample by half a second changes the evidence, even with a perfect frame classifier.

```python
def road_samples(offset_ms):
    times = range(offset_ms, 10_000, 1_000)
    return [t for t in times if 4_250 <= t < 4_750]

assert road_samples(0) == []
assert road_samples(500) == [4500]
assert road_samples(750) == []  # interval ends before this sample
```

This calculation assumes exact observation times. When decoding, keep actual frame timestamps and record how you select a nearby frame. Repeated frames can look like extra evidence. Specify the ten-second window, starting offset, stride, resolution and behavior on short or corrupt input. A positive sample can establish presence under this rule. Ten negative samples cannot prove continuous absence.

**Change the input.** Keep the half-second offset but let the camera dip from 4.60 to 4.90 seconds. Would either schedule see the road?

<details>
<summary>Check the timestamp gap</summary>

Neither schedule samples inside the interval. In the combined schedule the samples around the dip are 4.5 and 5.0 seconds. Even combining the two sets leaves gaps. A guarantee would require an assumption about the shortest event and a bound on the largest actual sampling gap.

</details>

## Ask about the view before choosing the labels

Use ordinary ground, vehicle or handheld cameras. Satellite ground resolution and viewing angles have no role here. Suppose the camera films through a window from inside a building. “Where is the camera?” and “What scene is visible?” can have opposite answers. Agree with the mentor on which one matters and how to handle mixed views. Clarify whether useful information has a separate definition.

For the complete example above, assume that the visible scene determines indoor or outdoor and all views are outdoors.

| Question | Complete clip | Evidence from row A alone |
|---|---|---|
| Is there a road? | Yes | None observed, brief views possible |
| Indoors or outdoors? | Outdoors | All samples look outdoors |
| Only sky? | No | All samples show sky, gaps remain |

Road and outdoor can both be true. A single softmax across road, outdoor and sky forces those answers to compete. Give separate questions their own outputs. Within one question, mutually exclusive classes may still share a softmax. Mark missing annotations so they contribute no supervised loss for that question.

Distinguish an ambiguous label, insufficient evidence for a prediction and a decode error. Agree how each appears in the service response. Label a small diverse set first and discuss disagreements before scaling up.

## Mean pooling loses order even when it sees every frame

A frame encoder might produce one road score per sample. Consider [0, 0, 1, 1] and its reversal [1, 1, 0, 0]. Both average to 0.5. Even a perfect downstream head given only that mean cannot tell whether the road entered or left the view. The argument holds coordinate by coordinate for averaged frame vectors. A video encoder may already mix time before pooling, so inspect what it actually computes.

For a first baseline, compare a runnable clip classifier or a frozen representation with a small learned head against held-out clips. Keep overlapping windows from one recording together. Report each question separately and test an unfamiliar camera. Cropping a camera-specific overlay can expose a shortcut. Reverse a clip as a diagnostic for an ordered question. Road presence should survive reversal. Entering and leaving should swap.

**Would max pooling fix the clip classifier?** Try the road scores [0, 0, 1, 0] with a cutoff of 0.5. The mean misses the road and the maximum catches it. Now imagine that 1 was a false alarm on a roof. The maximum still says road. Neither rule helps row A, which never sampled the road. To separate sampling misses from pooling errors, record the frame times and scores before changing the model.

## Similarity, fluent answers and evidence are different quantities

Equal dimensions do not align text and video vectors. A shared space needs learned alignment. Even there, a similarity score needs calibration before you interpret it as probability. Test “road,” a near-synonym and a negation on the same clips. Check temporal claims separately.

If you try a vision-language model, define a structured answer, validate parsing and evaluate abstentions on independent labels. Suppose the model answers six of ten road questions and gets all six right. Report 6/6 correct among answers and 6/10 coverage. Inspect the other four clips for the brief views the consumer cares about. A few still frames can support a scene description while missing the half-second road view. A larger model receiving the same ten frames has no extra visual evidence. Compare labeling effort, time to add a capability, latency, memory, internal availability and maintenance. Fixed benchmark categories may differ from a consumer’s changing definitions.

## Reproduce one answer after a clean restart

Trace one clip through decoding, sampling, transforms, encoding, decision and serialization. For example, ten RGB frames might start as (10, H, W, 3). A frame encoder accepting channels first could receive (10, 3, 224, 224) after resizing and reordering. If it returns (10, D), averaging along the first axis gives one D-dimensional vector. Check actual dimensions and normalization against the model contract.

Record the artifact revision, sampling policy, pooling and preprocessing. An encoder change can invalidate features, caches and trained heads. Preserve previous answers in regression cases and distinguish tested behavior from assumptions. In the [self-contained notebook](../../labs/research/06-handover.md), reproduce the same service inference with the same artifacts, including unknown and error responses, after a clean restart. Use the approved agent while learning. Explain the critical lines and imported helpers yourself during teach-back.

<!-- trainee-navigation -->
[← Previous — Embeddings, VLMs and open-vocabulary detection](07-open-models.md) · [Next → — Answer three questions about a ten-second clip](../../labs/research/05-video.md)
<!-- /trainee-navigation -->
