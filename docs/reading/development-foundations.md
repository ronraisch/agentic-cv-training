# Linux, Git, containers and Python foundations

<!-- trainee-navigation -->
[← Previous — Development course videos and reading](development.md) · [Next → — NumPy, Pandas, data contracts and visual exploration](arrays-data.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Who moved the shapes?

![Both terminals run the same parser on data/shapes.txt. One starts in /work and sees 37 shapes. The other starts in /work/src and sees none.](assets/openings/development-foundations.svg)

Both terminals run the same commit. Look at the path above each command.

<details>
<summary>Check your prediction</summary>

The launch directory moved. In the second terminal the program looks under /work/src/data. A Git commit can be identical on both machines while each process reads a different file.

</details>

<details>
<summary>Jump to a concept</summary>

- [From an experiment to a reproducible program](#from-an-experiment-to-a-reproducible-program)

- [Linux and process boundaries](#linux-and-process-boundaries)

- [Git as an experiment record](#git-as-an-experiment-record)

- [Python execution and program design](#python-execution-and-program-design)

- [Environments, Docker and deployment](#environments-docker-and-deployment)

- [Following the shape parser through a real run](#following-the-shape-parser-through-a-real-run)

</details>

## From an experiment to a reproducible program

You ran a shape parser in a notebook. A teammate runs it from the terminal and gets zero shapes. Before either of you edits Python, pick one input you can both identify by its contents. Agree on what a successful run would write.

A run has a starting directory, an interpreter and a set of inputs. Print them alongside the output count. A relative path like data/shapes resolves from the process’s working directory, which can differ even when two people open the same file.

Imagine you want to reproduce a count of 37 circles. The commit tells you how the parser worked. The input version tells you which shapes it saw. You still need the invocation, configuration, dependencies and rule for counting malformed rows. Write those alongside the count. You can now explain a disagreement by comparing two records instead of reconstructing yesterday from memory.

## Linux and process boundaries

In the terminal, run pwd and id. The first tells you where you are, the second which user and groups are trying to read the directory. Inside a container, a mount makes a directory from outside visible at a specific path. Check that path from inside the process’s environment.

Run the same file from two directories. From /work, the name data/a.txt resolves to /work/data/a.txt. From /work/src it resolves to /work/src/data/a.txt. Python knows where the script lives, but opening a relative path uses the working directory that the launching process supplied. Print both paths and the interpreter before the first read.

A process has its own address space and inherits an environment and open file descriptors at launch. Standard input, output and error are three such descriptors. Send diagnostic messages to standard error so another process can read clean output. Use the exit status to distinguish success from failure. If a job hangs, find its PID with ps and check whether it is waiting for input before stopping it.

A directory needs search permission for you to traverse it. Check each parent as well as the file. A symbolic link can point beyond a mounted directory, leaving the name visible but its target inaccessible. Repeat the check in the pod that runs the job. Your laptop’s permissions and mounts say little about that process.

In VS Code, a local terminal and a terminal connected to an OpenShift pod may display the same project name. Check the hostname and interpreter from inside the launch configuration. For a SAM2 request, separately record which process opens the image and which loads the model. A path valid on the client may be meaningless to the service.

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

## Git as an experiment record

Git records snapshots. Run git status --short to find untracked inputs and edits, git diff to read unstaged changes and git diff --cached to inspect what the next commit will contain. Two people can share a commit and still run different code.

Think of three copies of one file. HEAD names the committed version, the index holds the version staged for the next commit, and the working tree contains your edits. Stage a change, edit again and compare the two diffs. The second edit will stay behind when you commit.

A branch is a movable name for a commit. Merge combines histories. Rebase replays changes onto another base and gives the replayed commits new identities. Keep a shared history stable. Resolve conflicts by exercising both intended behaviours, since removing conflict markers alone proves very little.

## Python execution and program design

Importing a module executes its top-level statements. Put parsing in a function that accepts text and returns shapes. Put file access in a small entry point guarded by if __name__ == "__main__". Now a test can import the parser without launching a job.

A name in Python refers to an object. Assign a list to a second name and append through it. Both names see the change. Rebinding the second name to a fresh list leaves the first alone. That distinction explains why a function can mutate its caller’s input even if it returns nothing.

A generator suspends execution at yield. A second loop over the same exhausted generator sees no records. Place the consuming loop inside the file’s context manager so the file stays open until iteration finishes. Catch parsing errors where you can add a filename and row number, preserving the underlying exception for debugging.

Organize free functions around operations that need only their arguments. Introduce a class when multiple operations share state whose validity you must protect. Import a module in a fresh interpreter to check that creating those definitions never launches a training job.

[Writing good code](good-code.md)

## Environments, Docker and deployment

An image packages files and software. A container is a running instance with its own view of those files. Pin the Python dependencies as well as the image. Record the actual interpreter with python -c "import sys; print(sys.executable)".

A virtual environment controls Python packages. A native extension can still depend on system libraries and drivers. A container image adds a filesystem and a startup command. At launch the runtime supplies mounts, environment variables and access to devices through the host kernel.

Docker builds layers from instructions and a build context. Copying the dependency lock before frequently edited source lets a later build reuse installation work. Exclude datasets and credentials from the context. Deleting a secret in a later layer can leave its bytes in the earlier layer.

<a name="start-with-a-case"></a>

## When the same code runs in a different environment

Change one thing at a time. If the same bytes parse correctly when passed directly, the parser has already survived the first test. Compare the file discovery rules next, including letter case and extensions.

A mount hides files already present at its destination. Suppose an image contains /app/data/example.txt and the job mounts an empty directory at /app/data. The example disappears for that job even though the image digest matches. Inspect the mount and list its contents in the running environment. An empty directory and a permission error deserve different messages.

![It works on my pod. Why not yours? VS Code: ./data; Container: /app; Missing mount](assets/development-foundations-toy.svg)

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

## Following the shape parser through a real run

Trace one known shape through discovery, parsing and saving. Close the program and reopen the saved result. That last step catches a surprisingly common mistake, inspecting yesterday’s output in a different folder.

Pick a line that specifies a circle. Trace its text into typed fields, find the conversion to image coordinates and predict one pixel inside and one outside. Read those positions from the saved rendering. Now change just the radius. If both outputs remain identical, check whether you opened the new file before debugging the circle equation.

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

**Try it yourself**

Both runs report the same commit. What should you compare before debugging geometry?

<details>
<summary>Check my reasoning</summary>

Print the resolved input paths and compare the bytes each process read. Git can’t tell you which external directory a container mounted.

</details>

<!-- trainee-navigation -->
[← Previous — Development course videos and reading](development.md) · [Next → — NumPy, Pandas, data contracts and visual exploration](arrays-data.md)
<!-- /trainee-navigation -->
