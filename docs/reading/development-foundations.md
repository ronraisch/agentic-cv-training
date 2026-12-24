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

- [Relative paths start in the working directory](#from-an-experiment-to-a-reproducible-program)

- [A process inherits its environment and runs with its own permissions](#linux-and-process-boundaries)

- [A Git commit leaves uncommitted edits out of the record](#git-as-an-experiment-record)

- [Logging every item can exhaust a generator](#python-execution-and-program-design)

- [A Python environment isolates packages. A container also carries system libraries](#environments-docker-and-deployment)

- [A mount can hide the files already inside a container](#start-with-a-case)

- [Test the circle at its centre, its rim and just outside](#following-the-shape-parser-through-a-real-run)

</details>

<a name="from-an-experiment-to-a-reproducible-program"></a>

## Relative paths start in the working directory

Your colleague sends a screenshot of an empty canvas. “Same code as yesterday,” she says. You have 37 circles. She has invented minimalism.

Pick one circle before you compare programs. Suppose its record says centre (12, 8), radius 3. You can test at least three claims independently. Did each program open the file? Did each parser produce those three numbers? Did each renderer paint the centre pixel? Start with the cheapest claim.

![The same relative path begins at two different working directories.](assets/worked/development-foundations-0.svg)

The same relative path begins at two different working directories.

The two paths differ before Python has read a single byte. That gives you a better first experiment than stepping through the geometry.

<a name="linux-and-process-boundaries"></a>

## A process inherits its environment and runs with its own permissions

A terminal launches a process. Think of the working directory as the little “you are here” marker on its map. A relative path begins there. An absolute path begins at the root the process can see. Here’s what the same argument means under the two prompts.

| Process | Working directory | Relative path |
| --- | --- | --- |
| shell A | /work | data/shapes.txt |
| shell B | /work/src | data/shapes.txt |

```python
from pathlib import PurePosixPath
for cwd in ["/work", "/work/src"]:
    print(PurePosixPath(cwd) / "data/shapes.txt")
```

```text
/work/data/shapes.txt
/work/src/data/shapes.txt
```

Try printing the working directory, the resolved input path and the interpreter inside the command that fails. A path printed by a notebook kernel tells you about that kernel. The VS Code terminal and the worker in your OpenShift pod might each have their own answer.

If the path exists but opening it fails, run pwd and id there. Check permission to traverse every parent directory and read the file. A symbolic link can lead outside the mounted tree. Check the link’s destination too.

A child normally inherits environment variables and open file descriptors from its parent. That includes standard input, output and error. Keep machine-readable results on standard output and diagnostics on standard error so a caller can pipe the former into another program. Return a failure status for an unreadable file. If the command seems frozen, use ps to identify the process and check whether it’s waiting for input.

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

## A Git commit leaves uncommitted edits out of the record

You both print the same commit ID. Case closed? Try this in a disposable checkout. Edit a line, stage it with git add, then edit the same line again. Ask git diff and git diff --cached what changed. You’ll get two different answers.

| Same commit | Tracked file | Working copy |
| --- | --- | --- |
| Run A | radius = 20 | radius = 20 |
| Run B | radius = 20 | radius = 10 |

The first compares working files with the staging area, also called the index. The second compares that index with HEAD, the current commit. Only the staged version enters the next commit. Use git status --short to find the untracked input that never entered either comparison.

A branch gives a movable name to a commit. Merging joins histories. Rebasing replays changes onto a different base and creates new identities for them. Keep work in small reviewable changes. When resolving a conflict, test both intended behaviours on the same input. An impeccably clean diff can still lose a circle.

<a name="python-execution-and-program-design"></a>

## Logging every item can exhaust a generator

The file exists and both versions parse 37 records. You add a print to inspect them. Suddenly the renderer sees zero. This time you really did change the result.

| One iterator | First pass | Second pass |
| --- | --- | --- |
| Read once | 37 shapes | 0 left |
| Saved list | 37 shapes | 37 shapes |

A generator pauses at yield and resumes when the caller asks for another item. Converting it to a list for a debug print consumes it. For a small file, save that list and pass it on. For a large one, log a sample while iterating. Keep the file open until iteration finishes. A context manager closes it even on an exception.

There’s a second trap. Assigning one list to another name shares its contents. A helper that clears the list changes what every caller sees. Rebinding the helper’s local name to a fresh list affects only that name. Give state a clear owner. A parser can be a function, while a renderer that keeps a canvas between calls may deserve a class.

Importing a module runs its top-level statements. Put file access behind a main entry point. Add the path and record number to parsing errors and preserve the original exception. A test should be able to import your circle parser without starting tomorrow’s batch job.

[Writing good code](good-code.md)

<a name="environments-docker-and-deployment"></a>

## A Python environment isolates packages. A container also carries system libraries

Suppose the parser uses a native image library. A virtual environment can give both of you the same Python package while each installation still loads a different system library. A container image packages more of that filesystem. At launch the host supplies a kernel, device access, configuration and mounts.

| Dependency | Python venv | Container image |
| --- | --- | --- |
| Python package | isolated | can include |
| System library | host copy | can include |

Docker builds from a context, the files you make available to the build. Copy a dependency lock file before frequently edited source so an unchanged installation step can be reused. Leave data and credentials outside the context. Deleting a file in a later layer can leave its bytes in a previous layer.

<a name="start-with-a-case"></a>

## A mount can hide the files already inside a container

Here is a spectacularly effective way to lose an example file. Put it in /app/data in the image, then mount an empty directory at /app/data when the worker starts. The image still contains the file. The worker sees the empty directory instead.

Compare what the running worker actually lists with the expected manifest. If neither machine has the file open, stop there. If the bytes match, move one step further along the trace. A service such as SAM2 may open the image in another process altogether.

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

<a name="following-the-shape-parser-through-a-real-run"></a>

## Test the circle at its centre, its rim and just outside

Go back to the circle. For a filled circle centred at (12, 8) with radius 3, the pixel at (12, 8) should be inside and (16, 8) outside. Read those values after saving and reopening the image. Now change the radius to 5. The second pixel should flip.

![The circle includes the centre and the rim. One extra step to the right is outside.](assets/atlas/0-6.svg)

That tiny intervention checks that the command read your new input and that you found the new output. Save the invocation, input version, commit, environment and observed pixels together. Tomorrow’s most grateful reader might be you.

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
