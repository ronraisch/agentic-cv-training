# Linux, Git, containers and Python foundations

<!-- trainee-navigation -->
[← Previous — Development course videos and reading](development.md) · [Next → — NumPy, Pandas, data contracts and visual exploration](arrays-data.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Why does the same program open a file in one terminal and fail in another? You and a teammate run `python /work/renderer/render.py`. Only you get an image. Before changing a single line of the parser, work out which file each process actually tried to read.

<details>
<summary>Jump to a concept</summary>

- [A relative path uses the current working directory](#from-an-experiment-to-a-reproducible-program)

- [Follow the file and the exit status across two terminals](#linux-and-process-boundaries)

- [Git records the staged snapshot. Which version ran?](#git-as-an-experiment-record)

- [Two Python names can change the same list](#python-execution-and-program-design)

- [Packages travel with the environment. Data needs its own path](#environments-docker-and-deployment)

- [Trace the parsed shape to the saved image](#following-the-shape-parser-through-a-real-run)

</details>

<a name="from-an-experiment-to-a-reproducible-program"></a>

## A relative path uses the current working directory

The script calls `open("data/shape.json")`. That string gives the end of an address. The program in execution, called a **process**, supplies the beginning. Assume both terminals see one filesystem and only the editor starts in the project folder.

![The editor resolves the input under /work/renderer. The shell looks under /tmp.](assets/program-paths.svg)

The blue suffix stays fixed. A different starting directory sends the second read to a different file.

Here is a small reproduction you can run in Python. A temporary directory stands in for the machine. Each launch gets its own working directory via `cwd`. The parent process keeps its own directory throughout.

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

## Follow the file and the exit status across two terminals

Ask each terminal for its location with `pwd`. Then compare `python -c "import sys; print(sys.executable)"`. An editor may choose a different interpreter or launch the script inside a container. If the directory strings agree, check that each process can actually see the same data.

A filesystem contains directories and files addressed by absolute or relative paths. Learn to inspect and navigate with `pwd`, `ls`, `cd`, `cat` and a text search tool. Standard input, standard output and standard error are distinct streams. A pipe connects output to the next process's input; redirection writes a stream to a file. Check exit status as well as printed text: a program can print a warning and exit successfully or print nothing and fail. Permissions control reading, writing and execution. Environment variables are inherited by child processes and are strings, so configuration needs parsing and validation.

A process has its own address space; a terminal is just one way to interact with it. A tmux or screen session lets a long-running terminal task survive a disconnected client, but does not make the task restart after a machine failure. Know how to inspect processes, interrupt a job, read logs and distinguish a running process from a completed result. Avoid treating missing output as evidence of success.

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

## Git records the staged snapshot. Which version ran?

You stage a fix with `git add render.py`, then edit the file again to print the resolved path. You run the program and commit the fix. Will your teammate see the extra diagnostic?

| Snapshot | Input handling | Prints path? |
| --- | --- | --- |
| Previous commit | Hard-coded | No |
| Staged for commit | Argument | No |
| Working file you ran | Argument | Yes |

Before committing, `git diff --cached` shows the staged fix. Plain `git diff` shows the extra print. A normal `git commit` uses the middle row, leaving that print local.

A commit records a tree of tracked files plus metadata and parent history. The working tree contains your current files; the staging area selects the next commit. A branch is a movable reference to a commit; HEAD identifies the current checkout. Inspect `git status` and `git diff` before staging, and inspect the staged diff before committing. A local commit is not yet a remote backup. Fetch updates your view of the remote; merging combines histories and may require resolving conflicting edits. Resolve a conflict by understanding the intended behavior on both sides, then rerun the relevant example.

Use small feature branches and reviewable merge requests for exercises. Keep datasets, checkpoints, generated environments and credentials out of source history. Record their locations and checksums separately. To reproduce a result, check out the commit and load the matching configuration and model artifact, rather than assuming the current branch is equivalent.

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

The assignment gives one list a second name. The call to `pop()` removes its last element. Try `preview = points.copy()` instead. That creates a second list holding the same elements. Removing an element is now local to the preview. Mutating a shared mutable element would still affect both lists.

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

Suppose the input now lives under `/work/renderer/data` on the host. The container starts in `/app`. Predict whether moving its working directory alone can reveal a host file. Try the four combinations below. The example assumes the image contains no data and the only possible mount maps the host data folder to `/app/data`.

With the mount present, an absolute argument of `/app/data/shape.json` would also work from `/tmp`. Without it, even the right absolute path fails. Record the code revision, lockfile, input manifest with checksums, launch arguments and mount mapping alongside a result.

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

- [https://www.atlassian.com/git/tutorials/learn-git-with-bitbucket-cloud](https://www.atlassian.com/git/tutorials/learn-git-with-bitbucket-cloud)

- [https://www.katacoda.com/courses/docker](https://www.katacoda.com/courses/docker)

- [https://www.tutorialspoint.com/python/index.htm](https://www.tutorialspoint.com/python/index.htm)

- [https://www.tutorialspoint.com/unix/index.htm](https://www.tutorialspoint.com/unix/index.htm)

</details>

<!-- trainee-navigation -->
[← Previous — Development course videos and reading](development.md) · [Next → — NumPy, Pandas, data contracts and visual exploration](arrays-data.md)
<!-- /trainee-navigation -->
