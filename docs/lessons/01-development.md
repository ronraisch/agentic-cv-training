# Development in a research monorepo

<!-- trainee-navigation -->
[← Previous — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md) · [Next → — Original shape-rendering exercise](../reading/legacy-shape-rendering.md)
<!-- /trainee-navigation -->

## Where did the duplicate appear?

![One shape with ID 42 matches two rows in the tags table. Both rows refer to shape 42.](../reading/assets/openings/lesson-01.svg)

<details>
<summary>Check your prediction</summary>

A join on the shape ID returns two pairs. The renderer can draw the same circle twice even if nobody submitted it twice. Check the row counts at each boundary before adding a deduplication rule.

</details>

[Development syllabus](../syllabi/development.md) · [Workspace setup](../../labs/research/00-installations.md) · [Manual Python](../../labs/research/01-python-manual.md) · [Labeling](../../labs/research/01-polygons.md) · [First SAM2 service](../../labs/research/01b-sam2-service.md)

A teammate opens a saved annotation and sees two copies of one shape. Your job is to find the first place where one became two. Pick a shape ID and follow it from the React and TypeScript interface through the Python API to storage and back.

## Follow the data

Read the function that parses the input. Which module imports it? Does importing that module also start work? If the parser returns an iterator, consuming it in a debug print can leave the next caller with nothing. Open files in a context manager so exceptions still close them. Catch an error where you can explain which record failed.

Use a dataclass to name the fields of a shape and an enum for a fixed set of supported types. Type hints help readers. Validate actual values at the boundary. A timing decorator can measure a call without changing its return value. If the decorator retries three times and the client also makes three attempts, one user action could reach the server nine times.

Inspect the image array’s shape, axis order and dtype. A slice can share storage with the original, so drawing on the crop might change the source. Check broadcasting with a rectangular example. For the accompanying table, count rows per ID before joining. Two rows on each side give four pairings for that ID.

When performance matters, measure file reads, Python loops and vectorized operations separately. Try bounded concurrent reads for waiting and array operations for repeated arithmetic. Check identical outputs against a hand-calculated example.

## Review what actually happened

Ask the product owner what should happen on a duplicate submission. Compare that answer with the current caller and a saved result. An architecture decision record (ADR) explains why somebody made a choice. The running code shows whether it still applies.

Read [AGENTS](../../AGENTS.md) for project constraints. A skill supplies instructions when triggered. MCP connects the agent to tools. Check a trace where the skill should load, another where it should stay inactive and a failure case. Limit the context and check installed APIs. Retrieved text never grants permission to export data.

Read the diff and submit one change with its commit, commands, input ID and observed output. Distinguish what you ran from what you inferred. A passing smoke check leaves the scientific result and deployment to verify. See [Engineering](../reference/ENGINEERING.md) and [Agent work](../reference/AGENT_WORK.md).

## Writing code someone else can read

For optional background, watch Robert “Uncle Bob” Martin's Clean Code videos,
[lesson 1](https://www.youtube.com/watch?v=7EmboKQH8lM) and
[lesson 2](https://www.youtube.com/watch?v=2a_ytyt9sf8). Then try these ideas in your panda renderer.

- **Naming.** A reader seeing `parse_shape` for the first time can guess what it does. Give
  inputs names that say what they mean or which units they use, such as `radius_px`.
- **Magic strings.** A literal like `"circle"` is part of the input format. If several modules
  repeat it, put that rule in the parser so fixing or extending it has one obvious home.
- **Single responsibility and modularity.** Give parsing, geometry and drawing different jobs.
  If the input format changes, you should be able to see where to make the change and test that
  part on its own.
- **Design patterns.** A pattern is a reusable way to organize code for a recurring problem.
  If you keep adding shapes and the selection code gets hard to follow, a lookup from shape names
  to drawing functions can give you one place to extend it. The
  [design patterns playground](../playgrounds/design-patterns.html) has more examples.

Ask someone to skim a function and tell you what it does. If you have to explain three unrelated
jobs before they can follow it, see if you can split it or give it a better name.

<!-- trainee-navigation -->
[← Previous — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md) · [Next → — Original shape-rendering exercise](../reading/legacy-shape-rendering.md)
<!-- /trainee-navigation -->
