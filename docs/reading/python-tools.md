# Types, decorators, concurrency and interactive experiments

<!-- trainee-navigation -->
[← Previous — Writing good code](good-code.md) · [Next → — HTTP, SQL, services and application boundaries](development-interfaces.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

You ask for three images. The log contains only two timings. Did the third request fail? It might have succeeded immediately. One misplaced line can change whether a timer measures every request or only the work a cache had to do.

<details>
<summary>Jump to a concept</summary>

- [Type hints describe a loader. Check the bytes at runtime](#type-information-is-a-contract-to-check)

- [A decorator replaces a function when Python defines it](#decorators-and-descriptors)

- [Waiting for a file can overlap with another read](#concurrency-starts-with-the-bottleneck)

- [A full queue slows the producer. A failed task needs a result](#queues-and-failure)

- [Compare end-to-end time on identical outputs](#making-a-concurrency-comparison-useful)

</details>

<a name="type-information-is-a-contract-to-check"></a>

## Type hints describe a loader. Check the bytes at runtime

Suppose `load_count(path: str) -> int` reads the number of vehicles recorded for a frame. The arrow describes what a successful call returns. A missing file should still raise an exception, and the string `"three"` inside a file still needs to be rejected by a parser expecting digits.

Annotate parameters and returned values to communicate intended objects. A type such as `dict[str, list[float]]` conveys more than `dict`. An annotation does not automatically reject a runtime value; a type checker and explicit boundary validation play different roles. Use an Enum when values represent a closed vocabulary, such as processing states, to prevent silently accepting misspelled strings. A dataclass expresses a record and can generate initialization and comparison methods. A frozen dataclass prevents assignment to fields but does not recursively freeze a list stored in a field.

<a name="decorators-and-descriptors"></a>

## A decorator replaces a function when Python defines it

### What changes when you wrap a function?

A teammate wants to time an image-loading function without adding a timer to every call site. Start with a function that takes the original loader and returns a new callable. That new callable starts a timer, calls the original loader and returns the image it got back. The caller can still write load_image(path).

The `@timer` syntax is applied when Python defines the function. It is equivalent to assigning load_image = timer(load_image) just after the definition. Timing still happens later, when someone calls the wrapper. This distinction explains why work placed directly in timer runs once during definition, while work placed in the wrapper runs on each call.

Trace the error path as well. If the loader raises because a file is missing, a timer can record elapsed time in a finally block and let the exception reach the caller. A wrapper that instead returns an empty array has changed the loader's contract. The same call site can now silently pass invalid data to a model.

### Record the duration even when the wrapped call raises

Run this example in one Python session. The list holds one record per completed attempt. We print the names because the durations depend on your machine.

```python
from functools import wraps
from time import perf_counter

events = []

def timer(fn):
    @wraps(fn)
    def measured(*args, **kwargs):
        start = perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            events.append((fn.__name__, perf_counter() - start))
    return measured

@timer
def parse_count(text: str) -> int:
    return int(text)

assert not events
assert parse_count(text="3") == 3
try:
    parse_count("three")
except ValueError:
    print("rejected")
print([name for name, seconds in events])
```

```text
rejected
['parse_count', 'parse_count']
```

The outer function returns `measured` itself. Adding parentheses there would invoke it immediately. The returned function remembers `fn`, even after `timer` finishes. This remembered binding is a **closure**. The stars collect positional and named arguments and unpack them again at the call.

On success, Python holds the return value while it executes `finally`. On failure it holds the exception instead. Either way, the timing is appended. A return inside `finally` could suppress the exception. The `wraps` decorator from `functools` copies metadata such as the original function’s name and docstring. It also exposes the original as `__wrapped__`.

### A saved answer is useful only while the key still identifies the input

`lru_cache` stores return values for recently used hashable arguments. It suits deterministic computations whose results fit in memory. It can produce stale results when the function reads a changing file or model behind an unchanged path, and cached mutable return values can be modified by callers. Include artifact identity in a cache key when relevant.

How does an object turn a plain attribute read into a calculation? A descriptor is an object on a class that can intercept attribute access, for example by implementing `__get__`. A property uses this mechanism. Reading `frame.area` can call a getter that multiplies the current width and height. Recomputing avoids keeping an old area after a resize. A static method is a namespaced function without implicit instance/class input; a class method receives the class and is useful for alternate constructors. Single dispatch chooses an implementation by the first argument's runtime type. Use these for an actual design need, not to make simple code look advanced.

### Move the timer inside the cache and the hits disappear

Take three requests for the same two immutable inputs, A, B, A. A cache stores earlier answers. A **miss** computes an answer and a **hit** retrieves one. Assume both entries fit.

![Timer outside sees miss, miss, hit. Timer inside sees only two misses.](assets/program-cache.svg)

The third A returns the stored answer. A timer behind the cache never runs for this call.

Use the timer from above. The inner parentheses apply first. Each version starts with its own empty cache. The calculation stands in for a deterministic image operation.

```python
from functools import lru_cache

def pixels(side):
    return side * side

outside = timer(lru_cache(maxsize=2)(pixels))
inside = lru_cache(maxsize=2)(timer(pixels))
for fn in (outside, inside):
    events.clear()
    print([fn(n) for n in (3, 4, 3)], len(events))
```

```text
[9, 16, 9] 3
[9, 16, 9] 2
```

Reducing the capacity to one evicts A when B arrives. Now every request requires work. If A denotes a filename whose bytes can change, a hit could also give you an old answer. Include an input version or invalidate the entry when replacing a file.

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

<a name="concurrency-starts-with-the-bottleneck"></a>

## Waiting for a file can overlap with another read

Four independent reads each spend 20 ms waiting, followed by 2 ms of Python work. Sequentially this costs 4 × 22 = 88 ms. If the waits start together and finish at 20 ms, and a single interpreter then processes all four results in sequence, the last finishes at 28 ms. This is an idealized schedule. Real storage can serialize reads, and starting workers takes time.

| Read | Waiting | Python work |
| --- | --- | --- |
| 1 | 0–20 ms | 20–22 ms |
| 2 | 0–20 ms | 22–24 ms |
| 3 | 0–20 ms | 24–26 ms |
| 4 | 0–20 ms | 26–28 ms |

The global interpreter lock (GIL) limits simultaneous execution of Python bytecode in a conventional CPython interpreter. A blocking read can release that lock while the thread waits.

Concurrency means tasks can make progress over overlapping time; parallelism means work executes simultaneously. In a standard GIL-enabled CPython build, multiple threads do not usually accelerate CPU-heavy Python bytecode. They can overlap blocking I/O. Native numerical code may release the GIL and run its own threads, so a Python thread benchmark does not characterize every NumPy workload. Separate processes have independent interpreters and can parallelize Python computation, but require startup, serialization and data-transfer costs.

Compare a loop, map, a process pool and a thread pool on three workloads: squaring many numbers, a substantial numerical approximation, and reading/writing independent temporary files. Map alone is an iteration interface, not a promise of parallel execution. Make the jobs large enough to amortize scheduling costs; very small squares often run faster serially. Warm up where needed, repeat runs, check identical outputs and report workload size and worker count. Do not credit a faster function that did less work.

<a name="start-with-a-case"></a>

## Choosing workers for the work you actually have

Suppose a batch has four images to fetch and four CPU-heavy Python calculations to perform. Both contain four independent tasks, but they spend their time differently. The downloads wait for I/O; the calculations keep the interpreter busy.

Threads can overlap those waits. In a standard GIL-enabled CPython build, processes are usually the more relevant option for parallel CPU-heavy Python work. They also introduce startup and data-transfer costs, which can outweigh the benefit for small tasks.

A useful comparison therefore measures the same outputs across several task sizes. That distinction also explains why caching, decorators and queues need clear contracts rather than just convenient syntax.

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

## A full queue slows the producer. A failed task needs a result

A queue separates task production from consumption. Bound its size to prevent an overloaded producer from consuming all memory. A thread queue and an interprocess queue cross different boundaries; the latter generally serializes objects. A thread-safe queue does not make a multi-step sequence of application operations atomic. Define who owns a task, how errors are reported, how workers stop and whether a failed task can be retried safely. Avoid the pattern “queue was empty once, therefore all producers are finished.”

For the later RabbitMQ exercise, a broker acknowledgment says which delivery can be retired. A worker that acknowledges before saving its output can lose work on a crash. Saving before acknowledging can cause redelivery, so make output identity and writes idempotent. Concurrency also changes reproducibility: unordered results should be joined by sample ID rather than positional assumptions.

<a name="making-a-concurrency-comparison-useful"></a>

## Compare end-to-end time on identical outputs

A bounded image-processing pipeline makes a useful comparison because its costs can be separated: reading files, transferring data and doing computation. Timing only the worker function misses the cost of feeding it. Comparing several task sizes, with identical checked outputs, shows where concurrency begins to pay for itself.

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

<!-- trainee-navigation -->
[← Previous — Writing good code](good-code.md) · [Next → — HTTP, SQL, services and application boundaries](development-interfaces.md)
<!-- /trainee-navigation -->
