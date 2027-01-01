# 1 · Development

<!-- trainee-navigation -->
[← Previous — Stage 0 · Set up your workspace](../../labs/research/00-installations.md) · [Next → — Development course videos and reading](../reading/development.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md) · [Study plan and self-checks](../reading/chapter-index.md#stage-development) · [Open the offline syllabus](../reading/chapter-index.html#stage-development)

Start by writing Python a teammate can read and change. Then use the same ideas to add a new
way to mark objects in pictures and build a small service the app can call for help. You'll also
practice asking the coding assistant for help and checking its work.

## Topics and local reading

Use the [study plan](../reading/chapter-index.md#stage-development) to choose between reading and watching, see which materials go together and check your understanding. Use the other references below for extra practice.

Start with the [illustrated readings for this stage](../../readings/README.md#development).

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Workspace, Linux and GitLab | [Linux commands](../../readings/research-shell.html) · [Visual Git sandbox](../../readings/visual-git.html) · [GitLab example](../../readings/research-git.html) · [Linux, Git, containers and Python foundations](../reading/development-foundations.md) | Find a run, copy its output, check the GPU and share a change for review. |
| Python, modularity and data contracts | [Python packaging](../../readings/packaging-path.html) · [Linux, Git, containers and Python foundations](../reading/development-foundations.md); [NumPy, Pandas, data contracts and visual exploration](../reading/arrays-data.md) | Complete the manual shape-rendering capstone; trace parsing, geometry and rendering. |
| Readable code and verification | [Writing good code](../reading/good-code.md) | Explain a function's contract, where a rule belongs, and which test would catch a regression. |
| Advanced Python and concurrency | [Types, decorators, concurrency and interactive experiments](../reading/python-tools.md) · [Two requests with asyncio](../reading/python-tools.md#two-requests) | Use type hints and explain decorators, caching, queues and workload-dependent parallelism. |
| HTTP and FastAPI | [FastAPI endpoints and startup](../../readings/fastapi-ml.html) · [Offline Python requests exercise](../../readings/research-api.html#requests) · [GitLab CI/CD for FastAPI](../../readings/ci-deployment.md) · [HTTP, services and application boundaries](../reading/development-interfaces.md) | Trace a request and explain where the result lives. Add polygons, then build and deploy the first SAM2 service and minimal CI/CD by hand. |
| Agent workflows and evidence | [HTTP, services and application boundaries](../reading/development-interfaces.md) | Practice the selected Matt Pocock skills and check the agent’s claims yourself. |

## Practical work

Once you've finished [Stage 0 workspace setup](../../labs/research/00-installations.md), start the Development work.

1. [Prepare Python, the debugger and the local model connection](../setup/GETTING_STARTED_INTERNAL.md#stage-1-prepare-for-development).
2. [Draw pandas with Python](../../labs/research/01-python-manual.md) and review your code with your mentor.
3. After the manual review, [practice the Matt Pocock skills](../reference/SKILLS_STAGE1.md).
4. Check the [image axes](../../readings/image-basics.html) first. In an image 3 rows high and 7 columns wide, point to pixel (x = 5, y = 1). Look up row 1, column 5 in the array. Now [add polygons and oriented boxes](../../labs/research/01-polygons.md). Save one edit and reopen it in the tool that uses the labels. Does the corner land on the same pixel?
5. [Build and deploy the first SAM2 service by hand](../../labs/research/01b-sam2-service.md).

Companion lesson: [Development in a research monorepo](../lessons/01-development.md). After SAM2, start [classical CV](cv.md).

## Viewing and study

Recommended first-pass study: 10–14 h; viewing/reflection: 3–5 h. These ranges are estimates, not hard caps or measured course runtimes. Record actual effort and deepen unfamiliar subjects.
See [course videos](../reading/development.md#videos-and-course-selection).

## Mentor conversations

Session 1: brief foundations check, then manual code review and an unseen input. Session 2: service/data boundaries, state and failure recovery; later agent/skill use after the manual boundary. The mentor may ask theory questions throughout.

Show how an issue becomes a reviewed change in GitLab. Explain which version a teammate can run after a commit, a push and a merge. For Linux, focus on managing experiment files and watching GPU use.

<!-- trainee-navigation -->
[← Previous — Stage 0 · Set up your workspace](../../labs/research/00-installations.md) · [Next → — Development course videos and reading](../reading/development.md)
<!-- /trainee-navigation -->
