# Types, decorators, concurrency and interactive experiments

<!-- trainee-navigation -->
[← Previous — Writing good code](good-code.md) · [Next → — HTTP, SQL, services and application boundaries](development-interfaces.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Why doesn’t adding workers make this faster?

A tool reads a file in 80 ms and scores it in 20 ms. Watch one worker for a second. If it spends most of that second waiting for storage, overlapping reads might help. If storage is already saturated, extra workers mostly wait together.

<details>
<summary>Jump to a concept</summary>

- [Type information is a contract to check](#type-information-is-a-contract-to-check)

- [Decorators and descriptors](#decorators-and-descriptors)

- [Concurrency starts with the bottleneck](#concurrency-starts-with-the-bottleneck)

- [Queues and failure](#queues-and-failure)

- [Streamlit and clear experiment controls](#streamlit-and-clear-experiment-controls)

- [Making a concurrency comparison useful](#making-a-concurrency-comparison-useful)

</details>

## Type information is a contract to check

Start by agreeing on what travels between workers. A Python annotation describes the expected type to readers and static checkers. Validate shape, dtype and allowed values when data enters from a file or service.

An annotation such as Iterable promises that a caller can iterate. It says little about length or whether a second pass works. Ask for a Sequence if indexing is essential. Use a dataclass to group related fields and an enum for a fixed vocabulary. A string from an HTTP request still needs parsing before it becomes an enum member.

## Decorators and descriptors

A decorator replaces a function with another callable. Wrap the reader with a timer and return its original result, even when that result is empty. A descriptor runs on attribute access. It’s how a function on a class becomes a method bound to an instance.

Writing @timer above a definition has the effect of rebinding the function name to timer(original). The decorator runs when Python executes the definition. Its wrapper runs on each call. Forward positional and keyword arguments, preserve metadata with functools.wraps and put elapsed-time recording in a finally block so exceptions remain visible.

Place a timer outside an lru_cache and it measures lookups, including hits. Place it inside and it sees only misses. A cached result can become stale when a function depends on a file whose contents change under a stable path. Include the version in the key.

A descriptor defines how attribute access behaves. A function stored on a class binds the instance when you read it through an object. A property can calculate a value at lookup time. Keep surprisingly expensive operations explicit so callers can see what repeated access costs.

### Self-check

A function caches results by filename. Its input file is overwritten under the same name. What should the cache design account for?

- A. The thread count

- B. The file version or content identity

- C. The function's return type annotation

- D. The caller's name

<details>
<summary>Show answer and explanation</summary>

**B. The file version or content identity**

The filename can stay constant while the bytes change. Include an identity for the actual input or invalidate the cache on replacement.

</details>

Run the same sensor-reading task using a direct function, a strategy or a pipeline. [Design patterns playground](../playgrounds/design-patterns.html)

## Concurrency starts with the bottleneck

For independent blocking reads, threads can overlap waiting. For Python loops that hold the interpreter lock, processes can run on separate cores, at the cost of starting workers and moving data. Native array operations may already use threads.

Concurrency allows tasks to overlap. Parallel execution means work happens simultaneously. A synchronous map may simply call the function one item at a time. Threads can overlap waiting, an async loop switches at suspension points, and processes have separate Python interpreters. A blocking decoder called directly inside an async handler can stall every pending request on that loop.

Before adding workers, compare a vectorized operation with your Python loop. Native libraries may already run several threads per process. Multiplying both worker counts can leave the machine spending more time scheduling than computing.

Time the same operation as a Python loop and as a NumPy expression. On a CPU the latter may use vector instructions or native threads. When a RabbitMQ worker already runs several decoders, bound both the number of messages in flight and the threads per decoder. Measure memory at peak load.

<a name="start-with-a-case"></a>

## Choosing workers for the work you actually have

At 100 ms per item a serial worker finishes about ten items per second. Two workers sharing one device that takes 80 ms per read can never sustain more than 12.5 reads per second if the device serializes them.

Suppose four files each need 40 ms of independent waiting and 10 ms of serialized computation. A serial run costs 200 ms. If all waits begin together and computation starts after 40 ms, the last result can arrive at 80 ms. A shared disk, process startup and serialization can erase much of that gain. Time the last result as well as the first.

![Four workers. Four times faster? One worker; Four workers; Scheduling overhead](assets/python-tools-toy.svg)

### Self-check

A standard GIL-enabled CPython workload spends nearly all its time in independent pure Python calculations. Which option is the most relevant parallel baseline?

- A. A timer around one function

- B. A process pool, measuring data-transfer overhead

- C. More threads in the same interpreter

- D. A larger queue with one worker

<details>
<summary>Show answer and explanation</summary>

**B. A process pool, measuring data-transfer overhead**

Separate processes can execute Python calculations in parallel. Serialization and startup costs still need to be included in the measurement.

</details>

## Queues and failure

A queue holds work until a consumer is ready. Bound its size so a fast reader slows down when scoring falls behind. Attach an ID to each job so an exception can be traced to the right file even when results arrive out of order.

If arrivals exceed completions by four frames a second, a queue with space for 120 frames fills in thirty seconds. Choose in advance whether to block the producer, reject work or drop stale frames. Preserve job IDs across retries and send permanently malformed inputs to a separate failure path. Acknowledging before saving risks losing work on a crash.

## Streamlit and clear experiment controls

Streamlit can rerun the script when a control changes. Keep the selected file and threshold visible. Cache expensive results using every input that changes them, including the model version.

In Streamlit, changing a widget can execute the script again from the top. Store the current selection in session state and cache a deterministic computation using its data and configuration. Changing a display palette should reuse predictions. Changing the model should invalidate them. Keep expensive operations behind an explicit action when a slider produces many intermediate values.

## Making a concurrency comparison useful

Use the same file list for every worker count. Time the entire run, count successful outputs and compare them by ID. A faster run that silently skipped slow files has answered a different question.

Prepare a manifest of inputs and compute a reference output for each. For every worker count, record cold start, steady-state throughput, tail latency, peak memory and failures. Sort by ID before comparing, because completion order can change. Repeat the run with one unreadable file to learn whether the other results survive.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://docs.python.org/3.11/howto/enum.html](https://docs.python.org/3.11/howto/enum.html)

- [https://docs.python.org/3/library/dataclasses.html](https://docs.python.org/3/library/dataclasses.html)

- [https://docs.python.org/3/library/functools.html#functools.lru_cache](https://docs.python.org/3/library/functools.html#functools.lru_cache)

- [https://docs.python.org/3/library/functools.html#functools.singledispatch](https://docs.python.org/3/library/functools.html#functools.singledispatch)

- [https://docs.python.org/3/library/queue.html](https://docs.python.org/3/library/queue.html)

- [https://docs.python.org/3/library/typing.html](https://docs.python.org/3/library/typing.html)

- [https://docs.streamlit.io/](https://docs.streamlit.io/)

- [https://docs.streamlit.io/library/get-started](https://docs.streamlit.io/library/get-started)

- [https://medium.com/data-science/10-fabulous-python-decorators-ab674a732871](https://medium.com/data-science/10-fabulous-python-decorators-ab674a732871)

- [https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)

- [https://stackoverflow.com/a/12179752](https://stackoverflow.com/a/12179752)

- [https://towardsdatascience.com/10-fabulous-python-decorators-ab674a732871](https://towardsdatascience.com/10-fabulous-python-decorators-ab674a732871)

- [https://towardsdatascience.com/type-hints-in-python-everything-you-need-to-know-in-5-minutes-24e0bad06d0b](https://towardsdatascience.com/type-hints-in-python-everything-you-need-to-know-in-5-minutes-24e0bad06d0b)

- [https://www.programiz.com/python-programming/decorator](https://www.programiz.com/python-programming/decorator)

- [https://www.programiz.com/python-programming/property](https://www.programiz.com/python-programming/property)

</details>

**Try it yourself**

The queue grows by four items a second. Readers deliver ten per second. What is the scoring rate?

<details>
<summary>Check my reasoning</summary>

Six per second, assuming no drops. Adding readers would fill the queue sooner.

</details>

<!-- trainee-navigation -->
[← Previous — Writing good code](good-code.md) · [Next → — HTTP, SQL, services and application boundaries](development-interfaces.md)
<!-- /trainee-navigation -->
