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

<details>
<summary>Read the full explanation</summary>

Annotate parameters and returned values to communicate intended objects. A type such as `dict[str, list[float]]` conveys more than `dict`. An annotation does not automatically reject a runtime value; a type checker and explicit boundary validation play different roles. Use an Enum when values represent a closed vocabulary, such as processing states, to prevent silently accepting misspelled strings. A dataclass expresses a record and can generate initialization and comparison methods. A frozen dataclass prevents assignment to fields but does not recursively freeze a list stored in a field.

</details>

## Decorators and descriptors

A decorator replaces a function with another callable. Wrap the reader with a timer and return its original result, even when that result is empty. A descriptor runs on attribute access. It’s how a function on a class becomes a method bound to an instance.

<details>
<summary>Read the full explanation</summary>

### What changes when you wrap a function?

A teammate wants to time an image-loading function without adding a timer to every call site. Start with a function that takes the original loader and returns a new callable. That new callable starts a timer, calls the original loader and returns the image it got back. The caller can still write load_image(path).

The @timer syntax is applied when Python defines the function. It is equivalent to assigning load_image = timer(load_image) just after the definition. Timing still happens later, when someone calls the wrapper. This distinction explains why work placed directly in timer runs once during definition, while work placed in the wrapper runs on each call.

Trace the error path as well. If the loader raises because a file is missing, a timer can record elapsed time in a finally block and let the exception reach the caller. A wrapper that instead returns an empty array has changed the loader's contract. The same call site can now silently pass invalid data to a model.

A decorator takes a function or class and returns its replacement. For a timing decorator, capture the start time, invoke the wrapped function and report elapsed time in a finally block, preserving its result and exception. Use `functools.wraps` so names and documentation remain inspectable. A decorator that consumes an iterator before returning it can change behavior even if its printed output looks useful.

`lru_cache` stores return values for recently used hashable arguments. It suits deterministic computations whose results fit in memory. It can produce stale results when the function reads a changing file or model behind an unchanged path, and cached mutable return values can be modified by callers. Include artifact identity in a cache key when relevant.

A property exposes computed or validated attribute access. A static method is a namespaced function without implicit instance/class input; a class method receives the class and is useful for alternate constructors. Single dispatch chooses an implementation by the first argument's runtime type. Use these for an actual design need, not to make simple code look advanced.

### Separate the operation from the measurement

Suppose two functions perform image decoding and resizing. You want a duration for each call. A decorator can wrap each function with the same timing logic while leaving the decoding and resizing bodies focused on their work. The wrapper still needs to pass through arguments, return the original result and preserve raised exceptions. Otherwise adding a measurement can change the behaviour it is meant to observe.

Now imagine measuring a cached function. Timing outside the cache measures the experience of its caller, including fast hits. Timing only the underlying function measures the work performed on misses. Both measurements can be useful, but they describe different paths. A cache key also has to include information that affects the result. If a function reads a file by name and the file is overwritten, a key based only on that name can return an old result. This is the same interface question as typing, with a different kind of contract.

</details>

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

<details>
<summary>Read the full explanation</summary>

Concurrency means tasks can make progress over overlapping time; parallelism means work executes simultaneously. In a standard GIL-enabled CPython build, multiple threads do not usually accelerate CPU-heavy Python bytecode. They can overlap blocking I/O. Native numerical code may release the GIL and run its own threads, so a Python thread benchmark does not characterize every NumPy workload. Separate processes have independent interpreters and can parallelize Python computation, but require startup, serialization and data-transfer costs.

Compare a loop, map, a process pool and a thread pool on three workloads: squaring many numbers, a substantial numerical approximation, and reading/writing independent temporary files. Map alone is an iteration interface, not a promise of parallel execution. Make the jobs large enough to amortize scheduling costs; very small squares often run faster serially. Warm up where needed, repeat runs, check identical outputs and report workload size and worker count. Do not credit a faster function that did less work.

</details>

<a name="start-with-a-case"></a>

## Choosing workers for the work you actually have

At 100 ms per item a serial worker finishes about ten items per second. Two workers sharing one device that takes 80 ms per read can never sustain more than 12.5 reads per second if the device serializes them.

<details>
<summary>Read the full explanation</summary>

Suppose a batch has four images to fetch and four CPU-heavy Python calculations to perform. Both contain four independent tasks, but they spend their time differently. The downloads wait for I/O; the calculations keep the interpreter busy.

![Four workers. Four times faster? One worker; Four workers; Scheduling overhead](assets/python-tools-toy.svg)

Threads can overlap those waits. In a standard GIL-enabled CPython build, processes are usually the more relevant option for parallel CPU-heavy Python work. They also introduce startup and data-transfer costs, which can outweigh the benefit for small tasks.

A useful comparison therefore measures the same outputs across several task sizes. That distinction also explains why caching, decorators and queues need clear contracts rather than just convenient syntax.

</details>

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

<details>
<summary>Read the full explanation</summary>

A queue separates task production from consumption. Bound its size to prevent an overloaded producer from consuming all memory. A thread queue and an interprocess queue cross different boundaries; the latter generally serializes objects. A thread-safe queue does not make a multi-step sequence of application operations atomic. Define who owns a task, how errors are reported, how workers stop and whether a failed task can be retried safely. Avoid the pattern “queue was empty once, therefore all producers are finished.”

For the later RabbitMQ exercise, a broker acknowledgment says which delivery can be retired. A worker that acknowledges before saving its output can lose work on a crash. Saving before acknowledging can cause redelivery, so make output identity and writes idempotent. Concurrency also changes reproducibility: unordered results should be joined by sample ID rather than positional assumptions.

</details>

## Streamlit and clear experiment controls

Streamlit can rerun the script when a control changes. Keep the selected file and threshold visible. Cache expensive results using every input that changes them, including the model version.

<details>
<summary>Read the full explanation</summary>

An interactive app should expose the workload, input size and worker count, then display outputs and timing together. Streamlit commonly reruns an app script when a widget changes; persistent session state and caching need deliberate choices. Separate the benchmark function from UI code so it can be called from a script and checked independently. Plot timing against workload size and label the axis as latency or total elapsed time. Keep a long computation from silently rerunning on every UI edit. This legacy exercise remains a learning option; it does not replace the current required capstone.

</details>

## Making a concurrency comparison useful

Use the same file list for every worker count. Time the entire run, count successful outputs and compare them by ID. A faster run that silently skipped slow files has answered a different question.

<details>
<summary>Read the full explanation</summary>

A bounded image-processing pipeline makes a useful comparison because its costs can be separated: reading files, transferring data and doing computation. Timing only the worker function misses the cost of feeding it. Comparing several task sizes, with identical checked outputs, shows where concurrency begins to pay for itself.

</details>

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
