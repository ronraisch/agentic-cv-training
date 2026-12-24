# Writing good code

<!-- trainee-navigation -->
[← Previous — NumPy, Pandas, data contracts and visual exploration](arrays-data.md) · [Next → — Types, decorators, concurrency and interactive experiments](python-tools.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Would you tell the driver the road is clear?

![One image shows an empty road. A second camera has lost signal. Both return an empty list.](assets/openings/good-code.svg)

A driving assistant gets the same response from both cameras. What can it safely infer?

<details>
<summary>Check your prediction</summary>

Only the first camera supplied evidence. An empty list can be a successful result. If a lost signal produces exactly the same value, the caller has no way to tell which road it is looking at.

</details>

<details>
<summary>Jump to a concept</summary>

- [Clean-code fundamentals and the original talks](#clean-code-fundamentals)

- [Make the contract visible](#make-the-contract-visible)

- [Hide complexity behind a small interface](#hide-complexity-behind-a-small-interface)

- [Test the behavior that could break](#test-the-behavior-that-could-break)

- [Software fundamentals in the age of AI](#software-fundamentals-in-the-age-of-ai)

</details>

<a name="clean-code-fundamentals"></a>

## An empty road and a failed camera need different return values

Your road monitor has one very short function. It returns a list of vehicles. The interface seems perfect until a camera dies and the road miraculously clears. To repair it, work backward from the two people using the result. An operator wants to know whether to send a warning. An exporter wants to know which images were actually inspected.

### A call site should reveal what happens on failure

A caller can do something sensible with detect(image) if success always means the image was processed. An empty collection is then a real observation. A timeout needs its own path. Name the failing image and operation in the error so the caller can decide whether a retry makes sense.

What else happens when detect runs? If it also paints on the caller’s image, the next attempt sees the previous boxes. An in-place drawing function can be useful. Give it a name that advertises the change and keep inference independent.

### Keep the threshold in one place so callers agree

An operator asks for a preview of weak detections. Someone lowers its minimum score to 0.3. A car at 0.4 appears on screen and vanishes from the exported file. Before you change the exporter, ask whether the preview promised to show the exported set.

![The same detection clears the preview cutoff and falls short of the export cutoff.](assets/worked/good-code-0.svg)

The same detection clears the preview cutoff and falls short of the export cutoff.

If the answer is yes, share one rule and give both callers the same setting. If the preview is deliberately exploratory, let the two settings differ and show them to the user. Two copies of 0.5 can represent either one policy or two coincidences.

```python
# preview.py
def preview_accepts(score):
    return score >= 0.5

# export.py
def export_accepts(score):
    return score >= 0.5
```

Here is the shared-policy version. Changing a threshold becomes a decision you can pass into a test.

```python
def accepts_detection(score: float, minimum_score: float) -> bool:
    return score >= minimum_score

# The application loads this once and supplies it to both consumers.
minimum_score = 0.3
assert accepts_detection(0.4, minimum_score)
```

### An enum names the allowed choices

A string such as completed is a promise between the service and the interface. Parse it once. If a newer worker sends an unfamiliar state, make that uncertainty visible instead of treating it as success.

```python
from enum import StrEnum

class JobStatus(StrEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"

stored_status = "completed"
status = JobStatus(stored_status)
assert status == JobStatus.COMPLETED
```

### Pin down the boundary cases before refactoring

Record the accepted IDs for one batch. Extract the decision, move one caller, compare the IDs, then move the other. Give a module responsibility for the rules that change together. The table shows where to look when a request changes. A useful comment explains why equality belongs on one side of the cutoff. The comparison itself is already written in Python.

| Boundary | Responsibility | How a caller uses it |
| --- | --- | --- |
| HTTP or command-line adapter | Read arguments and translate errors into the interface's response format. | Pass an image and explicit options to the application operation. |
| Application operation | Coordinate inference, selection and saving for one requested job. | Return a result with its saved identity and outcome. |
| Inference component | Own the model lifecycle and produce detections with a documented coordinate convention. | Receive image data and return detection records. |
| Selection policy | Decide which detections qualify under the supplied rule. | Use the same policy for consumers that promise the same selection. |
| Repository or storage adapter | Save and reload records according to the persistence contract. | Return durable IDs or report a storage failure. |

- Which name currently requires someone to inspect its implementation to understand its meaning?

- If the input file format changes, which functions should change, and what currently couples them to drawing?

- Does any calculation mutate an input or perform file access that its caller might overlook?

- Where do two consumers implement the same rule, and which check would expose disagreement?

- What valid boundary case and failure case would you run after the next refactoring?

[First original talk](https://youtu.be/7EmboKQH8lM) · [Second original talk](https://youtu.be/2a_ytyt9sf8) · [Local data and artifact contracts](../DATA_FORMATS.md)

<a name="make-the-contract-visible"></a>

## A box contract needs units, coordinate order and endpoint rules

Try reviewing the next function without its caller. What are the four numbers? Are they corners or a position and a size? Do they count pixels or metres?

![Columns 2 through 4 and rows 1 through 2 give an area of six. The upper bounds 5 and 3 are excluded.](assets/atlas/2-1.svg)

```python
def area(b):
    return (b[2] - b[0]) * (b[3] - b[1])
```

A box (10, 20, 13, 22) spans columns 10, 11, 12 and rows 20, 21 when its upper bounds are excluded. That’s six pixels. Include both endpoints and you get twelve. No amount of unit testing can settle which convention the product needs. State it at the boundary.

```python
def box_area_px2(box: tuple[int, int, int, int]) -> int:
    """Return square pixels for a validated (x_min, y_min, x_max, y_max) box.

    The upper bounds are exclusive.
    """
    x_min, y_min, x_max, y_max = box
    width_px = x_max - x_min
    height_px = y_max - y_min
    return width_px * height_px
```

Give reversed coordinates, zero width and an out-of-image box separate examples. An area function can reject reversal while a cropper owns clipping. That separation lets the two rules evolve independently.

<a name="hide-complexity-behind-a-small-interface"></a>

## Convert inclusive boxes once, at the file boundary

An old file names the last included pixel. Your cropper expects the first excluded pixel. Where should that extra one go?

| Same three pixels | Start | Stop |
| --- | --- | --- |
| Inclusive | 2 | 4 |
| Python slice | 2 | 5 |

Translate once as you read the file. A one-pixel annotation is a particularly good test because identical endpoints must become a width and height of one. Apply the conversion twice and you have manufactured three extra pixels.

```python
def inclusive_box_to_exclusive(
    box: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    """Convert inclusive pixel indices in (x_min, y_min, x_max, y_max) order."""
    x_min, y_min, x_max, y_max = box
    if x_max < x_min or y_max < y_min:
        raise ValueError(f"Box bounds are reversed for {box}")
    return x_min, y_min, x_max + 1, y_max + 1
```

This is what a deep module buys you. A small interface hides the rules for one file format from many callers. An XML reader and an API can both hand the renderer the same validated shape. Neither file syntax nor HTTP belongs in the circle equation.

| Inclusive input | Expected result | What the case checks |
| --- | --- | --- |
| `(10, 20, 12, 21)` | `(10, 20, 13, 22)`, area 6 | The conversion advances both upper bounds. The resulting crop spans 2 rows and 3 columns. |
| `(10, 20, 10, 20)` | `(10, 20, 11, 21)`, area 1 | Equal inclusive endpoints represent one pixel. |
| `(12, 20, 10, 21)` | `ValueError` | A reversed bound produces an actionable error. The caller can add the record's ID. |

[Code design playground](../playgrounds/design-patterns.html)

<a name="test-the-behavior-that-could-break"></a>

## Test just below, at and above the score threshold

The minimum score is 0.5 and the product owner says “at least.” Imagine changing the operator from greater-than-or-equal to strictly greater. Which input would catch you?

![The exact threshold is the only disagreement between greater than and greater than or equal in this example.](assets/atlas/2-3.svg)

```python
for score in [0.49, 0.50, 0.51]:
    print(score, score >= 0.50, score > 0.50)
```

```text
0.49 False False
0.5 True False
0.51 True True
```

Now read the test below. The outer examples execute the comparison, so a line coverage report can be green even when the boundary rule is wrong. The middle example distinguishes the programs. Mutation testing automates this kind of small, deliberate error.

Try mutating the geometry code by exchanging width and height. A square fixture lets the mistake live. Use an asymmetric box and assert both its dimensions and its first pixel.

```python
def keep_detection(score: float) -> bool:
    return score >= 0.5

assert not keep_detection(0.49)
assert keep_detection(0.50)
assert keep_detection(0.51)
```

### Self-check

Suppose a mutation raises the threshold to `0.6`. Which assertions would fail? Would line coverage change?

<details>
<summary>Show answer</summary>

The assertions for `0.50` and `0.51` would fail. The assertion for `0.49` would still pass. The return line is executed in either version, so line coverage is the same when all cases run.

</details>

<a name="software-fundamentals-in-the-age-of-ai"></a>

## An agent can repeat the same mistake in code and tests

A coding agent can make the very same wrong assumption in the implementation, the tests and the README. Hand it a one-pixel example whose answer you already know. Ask where the input gets converted and which caller consumes the result. Open those functions and run a fresh example yourself.

| At score 0.50 | Test says | Code says |
| --- | --- | --- |
| Copied rule | reject | reject |
| User’s rule | keep | reject |

Test-driven development starts with a behaviour that fails, adds the smallest change that passes and then improves the design with the tests running. In a review, ask to see what failed on the old code. Passing on both versions is a clue that the check misses the change.

AGENTS.md and skills help direct the work. Automated checks enforce particular properties. A complexity and coverage measure such as CRAP draws attention to risky branches. Inspect the decisions those branches implement before dividing them into smaller pieces.

Return to the road monitor. Disconnect the camera during a test. The operator should see a failure, the exporter should preserve the missing observation, and no layer should announce a clear road. That is the review you were trying to make easy.

| Check | What it tells you | Example |
| --- | --- | --- |
| Formatters and linters | Formatters apply a consistent layout. Linters flag configured issues in the source. | Ruff can flag an unused import. A behavior test checks the effect of a coordinate conversion. |
| Regression tests | Selected inputs still produce their expected outputs or errors. | A one-pixel annotation produces a one-pixel crop. |
| Coverage and mutation testing | Coverage shows what ran. Mutation testing checks whether assertions detect selected changes in behavior. | A threshold comparison can have full line coverage while a wrong decision at exactly `0.50` goes undetected. |
| Dependency rules | Imports follow the permitted direction between modules. | The file reader can use geometry helpers. An import of the reader from geometry would fail the check. |
| Complexity analysis | Functions with many control-flow paths deserve a closer look. | If one function branches on file format, coordinate convention and drawing backend, inspect whether the decisions belong in separate modules. |

[Watch Uncle Bob on Software Fundamentals in the Age of AI](https://www.youtube.com/watch?v=zcLPGC-tvgk) · [Current repository CI checks](../../.github/workflows/ci.yml) · [Manual Python capstone](../../labs/research/01-python-manual.md)

**Try it yourself**

A timeout returns an empty list. How does this affect a count of empty roads?

<details>
<summary>Check my reasoning</summary>

It inflates the count whenever a failed request is counted as a successful observation. Track failures separately and report the fraction of roads actually processed.

</details>

<!-- trainee-navigation -->
[← Previous — NumPy, Pandas, data contracts and visual exploration](arrays-data.md) · [Next → — Types, decorators, concurrency and interactive experiments](python-tools.md)
<!-- /trainee-navigation -->
