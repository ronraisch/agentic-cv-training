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

## Clean-code fundamentals and the original talks

Read the calling code first. Imagine replacing the detector with a different one tomorrow. Which decisions should the person drawing boxes still have to make? Keep decoding and model-specific details close to the detector.

### Read a call site first

Take the statement “preview and export disagree.” Start at a call site. A name like accepts_detection tells you a decision is being made. A name like process tells you almost nothing. For quantities, include the unit. A radius in metres and one in pixels can both be floats and still be incompatible.

A useful boundary lets you name one reason a function might change. Parsing handles input syntax, a geometry function computes area and a renderer chooses colours. If adding a colour changes the parser, look for a representation that accidentally ties those jobs together. A function can be short and still mix all three.

Write down what the caller observes besides the return value. Does the operation change the input image, write a file or update a cache? An in-place painter is perfectly reasonable if its name advertises mutation. A hidden write inside an area calculation makes tests depend on call order.

### Which rules should change together?

Two thresholds can have the same value by coincidence. Ask whether a future request to change one must also change the other. When preview and export promise identical membership, store a single decision rule. When preview is deliberately exploratory, let it diverge and display the active setting.

Try a score of 0.4 after lowering just the preview minimum from 0.5 to 0.3. Follow that record through both paths in the examples. A test on each function in isolation can miss the disagreement. One integration test that compares accepted IDs exposes it immediately.

```python
# preview.py
def preview_accepts(score):
    return score >= 0.5

# export.py
def export_accepts(score):
    return score >= 0.5
```

```python
def accepts_detection(score: float, minimum_score: float) -> bool:
    return score >= minimum_score

# The application loads this once and supplies it to both consumers.
minimum_score = 0.3
assert accepts_detection(0.4, minimum_score)
```

### What belongs in an enum?

A string crossing a service boundary is part of a protocol. Parse it into a known state once. Decide what an unknown state means for an older client. Centralizing the accepted spellings in an enum helps the client reject an unexpected value before it silently treats a pending job as finished.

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

### Refactor without changing the result

Move a rule in small steps. Capture an example of current behaviour, move the decision behind a named function, switch one caller and compare outputs. Switch the second caller and remove the duplicate. A comment earns its place when it explains why equality belongs on a particular side of a boundary.

Try the same review on the shape renderer. If a new shape requires changes in several places, distinguish the genuine new geometry from copies of the same parsing rule. One class per function can make this harder to see. Keep operations near the data whose invariants they protect.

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

## Make the contract visible

Give a successful detection a simple meaning. An empty collection means the image was processed and no boxes survived. A missing file raises an error with the path. Document whether the right and bottom edges belong to a box.

For a box (10, 20, 13, 22), list the columns 10, 11, 12 and rows 20, 21. There are six pixels. A caller treating the final coordinates as inclusive gets twelve. Both answers can come from clean code. Naming the convention and showing a worked example lets the caller choose correctly.

Specify how to handle a reversed box, a box outside the image and a box with zero width. An area routine can reject invalid geometry while a crop operation clips to image bounds. Document which operation owns each decision.

```python
def area(b):
    return (b[2] - b[0]) * (b[3] - b[1])
```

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

## Hide complexity behind a small interface

Separate loading, predicting and drawing. A function that takes an image and returns boxes can serve both a notebook and a worker. The worker decides whether to retry. The drawing function needs neither a queue nor a model.

An older file says that the final pixel belongs to the rectangle. Convert its maximum integer coordinates by adding one at the reader boundary. A one-pixel box then becomes a half-open interval of width one. Applying the conversion twice silently grows every crop, so test the reader through the actual cropper.

Treat an XML reader the same way. Parse the element names and convert strings into typed dimensions there. A renderer that receives a validated circle can draw it whether the source was XML or an API. Test a missing radius at the reader and a known radius at the renderer.

This is the idea behind a deep module. A small public interface absorbs enough complexity that many callers can forget about file conventions. Verify both a valid conversion and the error a caller receives for a malformed record.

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

| Inclusive input | Expected result | What the case checks |
| --- | --- | --- |
| `(10, 20, 12, 21)` | `(10, 20, 13, 22)`, area 6 | The conversion advances both upper bounds. The resulting crop spans 2 rows and 3 columns. |
| `(10, 20, 10, 20)` | `(10, 20, 11, 21)`, area 1 | Equal inclusive endpoints represent one pixel. |
| `(12, 20, 10, 21)` | `ValueError` | A reversed bound produces an actionable error. The caller can add the record's ID. |

[Code design playground](../playgrounds/design-patterns.html)

## Test the behavior that could break

For a half-open box extending from x = 2 to x = 5, assert that the crop has width three and starts at column two. A test that checks width alone passes if every box shifts one pixel.

Change the comparison in the example from greater-than-or-equal to strictly greater. The tests at 0.49 and 0.51 keep passing. Only 0.50 distinguishes the two programs. Both versions can execute every line. Coverage tells you where the tests travelled, while this mutation tells you whether they noticed the decision.

Try a second mutation that swaps width and height. A square fixture may hide it. Choose a box with unequal sides and check the actual crop dimensions and first pixel. Calculate the expected result independently of the helper under test.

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

## Software fundamentals in the age of AI

Ask a coding agent to trace one result to the screen. Check the cited caller yourself, run a new input and reopen the output. If you only ran a unit test, say exactly which behavior that test covered.

### Review an agent’s evidence

A coding agent can make a mistaken convention consistent across implementation, documentation and tests. Give the reviewer a separate example with a known answer. Ask it to trace that example from the original input to the saved artifact. Check the cited functions and rerun the example yourself.

Project instructions and skills guide the agent. Automated checks enforce specific claims on every run. A complexity-and-coverage measure such as CRAP highlights branches that are both complicated and poorly exercised. Treat a high score as an invitation to inspect decisions. Splitting a function into tiny wrappers can lower a number while leaving the underlying risk intact.

Read AGENTS.md before assigning a change. For test-driven development (TDD), start with one failing example, implement just the behaviour it requires, then simplify while the test stays green. Ask the agent to show the failure against the old code. If a test passes before and after the fix, check whether it ever reaches the bug.

Review in two passes. First compare observable behaviour, including failure cases. Then ask whether a future maintainer can find the policy and change it once. If a patch touches unrelated modules, separate the mechanical refactor from the policy change so each result can be verified.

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
