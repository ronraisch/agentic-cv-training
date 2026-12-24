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

Put a breakpoint on the drawing call. Shape 42 arrives once in the React and TypeScript client, once at the Python API and twice at the canvas. Have we just found two copies in storage?

<a name="follow-the-data"></a>

## A join can turn one shape into two drawing calls

Try the smallest possible join. Before running it, add a second 42 to the list of shapes. How many drawing calls will that produce?

```python
shapes = [42]
tags = [(42, "round"), (42, "blue")]
pairs = [(s, t) for s in shapes for key, t in tags if s == key]
print(pairs)
```

With one shape you get two pairs. With two you get four. Both tags are real. Dropping one row would throw away evidence. If the canvas needs one item per shape, collect its tags before drawing. Ask what should happen when a client really does submit twice. A timeout can hide a successful save. Three attempts in a wrapper times three attempts in a client can reach nine calls.

Follow the same ID through the parser. Import the module. Did it start processing files? Put file access inside a context manager and report the failing record where you still know its name. If the parser yields records, a debugging loop can consume the iterator. Log each record as it passes or materialize a tiny fixture once.

Use a dataclass to give the fields names and an enum for supported shape types. A type hint tells a reader that a radius is numeric. Try sending −3 to learn whether anyone checks it. Choose a rectangular test image too. Width and height can swap places undetected on a square.

![One pixel on the larger preview maps to a smaller pair of coordinates on the source.](../reading/assets/worked/development-interfaces-0.svg)

Check dtype, channel order and broadcasting before drawing. If changing the crop also changes the parent, check whether the slice shares its buffer. Compare the result with a few hand-computed pixels. Only then time file reads, loops and vectorized operations separately. A timing decorator should pass the result through unchanged. Bounded parallel reads may help with waiting. They won’t fix the join.

<a name="review-what-actually-happened"></a>

## Compare the duplicate policy with the observed output

Write the product owner’s duplicate policy next to the result you observed. Find the architecture decision record (ADR) that explains the choice and follow the live caller to check whether the choice survived.

Read [AGENTS](../../AGENTS.md) before asking an agent for a fix. A skill supplies instructions when triggered. MCP gives access to tools. Compare a trace that should trigger the skill with one that shouldn’t, then force a tool failure. Check the installed API and share only the context needed. Retrieved text cannot authorize a data export.

Review the diff. Attach the commit, commands, fixture ID and observed count. A passing smoke test on 42 says exactly that. Keep scientific and deployment claims separate. See [Engineering](../reference/ENGINEERING.md) and [Agent work](../reference/AGENT_WORK.md).

<a name="writing-code-someone-else-can-read"></a>

## Keep input spelling in the parser and geometry in the renderer

The panda renderer gains a new input format tomorrow. Where would you change it? Let `parse_shape` own the spelling of `"circle"`, let geometry work with `radius_px`, and let the drawing function handle pixels. A repeated string with an unexplained meaning is a magic string. Giving it one home makes changes easier to review.

When each new shape adds another branch in several places, try one lookup from shape names to drawing functions. That’s a design pattern, a reusable way to organize a recurring decision. Compare it with the [design patterns playground](../playgrounds/design-patterns.html). Ask a teammate where they’d add a triangle. Their first guess is an excellent test of your names.

Optional further viewing includes Robert Martin’s Clean Code [lesson 1](https://www.youtube.com/watch?v=7EmboKQH8lM) and [lesson 2](https://www.youtube.com/watch?v=2a_ytyt9sf8).

<!-- trainee-navigation -->
[← Previous — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md) · [Next → — Original shape-rendering exercise](../reading/legacy-shape-rendering.md)
<!-- /trainee-navigation -->
