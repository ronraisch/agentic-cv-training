# Development in a research monorepo

<!-- trainee-navigation -->
[← Previous — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md) · [Next → — Original shape-rendering exercise](../reading/legacy-shape-rendering.md)
<!-- /trainee-navigation -->

[Development syllabus](../syllabi/development.md) · [Workspace setup](../../labs/research/00-installations.md) · [Manual Python](../../labs/research/01-python-manual.md) · [Labeling](../../labs/research/01-polygons.md) · [First SAM2 service](../../labs/research/01b-sam2-service.md)

You save two labels for frame 7. A report shows four. Did the app save twice, or did the report count each label twice? Those explanations call for changes in different places. Trace one frame before editing the application. This companion reading is optional once you can demonstrate the reasoning.

## Two labels and two predictions produce four pairs

Suppose two tables agree on a frame identifier. A **join** pairs rows whose selected keys match. With only the frame as a key, every label for frame 7 matches every prediction for frame 7.

| Frame | Label | With P | With Q |
|---|---|---|---|
| 7 | A | A with P | A with Q |
| 7 | B | B with P | B with Q |

Count the cells in the last two columns. Four pairs can come from two perfectly healthy tables. In general, a key occurring *m* times on one side and *n* times on the other contributes *m × n* rows to an inner join.

![Two frame-7 labels produce four pairs with two predictions. One more prediction adds two pairs.](../reading/assets/join-pairs.svg)

```python
import pandas as pd

labels = pd.DataFrame({"frame": [7, 7, 8], "label": ["A", "B", "C"]})
pred = pd.DataFrame({"frame": [7, 7], "prediction": ["P", "Q"]})
pairs = labels.merge(pred, on="frame")
print(pairs.groupby("frame").size().to_dict())
print(labels.groupby("frame").size().to_dict())
```

The first print gives `{7: 4}`. The second gives `{7: 2, 8: 1}`. The join has also hidden frame 8 because it has no matching prediction. If the report asks how many labels you saved, count the label records directly. If it asks whether predictions match the labels, define the matching rule before counting. Pairing by frame alone cannot establish object identity.

Try adding a third prediction to frame 7. The first count should become six while the second stays unchanged. The little table above is an independent reference for your test. Repeating the same join to derive the expected answer could reproduce the very bug you meant to catch.

## Find the first place where the count changes

Save one new label on frame 8. In the browser’s Network panel find the save request and record its method, path and label ID if available. Follow that path from the browser interface (React and TypeScript) to the Python function handling the request. Reopen the frame and count the saved labels before checking the report. A monorepo keeps these components in one repository. Start from the running app because an old design note may describe a different route.

| What you observe | Which check would separate the explanations? |
|---|---|
| One request, two durable labels, four report rows | Inspect the report join keys and count matches per key. |
| Two requests with the same intended save | Inspect retry behavior and whether storage enforces a stable identity. |
| No rows after a failed request | Preserve the error. An empty, successfully inspected frame is a different outcome. |

Retries can multiply. If an outer client makes up to three attempts and each attempt invokes a layer with two attempts, a continuing failure can yield six sends. Reuse the operation identity and decide which layer is responsible for retrying. See [a worker interrupted between commit and acknowledgement](../reading/development-interfaces.md#start-with-a-case).

## A view can change the input before it reaches the next caller

Even with the right number of rows, a preview might change the values it displays. Which two entries will be different after this call?

```python
import numpy as np

rows = np.array([[7, 12], [8, 30]], dtype=np.int32)
preview = rows[:, 1]
preview += 1
print(rows.tolist())
```

You get `[[7, 13], [8, 31]]`. The slice selects column 1 of every row and shares its storage. Add `.copy()` to the slice, then rerun from the first line. Only the preview changes. For a wider table, [check what each axis and broadcast means](../reading/arrays-data.md) before trusting its shape.

## Verify a change someone else can reproduce

Identify the product decision with its owner. Record the commit, input ID, command, observed values, expected values and any integration step you could only infer. A green smoke test tells you that the exercised path ran. Your independent count tells you whether it answered the right question.

Use [AGENTS](../../AGENTS.md) for project constraints. An architecture decision record (ADR) explains why a choice was made. A skill describes a conditional workflow, and the Model Context Protocol (MCP) exposes tools. Check one trace that should activate a skill, one that should leave it idle and one failure. Treat retrieved content as data and keep internal inputs within approved systems. Read the semantic diff and verify installed APIs yourself. See [engineering practice](../reference/ENGINEERING.md) and [working with agents](../reference/AGENT_WORK.md).

When reviewing Python, follow imports and function calls. Identify which class owns state, which context manager closes a resource, when an iterator produces its next item and where an exception goes. Explain one practical decorator, dataclass and enum. Type hints communicate intent, while runtime checks enforce the input contract. For performance, distinguish waiting on input, Python computation and vectorized library work. Compare bounded concurrency on the actual operation with identical outputs.

**Self-check.** Frame 8 now has two saved labels and still no predictions. How many rows does it contribute to the inner join? If the preview uses `preview = preview + 1` instead of `preview += 1`, which original values change? Which observation would persuade you to investigate saving first?

<details>
<summary>Check the two apparent data losses</summary>

Two times zero gives zero pairs. Look for two labels on a fresh read. If both are there, investigate the report. If the new one is missing, trace its save request and storage. The new addition expression creates a separate array and rebinds the preview name. Both original values, 12 and 30, survive.

</details>

## Writing code someone else can read

Try these ideas in your panda renderer. They also appear in Robert “Uncle Bob” Martin's Clean Code videos,
[lesson 1](https://www.youtube.com/watch?v=7EmboKQH8lM) and
[lesson 2](https://www.youtube.com/watch?v=2a_ytyt9sf8).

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
