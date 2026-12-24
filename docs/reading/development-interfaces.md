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

- [A stable job ID as primary key prevents a second result on retry](#sql-and-persistent-data)

- [A database commit and a queue acknowledgement can come apart](#services-queues-and-state)

- [Preserve the model version when comparing saved results](#research-interfaces)

- [Check that the client can reopen the result](#connecting-the-service-boundaries)

</details>

<a name="requests-are-explicit-interfaces"></a>

## The client sends (x, y). The array reads [row, column]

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

## A stable job ID as primary key prevents a second result on retry

Why enforce uniqueness in SQL? Two workers can both look up J before either has written it. A primary key on the job column lets the database reject a second row even in that race. A foreign key can also require the job to exist in a separate jobs table.

Suppose that table contains J and K, but only J has a result. An inner `JOIN` pairs matching rows and hides K. A `LEFT JOIN` starting from jobs keeps K and fills the missing result with `NULL`. Which query would you use to find unfinished jobs?

```text
SELECT jobs.job
FROM jobs LEFT JOIN result ON jobs.job = result.job
WHERE result.job IS NULL
```

You get K. Testing `cars = 0` would instead find completed jobs reporting no cars. Count rows per job with `GROUP BY` before trusting totals from a join where both sides may repeat keys. Bind query inputs separately from SQL text as in the Python example below.

An index can accelerate selected access patterns but costs storage and write work. Query plans reveal what is actually scanned. A transaction groups operations that must succeed or fail together; isolation defines interactions with concurrent changes. Saving a prediction and marking a task complete in separate unprotected operations can leave contradictory state after a crash. Files and a broker may not share a single database transaction, so design recovery using stable IDs and explicit states.

### Trace one annotation through a retry

Suppose the client changes the point from (4, 1) to (2, 1) after a timeout but reuses J. Both could produce a count of one. Can comparing counts catch the mistake? The server must check the original request associated with J, including the image revision, point and model. Reject a changed request under the same key.

Now suppose the worker saves the result, then crashes before acknowledging the job. On redelivery the worker may run inference again. If the persistent result store enforces one result per job and the write is atomic, the committed result remains unambiguous. A plain read followed by an insert can race with another worker, which is why the database constraint and transaction matter.

Keep status and result separate when inspecting failures. An HTTP response accepting work establishes that the request reached the application. A saved result establishes that work reached the store. A consumer successfully loading the result establishes the next boundary.

<a name="services-queues-and-state"></a>

## A database commit and a queue acknowledgement can come apart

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

### Close the database between attempts and read the row back

A dictionary with `outputs.setdefault(job_id, prediction)` remembers one value until the process exits. To survive a restart, make the database enforce the same rule. Each call below opens the same temporary SQLite file, performs one transaction and closes the connection. SQL’s question marks bind the arguments separately from the query text.

```python
from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

def save(path, job, cars):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS result "
                   "(job TEXT PRIMARY KEY NOT NULL, cars INTEGER NOT NULL)")
        db.execute("INSERT INTO result VALUES (?, ?) "
                   "ON CONFLICT(job) DO NOTHING", (job, cars))
        saved = db.execute("SELECT cars FROM result WHERE job = ?",
                           (job,)).fetchone()[0]
        if saved != cars:
            raise ValueError("conflicting result")

with TemporaryDirectory() as folder:
    path = Path(folder) / "jobs.db"
    save(path, "J", 1)
    save(path, "J", 1)
    try:
        save(path, "J", 2)
    except ValueError as error:
        print(error)
    with closing(sqlite3.connect(path)) as reader:
        print(reader.execute("SELECT * FROM result").fetchall())
```

```text
conflicting result
[('J', 1)]
```

In `with closing(...) as db, db`, the second `db` manages the transaction. On exit it commits a successful write or rolls back on an exception. Then `closing` closes the connection. `(job,)` supplies one parameter and `fetchone()[0]` reads the first field of the returned row. The second insert meets the unique key and leaves the row untouched. The third attempt also leaves it alone, but reading back the stored count exposes a disagreement. That check matters for nondeterministic inference. Log a conflict for investigation instead of repeatedly retrying it.

This example assumes one count per job and a stable request already associated with J. It tests persistence across connections. A broker, file storage, concurrent workers and real process crashes need their own integration checks.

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

The SAM2 and RabbitMQ assignments give these interfaces a concrete setting: a request becomes model work, an output is persisted and another component consumes it. The archived HTTP/SQL outline did not specify separate exercises. In the active projects, following one result across these boundaries reveals what has actually completed and what could still be repeated after a failure.

<!-- trainee-navigation -->
[← Previous — Types, decorators, concurrency and interactive experiments](python-tools.md) · [Next → — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md)
<!-- /trainee-navigation -->
