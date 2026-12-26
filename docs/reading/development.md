# 1 · Development

<!-- trainee-navigation -->
[← Previous — Development syllabus](../syllabi/development.md) · [Next → — Linux, Git, containers and Python foundations](development-foundations.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

**Reading is for you; page completion is optional.** If you can explain the concepts and answer the mentor's questions yourself, that is enough. Use these pages and the course videos to deepen understanding during the exercises with your approved agent. [Learning route and manual-work boundaries](chapter-index.md).

<a name="yard-question"></a>

## The truck moved when we sorted a table

![Frame 41 shows a truck and frame 42 an empty road. The model returned 42 first.](assets/yard-development.svg)

The model returns the chance of seeing a truck for each frame. A teammate pastes the scores next to the images in row order. Which frame gets the high score?

<details>
<summary>Check your prediction</summary>

Frame 42 would get 0.96, even though its own result is 0.03. The model got both right. Match on frame ID before blaming the model.

[Try matching predictions by identity](arrays-data.md#pandas-is-an-indexed-data-model)

</details>

<details>
<summary>On this page</summary>

- [Learning route and expected understanding](#learning-route-and-expected-understanding)

- [Practical work](#practical-work)

- [Videos and course selection](#videos-and-course-selection)

- [Mentor conversations](#mentor-conversations)

- [Original learner material](#original-learner-material)

</details>

## Learning route and expected understanding

Recommended first-pass study: 10–14 active hours; viewing/reflection: 3–5 active hours. These are planning ranges, not deadlines or measured full-course runtimes. Skip known explanations; deepen gaps. Record actual time.

| Topic | Local reading | What to understand and apply |
| --- | --- | --- |
| Workspace, Linux and GitLab | [Linux, Git, containers and Python foundations](development-foundations.md) | Configure VS Code and your own pod; explain interpreter, image, process and storage boundaries. |
| Python, modularity and data contracts | [Linux, Git, containers and Python foundations](development-foundations.md)<br>[NumPy, Pandas, data contracts and visual exploration](arrays-data.md) | Complete the manual shape-rendering capstone; trace parsing, geometry and rendering. |
| Readable code and verification | [Writing good code](good-code.md) | Explain a function's contract, where a rule belongs, and which test would catch a regression. |
| Advanced Python and concurrency | [Types, decorators, concurrency and interactive experiments](python-tools.md) | Use type hints and explain decorators, caching, queues and workload-dependent parallelism. |
| HTTP, FastAPI and data storage | [HTTP, SQL, services and application boundaries](development-interfaces.md) | Add polygons, then build and deploy the first SAM2 service and minimal CI/CD by hand. |
| Agent workflows and evidence | [HTTP, SQL, services and application boundaries](development-interfaces.md) | After capstone review, configure OMP/local LLM and selected Matt Pocock skills; verify agent claims. |

### Back at the loading yard

Camera B also has a frame 41. Will joining on frame number alone still work?

<details>
<summary>Check the changed case</summary>

No. Use the recording ID together with the frame number, then check that each pair occurs once on each side. A missing result needs its own status.

</details>

Review the [Linux commands](../../readings/research-shell.html) and [GitLab example](../../readings/research-git.html) when you start working on the devbox. Before the service lab, run the [FastAPI example](../../readings/research-api.html) and read the [database overview](../../readings/research-sql.html). SQL syntax is outside the course.

## Practical work

Follow the [current syllabus assignment sequence](../syllabi/development.md#practical-work).

Read selectively before and during implementation; discuss hypotheses with your agent, verify one counterexample and explain the evidence yourself. The manual Python capstone and first SAM2 service retain their existing manual rules.

## Videos and course selection

Use the original topic videos below, pausing to derive an example or inspect your experiment. Do not replace substantial theory with four short generic media windows. A familiar learner can choose relevant sections; no duplicate viewing is required.

Earlier C++ video references are listed in the [original program outline](legacy-outline.md).

The [clean-code fundamentals](good-code.md#clean-code-fundamentals) include Uncle Bob's two original talks. The same chapter covers the later [interview on coding with agents](good-code.md#software-fundamentals-in-the-age-of-ai).

## Mentor conversations

Session 1: brief foundations check, then manual code review and an unseen input. Session 2: service/data boundaries, state and failure recovery; later agent/skill use after the manual boundary. The mentor may ask theory questions throughout.

The mentor keeps the existing theory questions and probes your reasoning with a new example. Reading-page completion is not assessed. If you can answer and explain the assigned concepts yourself, your learning route is sufficient. Gaps lead to targeted study and another discussion, not an obligation to reread every source.

## Original learner material

Complete historical handouts are preserved locally with their reading links redirected. Historical project requirements are not added to the current workload.

- [Advanced Python handout](legacy-python.md)

- [Original 2025 program outline](legacy-outline.md)

- [Original shape-rendering exercise](legacy-shape-rendering.md)

- [Original Boids exercise](legacy-boids.md)

<!-- trainee-navigation -->
[← Previous — Development syllabus](../syllabi/development.md) · [Next → — Linux, Git, containers and Python foundations](development-foundations.md)
<!-- /trainee-navigation -->
