# Linux, Git, containers and Python foundations

<!-- trainee-navigation -->
[← Previous — Development course videos and reading](development.md) · [Next → — NumPy, Pandas, data contracts and visual exploration](arrays-data.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Why does the same program open a file in one terminal and fail in another? You and a teammate run `python /work/renderer/render.py`. Only you get an image. Before changing a single line of the parser, work out which file each process actually tried to read.

<details>
<summary>Jump to a concept</summary>

- [A relative path uses the current working directory](#from-an-experiment-to-a-reproducible-program)

- [Find your input in the terminal](#linux-and-process-boundaries)

- [Can your teammate run the same version?](#git-as-an-experiment-record)

- [Two Python names can change the same list](#python-execution-and-program-design)

- [Packages travel with the environment. Data needs its own path](#environments-docker-and-deployment)

- [Trace the parsed shape to the saved image](#following-the-shape-parser-through-a-real-run)

</details>

<a name="from-an-experiment-to-a-reproducible-program"></a>

## A relative path uses the current working directory

The script calls `open("data/shape.json")`. That string gives the end of an address. The program in execution, called a **process**, supplies the beginning. Assume both terminals see one filesystem and only the editor starts in the project folder.

![The editor resolves the input under /work/renderer. The shell looks under /tmp.](assets/program-paths.svg)

The blue suffix stays fixed. A different starting directory sends the second read to a different file.

Follow the two launches by hand first. Start in `renderer`, then one level above. In both places ask whether `data/shape.json` exists. Which launch will print `False`?

To try this, save the block as `probe.py` in a scratch folder and run `python probe.py` there. The imports bring in Python’s file and process tools. The indented lines under `with` run before the temporary folder is cleaned up. On a `Path`, the slash joins names. The loop starts the same Python interpreter twice, passing it a short program with `-c` and a starting directory with `cwd`.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys

with TemporaryDirectory() as folder:
    root = Path(folder)
    project = root / "renderer"
    (project / "data").mkdir(parents=True)
    (project / "data/shape.json").write_text("[]")
    probe = "from pathlib import Path; print(Path('data/shape.json').is_file())"
    for cwd in (project, root):
        run([sys.executable, "-c", probe], cwd=cwd, check=True)
```

```text
True
False
```

Both calls exited successfully. The second process answered “does this file exist?” with False. If it had tried to open that missing file instead, an uncaught `FileNotFoundError` would have produced a failing exit status. The `check=True` option would then raise in the parent too.

<a name="linux-and-process-boundaries"></a>

## Find your input in the terminal

Use `ls` to see the folders available here. If you see `renderer`, use `cd renderer` and then `ls data`. Is `shape.json` in that folder? An editor can launch Python in a different folder from your terminal. The program uses the folder where it starts.

The [Linux guide for experiments](../../readings/research-shell.html) shows how to find files, keep a copy of a run and check GPU activity.

### Make the error show the resolved filename

Take the input path as an explicit argument. Report `Path(argument).resolve()` when a read fails. A path supplied by a caller normally follows its working directory. For a resource shipped beside the script, building a path from `Path(__file__).parent` expresses a different intention.

### Self-check

A script opens data/input.json. You launch it from /tmp without changing directories. Where does Python look first?

- A. Beside the script automatically

- B. In the Git root automatically

- C. /tmp/data/input.json

- D. Beside the Python executable

<details>
<summary>Show answer and explanation</summary>

**C. /tmp/data/input.json**

A relative path resolves against the process working directory. The script's location matters only if the program explicitly builds a path from it.

</details>

<a name="git-as-an-experiment-record"></a>

## Can your teammate run the same version?

You fixed the renderer on a branch and committed the change on your devbox. Your mentor opens the project in GitLab and can’t see it. What’s missing?

<details>
<summary>Trace the change to your mentor</summary>

Push the branch to GitLab. Open a merge request against the agreed target branch and share the example that shows what changed. Your mentor can check out your branch to test your fix before it is merged.

</details>

To reproduce a result, share the commit ID, configuration and approved locations of the inputs and checkpoint. Keep private data, weights and credentials out of the repository. Try the [GitLab threshold experiment](../../readings/research-git.html) to see who gets the change at each step.

<a name="python-execution-and-program-design"></a>

## Two Python names can change the same list

The parser now succeeds, yet the second render has fewer points. Can you spot which line changes the original?

```python
points = [(1, 2), (5, 4)]
preview = points
preview.pop()
print(points, preview is points)
```

```text
[(1, 2)] True
```

The assignment gives one list a second name. The call to `pop()` removes its last element. Try `preview = points.copy()` instead. That creates a second list holding the same elements. Removing an element is now local to the preview. What if a point itself can change? Replace the tuples with lists and predict the printout.

```python
points = [[1, 2], [5, 4]]
preview = points.copy()
preview[0][0] = 9
print(points[0], preview is points, preview[0] is points[0])
```

<details>
<summary>Which object changed?</summary>

`[9, 2] False True`. The first zero picks the first point. The second picks its x coordinate. Both outer lists still hold that same inner list. Copy each point too if the preview will edit its coordinates.

</details>

Read `is` as “is this the very same object?” and `==` as “do these lists have equal values?”

Python executes code through an interpreter and normally compiles source to bytecode internally. Dynamic typing means names refer to objects whose types are known at runtime. Assignment binds a name; it does not copy an object. If two variables refer to one list, mutation through either is visible through both. Prefer explicit inputs and return values to hidden mutable global state. Functions isolate behavior; modules organize related behavior; classes combine state with operations when an object's lifecycle matters.

Use exceptions for failed operations with useful context. A broad exception handler that returns an empty list can turn a failed image read into an apparently valid negative prediction. Validate file formats, coordinate systems and required fields at the boundary. Context managers close files even on exceptions. Iterators and generators support streaming, avoiding a full in-memory list when handling large data. Write docstrings for assumptions that types cannot express, such as units, array layout or whether a box endpoint is inclusive.

Work through examples of naming inputs, documenting coordinate conventions and testing the exact threshold of a rule. [Writing good code](good-code.md)

<a name="environments-docker-and-deployment"></a>

## Packages travel with the environment. Data needs its own path

A virtual environment isolates Python packages. Pip installs packages; uv manages environments and resolved dependencies. Conda is another environment/package system that appeared in the legacy material; this project's supported route is uv. Select the actual pod interpreter in VS Code and inspect where imports come from. A lockfile makes dependency selection repeatable; it does not include datasets or pretrained weights.

A Docker image is a layered filesystem and execution specification. A container is an instance with its own running processes and writable layer. Mount persistent data explicitly: deleting a container can remove unmounted results.

Build context determines what a Dockerfile can copy. A published port and a process listening on the expected interface are both needed for access. Compose describes connected services for local work; an OpenShift Deployment manages replicas, a Service provides an internal address and a Route exposes the chosen service. Check readiness, requests, logs and a real response instead of equating an accepted manifest with a working deployment.

<a name="start-with-a-case"></a>

## When the same code runs in a different environment

Suppose the input now lives under `/work/renderer/data` on the host. The container starts in `/app`. Predict whether moving its working directory alone can reveal a host file. Keep the relative path `data/shape.json`. Try starting in `/app` and `/tmp`, each with and without the data mounted. A mount makes an outside folder visible at a chosen path inside the container. The example assumes the image contains no data and the only possible mount maps the host data folder to `/app/data`.

Only the mounted run from `/app` finds the relative path. With the mount present, an absolute argument of `/app/data/shape.json` would also work from `/tmp`. Without it, even the right absolute path fails. Record the code revision, lockfile, input manifest with checksums, launch arguments and mount mapping alongside a result.

### Self-check

Your container starts, but a model file exists only on the host and was neither copied nor mounted. Which change makes it available at runtime?

- A. Switch Git branches

- B. Restart the same container without a mount

- C. Change the host's current directory

- D. Mount the model at the path the process reads

<details>
<summary>Show answer and explanation</summary>

**D. Mount the model at the path the process reads**

The process reads its own filesystem view. An explicit mount makes the host file available at a known container path.

</details>

<a name="following-the-shape-parser-through-a-real-run"></a>

## Trace the parsed shape to the saved image

In the shape-rendering capstone, take a valid input and predict which pixel will change. Log the resolved source path, inspect the parsed geometry, save the image and reopen it with a separate reader. A successful process exit still leaves the pixel prediction to check. Running a new valid input and a malformed input reveals whether those responsibilities are actually separated. The later SAM2 service adds a container and network boundary around similar application logic. The assignments retain their manual-work requirements; understanding the path is the common thread.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://python-3-patterns-idioms-test.readthedocs.io/en/latest/Factory.html](http://python-3-patterns-idioms-test.readthedocs.io/en/latest/Factory.html)

- [https://docs.python-guide.org/writing/style/](https://docs.python-guide.org/writing/style/)

- [https://docs.python.org/3/library/xml.etree.elementtree.html](https://docs.python.org/3/library/xml.etree.elementtree.html)

- [https://docs.python.org/3/tutorial/](https://docs.python.org/3/tutorial/)

- [https://www.katacoda.com/courses/docker](https://www.katacoda.com/courses/docker)

- [https://www.tutorialspoint.com/python/index.htm](https://www.tutorialspoint.com/python/index.htm)

</details>

<!-- trainee-navigation -->
[← Previous — Development course videos and reading](development.md) · [Next → — NumPy, Pandas, data contracts and visual exploration](arrays-data.md)
<!-- /trainee-navigation -->
