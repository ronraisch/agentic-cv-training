# Types, decorators, concurrency and interactive experiments

<!-- trainee-navigation -->
[← Previous — Writing good code](good-code.md) · [Next → — HTTP, SQL, services and application boundaries](development-interfaces.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Four workers just joined. Why is there still a queue?

![A timeline shows three reads taking turns on one disk. Scoring each file takes only 20 ms after its 80 ms read.](assets/openings/python-tools.svg)

The disk handles one read at a time. Can another worker make it finish a read sooner?

<details>
<summary>Check your prediction</summary>

The disk serves one request at a time. Even with four workers, every file needs its own 80 ms turn. A scorer can overlap the next read. Another reader can only wait.

</details>

<details>
<summary>Jump to a concept</summary>

- [An iterable may only give you one pass](#type-information-is-a-contract-to-check)

- [Decorator order decides whether the timer sees cache hits](#decorators-and-descriptors)

- [Overlap disk reads with scoring to keep both busy](#concurrency-starts-with-the-bottleneck)

- [Threads overlap waiting. Processes can split Python computation](#start-with-a-case)

- [A queue fills whenever arrivals outpace the worker](#queues-and-failure)

- [Benchmark throughput and tail latency on the same images](#making-a-concurrency-comparison-useful)

</details>

<a name="type-information-is-a-contract-to-check"></a>

## An iterable may only give you one pass

The file reader looks innocent. It accepts an iterable of paths and returns a result for each. Then someone logs the number of inputs before starting the workers, and the workers have nothing to do.

| Object | Pass 1 | Pass 2 |
| --- | --- | --- |
| List | a, b, c | a, b, c |
| Generator | a, b, c | empty |

An iterable promises that you can ask for an iterator. A generator might only give you one pass. If a function really needs a length and repeated indexing, say so with a Sequence. Use a dataclass for a record with an ID, path and status, and an enum for a finite set of states. Check values arriving from the outside. An annotation cannot open a file to see if it’s valid.

<a name="decorators-and-descriptors"></a>

## Decorator order decides whether the timer sees cache hits

We need a timer, and we’d like the reader to keep its name and return value. Decorating read with timer means Python computes timer(read) when the definition runs. The object returned by timer handles later calls. Run this with a tiny stand-in for the expensive reader.

| Same input twice | Timed calls | Disk reads |
| --- | --- | --- |
| Timer outside | 2 | 1 |
| Cache outside | 1 | 1 |

```python
from functools import lru_cache, wraps
from time import perf_counter

calls = []
def timer(fn):
    @wraps(fn)
    def measured(*args, **kwargs):
        start = perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            calls.append(perf_counter() - start)
    return measured

@lru_cache(maxsize=8)
@timer
def read(key):
    return key.upper()

print(read("a"), read("a"), len(calls))
```

```text
A A 1
```

### Time the call and preserve its name with functools.wraps

Close the example and implement a timing decorator with `functools.wraps`. Decorate a function that takes a keyword argument and another that raises an exception. Make sure the name and return value survive, the original exception reaches the caller and each call records exactly one duration. Now predict how many readings you’ll get for two identical requests if caching runs first.

The result reports one call to the underlying operation even though we asked twice. The cache saw the second request first. Reverse the two wrappers and the timer sees both calls. A stopwatch placed outside a restaurant counts everyone who asks for a table. In the kitchen it counts meals.

For elapsed time, take readings from a monotonic clock around the call. Put the second reading in finally so failures count too. functools.wraps preserves metadata for tools that inspect the callable. Include a file revision in a cache key if its contents can change at a stable path.

A descriptor acts one step earlier, when Python looks up an attribute. It’s how reading a function through an instance supplies the instance as its first argument. A property uses the same mechanism. Think carefully before hiding an expensive file read behind something that looks like a cheap field.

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

[Design patterns playground](../playgrounds/design-patterns.html)

<a name="concurrency-starts-with-the-bottleneck"></a>

## Overlap disk reads with scoring to keep both busy

A reader spends 80 ms waiting and a scorer spends 20 ms computing. While the scorer works, can the disk serve the next file? Draw the two resources on separate lines.

![Every score overlaps the following read until the last file finishes at 260 ms.](assets/worked/python-tools-0.svg)

Every score overlaps the following read until the last file finishes at 260 ms.

One file still takes 100 ms. Three can finish in 260 ms instead of 300 because scoring overlaps the next read. At steady state the slowest resource sets the pace. An 80 ms serial disk cannot sustain more than 12.5 files per second.

Threads can overlap blocking reads. An async loop switches work at points where a task yields. Call a blocking decoder on the loop and every task waits. For Python CPU work under the interpreter lock, processes can use separate cores, with a cost for startup and moving data. A NumPy operation may already be using native threads. Measure that version before multiplying workers.

<a name="start-with-a-case"></a>

## Threads overlap waiting. Processes can split Python computation

Now give each of four files an independent 40 ms wait and a 10 ms turn on one scorer. The serial run takes 200 ms. Launch all reads together and the first result can arrive at 50 ms, the last at 80. That estimate assumes independent reads. Put them on the shared disk from the first picture and the assumption breaks.

Time the first answer and the final one. A progress bar that springs to life immediately can make a slow program surprisingly popular.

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

<a name="queues-and-failure"></a>

## A queue fills whenever arrivals outpace the worker

Ten images arrive every second and the GPU finishes six. A queue with space for 120 fills in thirty seconds. When it fills, do you pause the producer, reject new work or discard an old frame? A live preview and an archive import need different answers.

![Ten arrivals and six completions each second leave 120 jobs waiting after 30 seconds.](assets/atlas/3-4.svg)

Keep a stable job ID across attempts. Acknowledge a RabbitMQ message after the result is durable. Put permanently malformed inputs on a separate failure path. Bound both in-flight work and internal decoder threads. Four processes each running eight threads can be a surprise on a four-core pod.

<a name="making-a-concurrency-comparison-useful"></a>

## Benchmark throughput and tail latency on the same images

Use one manifest for every run. Record startup, images per second, high-percentile latency, peak memory and failed IDs. Sort by ID before comparing outputs because workers can finish out of order. Include one unreadable file. Did the remaining jobs finish?

| Example run | Images / s | p95 wait |
| --- | --- | --- |
| One worker | 20 | 60 ms |
| Batched | 50 | 120 ms |

You can now explain two different speedups. Moving a timer outside the cache changes what you measure. Overlapping reads and scoring changes what the machine actually does.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://docs.python.org/3.11/howto/enum.html](https://docs.python.org/3.11/howto/enum.html)

- [https://docs.python.org/3/library/dataclasses.html](https://docs.python.org/3/library/dataclasses.html)

- [https://docs.python.org/3/library/functools.html#functools.lru_cache](https://docs.python.org/3/library/functools.html#functools.lru_cache)

- [https://docs.python.org/3/library/functools.html#functools.singledispatch](https://docs.python.org/3/library/functools.html#functools.singledispatch)

- [https://docs.python.org/3/library/queue.html](https://docs.python.org/3/library/queue.html)

- [https://docs.python.org/3/library/typing.html](https://docs.python.org/3/library/typing.html)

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
