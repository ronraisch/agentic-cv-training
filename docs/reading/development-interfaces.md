# HTTP, SQL, services and application boundaries

<!-- trainee-navigation -->
[← Previous — Types, decorators, concurrency and interactive experiments](python-tools.md) · [Next → — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Companion lab: [Labeling and persistence](../../labs/research/01-polygons.md) · [First SAM2 service](../../labs/research/01b-sam2-service.md) · [RabbitMQ recovery](../../labs/research/05b-rabbitmq-sam3-detector.md).

Frame 7 has one car. A worker counted it, saved the result and disappeared. The same job has just arrived again. Can we safely run it twice and still show exactly one result? Follow the point on the image, then follow the identity of the job.

<details>
<summary>Jump to a concept</summary>

- [The client sends (x, y). The array reads [row, column]](#requests-are-explicit-interfaces)

- [Where are annotations saved?](#sql-and-persistent-data)

- [Saving the result and acknowledging the job are separate steps](#services-queues-and-state)

- [Preserve the model version when comparing saved results](#research-interfaces)

- [Check that the client can reopen the result](#connecting-the-service-boundaries)

</details>

<a name="requests-are-explicit-interfaces"></a>

## The client sends (x, y). The array reads [row, column]

Start with the [FastAPI counting example](../../readings/research-api.html). Trace one JSON request into Python and the result back to the caller. The same pattern works with a more interesting input.

### Trace one image from request to response

The labeling app sends an image and asks a segmentation service which pixels belong to the selected object. The answer is a mask, a grid marking those pixels. Later we’ll use a simpler saved result, a car count, to isolate the retry problem. Both sides need to agree on what the request means. Does a point use pixel coordinates or values from 0 to 1? Are the coordinates relative to the uploaded crop or to the full image? A valid JSON object can carry the wrong answer to either question.

Draw a 6 × 4 test image and put a point at x=4, y=1. If the service reads the pair as row then column, it may reject row 4, since valid rows run from 0 to 3. A square image with a point on the diagonal would conceal the swap. Test a non-square case and mark the expected point on the image.

![A four-row, six-column grid with a marker at row 1, column 4.](assets/program-coordinate.svg)

Count from zero in both directions. A coordinate swap here crosses an image boundary. A swap of (2, 1) stays inside and silently moves the point.

The response has a contract too. A mask produced at model resolution must be mapped back to the agreed image resolution before the client draws it. Record those sizes and use a stable test request through both the service and the client. A unit test that only checks a 200 status cannot tell you whether the drawn mask lines up.

A client might send an HTTP POST request to create a job. The following JSON body is illustrative. Its point uses the original frame’s pixels. A retry for this exact operation reuses the key. A new point or a different model calls for a new operation.

```text
{"key":"J", "frame":7, "point_xy":[4,1], "model":"v2"}
```

The service should reject a reused key attached to a different request. Returning the same intended effect on repetition is called **idempotency**. A timeout only tells the caller it stopped waiting.

Follow a possible HTTP exchange. The client sends `POST /jobs`. POST is the method, `/jobs` the path, and the header `Content-Type: application/json` tells the service how to read the body above. Here `202 Accepted` with `{"job":"J"}` means the service accepted work. The client later asks `GET /jobs/J` for its status. Even a successful `200 OK` can carry `{"state":"pending"}`. Look inside the response before drawing anything.

A connection timeout means the client could not establish a connection in time. A read timeout can happen after the service saved J. Look up J or retry under the same key if the service supports that contract. A rejected point outside the image needs a corrected request. Check the ID, dimensions, required fields, encoding and size limits on both sides. Agree on an error format and API version. Log request IDs and keep authentication credentials and image data out of logs.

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

## Where are annotations saved?

A database lets the app retrieve saved records by image or job ID. The course labeling demo uses SQLite, a database in a local file. PostgreSQL, often called Postgres, is a database server that multiple applications can share. SQL is the language software uses to ask these systems for data. The [annotation example](../../readings/research-sql.html) shows what this looks like. You only need the concepts here.

### Trace one annotation through a retry

Suppose the client changes the point from (4, 1) to (2, 1) after a timeout but reuses J. Both could produce a count of one. Can comparing counts catch the mistake? The server must check the original request associated with J, including the image revision, point and model. Reject a changed request under the same key.

Now suppose the worker saves the result, then crashes before acknowledging the job. On redelivery the worker may run inference again. The app should still show just one result for J. Test by replaying J, reopening the image and checking that the saved annotation appears exactly once.

Keep status and result separate when inspecting failures. An HTTP response accepting work establishes that the request reached the application. A saved result establishes that work reached the store. A consumer successfully loading the result establishes the next boundary.

<a name="services-queues-and-state"></a>

## Saving the result and acknowledging the job are separate steps

In this example, version the point convention and the returned mask dimensions together. A change in either one can invalidate the overlay. Separate pure model prediction from transport and persistence so the same computation can be checked locally and through the actual consumer. A queue buffers jobs; a worker converts jobs into durable outputs. Define retryable errors, terminal errors and how partial results are recognized. A completed job is supported by a saved/reloaded artifact and a consumer check, not simply an in-memory flag.

<a name="start-with-a-case"></a>

## Handling a job that arrives a second time

A worker saves a prediction, then crashes before acknowledging its job. The broker later delivers that job again. Saving first protected the result, but it also left a window in which the same work can be repeated.

![Job J commits before the worker crashes. The broker retries J. Its unique key keeps a single result and the second worker acknowledges it.](assets/job-redelivery.svg)

ACK is the worker’s acknowledgment. The first worker never sends it. The second checks the stored result before acknowledging delivery. A new key on retry could create a second row.

Assume manual acknowledgements, a durable message and a broker that can redeliver after a worker disconnects. The worker sends an acknowledgement (ACK) to tell the broker it can retire the message. Send it too early and a crash can remove the only chance to finish. Send it after saving and the broker may still repeat a delivery.

| Crash point | Database | Broker can redeliver? |
| --- | --- | --- |
| Before commit | Empty | Yes |
| After commit, before ACK | J → 1 car | Yes |
| After commit and accepted ACK | J → 1 car | No, for this delivery |

In the table, a commit means the result has been saved durably. You can check this from the app by reopening the same job after the worker restarts.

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

## Preserve the model version when comparing saved results

A component contract includes data formats, units, label order, supported shapes and relevant numerical behavior. Keep experiment changes within authorized components and compare alternatives on the same held-out population. Preserve checkpoints/configurations and visual evidence for multiple runs so tradeoffs remain inspectable. A single “best” score can conceal better recall at a slightly larger compute cost or a severe failure on one camera.

<a name="connecting-the-service-boundaries"></a>

## Check that the client can reopen the result

The SAM2 and RabbitMQ assignments give these interfaces a concrete setting: a request becomes model work, an output is persisted and another component consumes it. In the active projects, following one result across these boundaries reveals what has actually completed and what could still be repeated after a failure.

<!-- trainee-navigation -->
[← Previous — Types, decorators, concurrency and interactive experiments](python-tools.md) · [Next → — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md)
<!-- /trainee-navigation -->
