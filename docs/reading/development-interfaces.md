# HTTP, SQL, services and application boundaries

<!-- trainee-navigation -->
[← Previous — Types, decorators, concurrency and interactive experiments](python-tools.md) · [Next → — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## The worker died. Did the report survive?

![Job 17 saved a report at 09:01. The worker crashed before confirming it and the queue delivered job 17 again at 09:02.](assets/openings/development-interfaces.svg)

The job arrives again. Do you write a second report, skip the job or look for evidence first?

<details>
<summary>Check your prediction</summary>

The queue knows whether the worker acknowledged the message. It cannot infer what happened to the report. Give both deliveries the same durable job ID and let storage settle the question.

</details>

Companion lab: [Labeling and persistence](../../labs/research/01-polygons.md) · [First SAM2 service](../../labs/research/01b-sam2-service.md) · [RabbitMQ recovery](../../labs/research/05b-rabbitmq-sam3-detector.md).

<details>
<summary>Jump to a concept</summary>

- [Send the click in the coordinate system the API expects](#requests-are-explicit-interfaces)

- [SQL keys connect a click to one frame](#sql-and-persistent-data)

- [A job ID lets the client retry without duplicating work](#services-queues-and-state)

- [A crash after saving can deliver the same job twice](#start-with-a-case)

- [Save enough metadata to reproduce the exact mask](#research-interfaces)

- [Trace a click from preview pixels to the saved result](#connecting-the-service-boundaries)

</details>

<a name="requests-are-explicit-interfaces"></a>

## Send the click in the coordinate system the API expects

<a name="trace-one-image-from-request-to-response"></a>

### Trace the image ID and coordinates through the request

A user clicks a car and asks the service for its mask. The preview is 12 pixels wide and 8 high. The original is 6 by 4. In edge coordinates, the click (8, 4) maps to (4, 2). Which array element do you read?

![The click keeps its relative position. Its row and column change with scale.](assets/worked/development-interfaces-0.svg)

The click keeps its relative position. Its row and column change with scale.

Read row 2, column 4. For a padded preview, subtract the padding first and then divide by the scale. The response needs its own coordinate convention. Otherwise a perfectly good mask will land beside the car.

HTTP gives the client a method, path, headers and body. Define the JSON fields, encoding and size limit. A connect timeout bounds the first wait for a connection. A read timeout limits waiting for incoming data under the client’s rules. A 200 response can still contain invalid coordinates. A 202 response can mean the work was accepted and a job ID is ready to poll.

### Self-check

A client times out after sending a create-job request and retries. What helps the server recognize that both requests refer to one intended job?

- A. A different server port for each retry

- B. A longer display title

- C. A stable request key reused across retries

- D. A new random job ID on every retry

<details>
<summary>Show answer and explanation</summary>

**C. A stable request key reused across retries**

A stable key gives the server an identity it can look up when a request may already have succeeded.

</details>

<a name="sql-and-persistent-data"></a>

## SQL keys connect a click to one frame

One click creates a row. Give it a primary key and a foreign key identifying the frame. A unique constraint on frame ID alone would ban a second car. Make the submission ID unique instead. Bind request values as SQL parameters. Add an index for frequent lookups and account for its write cost.

| Click ID | Frame ID | Point |
| --- | --- | --- |
| 42 | 7 | (4, 2) |
| 43 | 7 | (5, 2) |

To count annotations, start from frames and LEFT JOIN annotations on frame ID. Group by frame ID and compare COUNT(*) with COUNT(annotations.id). A frame without a match still gets a placeholder row. The first count reports one. The second skips its NULL ID and reports zero. An inner join drops the empty frame entirely.

Now replay the click after a network timeout. A transaction can reserve its key and record its state together. If another insert already owns that key, compare the saved payload before reusing its result. An ID reused for a different click deserves a conflict.

<a name="services-queues-and-state"></a>

## A job ID lets the client retry without duplicating work

A synchronous handler keeps the caller waiting while the model runs. A queued worker can finish later. Give the caller a way to distinguish pending, active, completed and failed work. Who can reclaim an abandoned job? What happens if two workers think it belongs to them?

| Attempt | Request key | Saved jobs |
| --- | --- | --- |
| Create | job-17 | 1 |
| Retry | job-17 | 1 |

Try delivering the same job twice to a database with a uniqueness constraint. Count what survives.

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY)")
with db:
    for job in [17, 17]:
        db.execute("INSERT INTO jobs VALUES (?) "
                   "ON CONFLICT(id) DO NOTHING", (job,))
print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])
db.close()
```

```text
1
```

The database enforces a single row even when you ask twice. In a real service compare payloads, handle conflicts explicitly and avoid publishing a reference until the artifact is complete.

<a name="handling-a-job-that-arrives-a-second-time"></a>

<a name="start-with-a-case"></a>

## A crash after saving can deliver the same job twice

Job 17 saves its mask. Before the worker can acknowledge delivery, the process disappears. The queue has good reason to deliver it again. We want a repeated attempt to leave the same observable result. That property is idempotence.

The dictionary below handles two calls inside one process. Restart it and the memory disappears. Two workers also have two dictionaries. Shared durable storage is the missing ingredient. If the report lives outside the database, a rolled-back row cannot undo a file write. Use a stable artifact location and check its contents on recovery.

![Saved. Crashed. Delivered again. Save output; Crash before ACK; Same job redelivered](assets/development-interfaces-toy.svg)

```python
outputs = {}

def save_once(job_id, prediction):
    return outputs.setdefault(job_id, prediction)

save_once("frame-7", {"cars": 1})
save_once("frame-7", {"cars": 1})  # Redelivery, same identity.
print(len(outputs))
```

```text
1
```

### Self-check

A worker saves its output, then crashes before acknowledging the message. What can happen?

- A. The saved result proves the broker acknowledged it

- B. The message can never be delivered again

- C. The message may be redelivered and must be safe to replay

- D. The broker automatically deletes the saved result

<details>
<summary>Show answer and explanation</summary>

**C. The message may be redelivered and must be safe to replay**

Saving and acknowledgement are different operations. Durable, idempotent writes handle replay after the gap between them.

</details>

<a name="research-interfaces"></a>

## Save enough metadata to reproduce the exact mask

Open the saved result as a teammate would. Can you identify the exact source image, its original dimensions, the annotation convention, model revision and transforms? Does a mask value of zero mean background or missing data? Decode a small example through the real consumer and overlay it on the source.

| Same model | Image crop | Threshold |
| --- | --- | --- |
| Mask A | full frame | 0.50 |
| Mask B | full frame | 0.75 |

Write failure responses with the same care. An operator needs the failing input ID and a reason. An automated caller needs to know whether a retry could plausibly help.

<a name="connecting-the-service-boundaries"></a>

## Trace a click from preview pixels to the saved result

Trace the click through SAM2 and back to the original pixels. Then repeat the thought experiment for a RabbitMQ worker with bounded GPU concurrency. Interrupt a test after saving the artifact and before acknowledgement. On replay look for one durable result, one stable ID and a mask that still covers the clicked car. You have just tested three properties that a successful HTTP request alone could never establish.

![A preview with twice the resolution needs both click coordinates divided by two.](assets/atlas/4-5.svg)

**Try it yourself**

Why can two workers both pass a check that no row exists?

<details>
<summary>Check my reasoning</summary>

They can read before either inserts. Enforce uniqueness at the write and handle the losing attempt by looking up the winner.

</details>

<!-- trainee-navigation -->
[← Previous — Types, decorators, concurrency and interactive experiments](python-tools.md) · [Next → — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md)
<!-- /trainee-navigation -->
