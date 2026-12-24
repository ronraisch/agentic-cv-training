# 1 · Development

<!-- trainee-navigation -->
[← Previous — Development syllabus](../syllabi/development.md) · [Next → — Linux, Git, containers and Python foundations](development-foundations.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## We both drew a radius of 20. Why is yours twice as wide?

![One program draws a circle 40 pixels across. The other draws a circle 20 pixels across.](assets/openings/development.svg)

<details>
<summary>Check your prediction</summary>

The string “20” came through perfectly. Its meaning didn’t. Change the field name to radius_px, then check the saved image with a test that measures the diameter.

</details>

Draw the circle again on a preview half the size of the source. Now a radius of 20 source pixels really should look like 10. Save it, close the preview and reopen it. Does the circle shrink a second time? Follow that number from the file through Python, an array and a service call. A good test will catch the first place it changes units.

Use the chapters offline. The video links below are optional companions for study. Check the syllabus for your assigned work.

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
| Environment, Linux, Git and containers | [Linux, Git, containers and Python foundations](development-foundations.md) | Use your devbox to explain where code runs, which Python runs it and where files are saved. |
| Python, modularity and data contracts | [Linux, Git, containers and Python foundations](development-foundations.md)<br>[NumPy, Pandas, data contracts and visual exploration](arrays-data.md) | Complete the manual shape-rendering capstone; trace parsing, geometry and rendering. |
| Readable code and verification | [Writing good code](good-code.md) | Explain a function's contract, where a rule belongs, and which test would catch a regression. |
| Advanced Python and concurrency | [Types, decorators, concurrency and interactive experiments](python-tools.md) | Implement a timing decorator with functools.wraps. Test return values, exceptions and cache order. Explain type hints, queues and when concurrency helps. |
| Services, HTTP, SQL and integration | [HTTP, SQL, services and application boundaries](development-interfaces.md) | Add polygons, then build and deploy the first SAM2 service and minimal CI/CD by hand. |
| Agent workflows and evidence | [HTTP, SQL, services and application boundaries](development-interfaces.md) | Practice the selected Matt Pocock skills and check the agent’s claims yourself. |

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

Historical handouts are available locally. Their reading links point to the current chapters. Historical project requirements are not added to the current workload.

- [Advanced Python handout](legacy-python.md)

- [Original 2025 program outline](legacy-outline.md)

- [Original shape-rendering exercise](legacy-shape-rendering.md)

- [Original Boids exercise](legacy-boids.md)

<!-- trainee-navigation -->
[← Previous — Development syllabus](../syllabi/development.md) · [Next → — Linux, Git, containers and Python foundations](development-foundations.md)
<!-- /trainee-navigation -->
