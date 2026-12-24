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

- [Requests are explicit interfaces](#requests-are-explicit-interfaces)

- [SQL and persistent data](#sql-and-persistent-data)

- [Services, queues and state](#services-queues-and-state)

- [Research interfaces](#research-interfaces)

- [Connecting the service boundaries](#connecting-the-service-boundaries)

</details>

## Requests are explicit interfaces

HTTP gives the caller a method, a destination, a body and a status. A service can accept a long job with 202 and return an ID. The caller can use that ID to check whether the report is ready.

### Trace one image from request to response

A client sends an image ID and a click. Suppose the original has six columns and four rows and the preview doubles both dimensions. Under an edge-coordinate convention a preview click at (8, 4) maps to (4, 2). The array lookup uses row 2, column 4. Padding must be removed before scaling. Return coordinates in a named frame so the caller can undo the transformation.

HTTP separates headers, method, target and body. Use a read request to retrieve a result and a creation request to submit work. Validate the media type and payload, set a timeout and inspect the status before decoding the body. A timeout leaves the server’s completion state unknown. Retrying safely requires a stable request identity.

A TCP connection tells you the server accepted a connection. A connect timeout limits this first wait. A read timeout limits waiting for incoming data under the client’s rules. A successful response can still contain unusable JSON. Validate required fields, mask dimensions, units and payload size before storing a result. Retry transient failures only when the request can be repeated safely.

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

## SQL and persistent data

Give each logical request a stable key. A unique constraint lets the database arbitrate simultaneous inserts. A transaction groups related database writes so they commit together or roll back together.

Create an annotation row with a primary key and a foreign key to the frame. A uniqueness rule on frame alone would forbid two objects in one image. Choose the logical key at the granularity of a single submission. Use bound parameters for values so text remains data. An index speeds lookup at the cost of storage and maintenance on writes.

Try SELECT f.id, COUNT(a.id) FROM frames f LEFT JOIN annotations a ON a.frame_id = f.id GROUP BY f.id. The left join keeps a frame with no annotations. Its annotation columns are NULL, so COUNT(a.id) returns zero when IDs are non-null in real rows. COUNT(*) would count the placeholder row and report one. An inner join would lose that frame entirely.

### What happens after a lost response?

Replay a submission for frame 7 after the response is lost. In one transaction, claim the request ID and record its durable state. A competing insert can fail the unique constraint. Read the existing record and compare its payload before returning a saved result. Reusing a key for different data is a conflict.

## Services, queues and state

A broker delivers messages. A worker takes a message, computes a result and acknowledges completion. If delivery can repeat, the durable record must survive the worker that created it.

A synchronous handler keeps a connection open while work runs. A queued design returns a job identifier and makes pending, running, completed and failed states observable. Decide who owns transitions and what happens when a worker disappears. Bound the number of deliveries held by each GPU worker so queued jobs stay available to other consumers.

<a name="start-with-a-case"></a>

## Handling a job that arrives a second time

Make retries idempotent, meaning they leave the same observable result. For an existing completed key, return its report. For an unfinished key, distinguish an active owner from an abandoned attempt before taking over.

The dictionary example demonstrates a single process receiving the same ID twice. It ends with one record. Restart the process and that memory is gone. Start two workers and each has its own dictionary. For durable deduplication, enforce the key in shared storage and publish a complete result before acknowledging the message.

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

## Research interfaces

Tie the key to the input version, preprocessing, model and requested settings. A new threshold may legitimately produce a new report. Store units and coordinate conventions so another service can read it.

A model interface needs enough information to reconstruct a prediction. Include the input identity, image dimensions, coordinate system, checkpoint and preprocessing version. For masks, specify which label means missing data and how resizing works. For failures, return a reason and whether retrying could help. Test the smallest valid response with a real downstream reader.

## Connecting the service boundaries

Walk through a crash after saving a file but before committing the database row. A database transaction alone can’t roll back that file. Use a stable location and verify the finished artifact before publishing its reference.

Follow a prompt into the SAM2 service and map its mask back onto the source. Then follow a RabbitMQ job through delivery, prediction, durable storage and acknowledgement. Interrupt a test run after storage. A successful replay should recover the same result ID and leave one published artifact. That experiment checks a property an ordinary successful request never exercises.

**Try it yourself**

Why can two workers both pass a check that no row exists?

<details>
<summary>Check my reasoning</summary>

They can read before either inserts. Enforce uniqueness at the write and handle the losing attempt by looking up the winner.

</details>

<!-- trainee-navigation -->
[← Previous — Types, decorators, concurrency and interactive experiments](python-tools.md) · [Next → — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md)
<!-- /trainee-navigation -->
