# NumPy, Pandas, data contracts and visual exploration

<!-- trainee-navigation -->
[← Previous — Linux, Git, containers and Python foundations](development-foundations.md) · [Next → — Writing good code](good-code.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Which subtraction gives every row a mean of zero?

![The rows are 10, 20 and 30, 40. Option A subtracts 15 and 35 in each row. Option B subtracts 15 across the first row and 35 across the second.](assets/openings/arrays-data.svg)

Subtract each proposed grid from the pixels, one entry at a time. Try just the first row.

<details>
<summary>Check your prediction</summary>

B works. The first row should become −5 and 5. A gives −5 and −15 instead. Both calculations run on a square array, which makes this a particularly polite bug.

</details>

![Compare the first row. The middle grid subtracts 15 and 35. The right grid subtracts 15 twice, which centres the row.](assets/axes.svg)

Compare the first row. The middle grid subtracts 15 and 35. The right grid subtracts 15 twice, which centres the row.

<details>
<summary>Jump to a concept</summary>

- [Array strides turn a pixel coordinate into a byte offset](#arrays-describe-both-values-and-layout)

- [Broadcasting lines up trailing dimensions first](#indexing-slicing-and-broadcasting)

- [Column means should leave each feature centred at zero](#start-with-a-case)

- [Cast before subtracting or a dark pixel can look bright](#numerical-work-needs-scale-and-stability)

- [Join predictions to labels by ID, even after sorting](#pandas-is-an-indexed-data-model)

- [Plot confidence against object size and colour by camera](#eda-and-useful-visualizations)

- [Pairwise distances between N birds need N² entries](#retained-practice-routes)

</details>

<a name="arrays-describe-both-values-and-layout"></a>

## Array strides turn a pixel coordinate into a byte offset

Take one RGB pixel at row 1, column 2 of a 640-pixel-wide image. With tightly packed bytes, its red component sits 1 × 1,920 + 2 × 3 = 1,926 bytes from the start. Those two multipliers are strides. They tell you how far a step along each axis moves through storage.

| Step | Bytes per step | Offset |
| --- | --- | --- |
| 1 row | 1,920 | 1,920 |
| 2 columns | 3 | 6 |
| Red channel | 0 extra | 1,926 bytes |

Cut out a 100-pixel strip. Its visible row uses 300 bytes. If the strip is a view, the next row may still start 1,920 bytes later. A native function expecting consecutive rows will read the wrong pixels unless you pass strides or supply a contiguous copy.

HWC and CHW describe where the channel axis lives. RGB and BGR describe the order of values along that axis. Transpose an image containing one red pixel. Verify both where the red response moved and which channel now holds it.

<a name="indexing-slicing-and-broadcasting"></a>

## Broadcasting lines up trailing dimensions first

Back to the two rows [10, 20] and [30, 40]. The row means are 15 and 35. Subtract that length-two vector and NumPy matches it to the last axis. The first row becomes [−5, −15]. We wanted [−5, 5].

![The row sums reveal the mistake. Only the right-hand result centres both rows.](assets/worked/arrays-data-0.svg)

The row sums reveal the mistake. Only the right-hand result centres both rows.

A shape of (2, 1) tells NumPy to reuse one mean across each row. Compare axes from the right. Matching dimensions work, a dimension of one can stretch, and other mismatches raise an error. Predict which expression will fail if you add a third column.

```python
import numpy as np
x = np.array([[10, 20], [30, 40]], dtype=float)
print(x - x.mean(axis=1))
print(x - x.mean(axis=1, keepdims=True))
```

```text
[[ -5. -15.]
 [ 15.   5.]]
[[-5.  5.]
 [-5.  5.]]
```

A basic slice usually shares storage. Integer-array and Boolean indexing usually make copies. A tiny crop can keep a huge parent alive, so a deliberate copy can sometimes free memory.

<a name="start-with-a-case"></a>

## Column means should leave each feature centred at zero

Turn the image into a table of measurements. Each row is now an object. The three columns have different units, so we want the mean of each column. That reverses the reduction axis from the previous example.

The two objects below give column means [2, 20, 200]. Check that each resulting column sums to zero. A third object would make the matrix square and let several wrong expressions run. A physical invariant like the zero sum catches what a shape assertion misses.

![Subtract 2, 20 and 200 from both rows. The resulting columns each sum to zero.](assets/arrays-data-toy.svg)

```python
import numpy as np

x = np.array([[1, 10, 100], [3, 30, 300]])
feature_means = x.mean(axis=0, keepdims=True)
centered = x - feature_means
print(centered.tolist())
```

```text
[[-1.0, -10.0, -100.0], [1.0, 10.0, 100.0]]
```

### Self-check

X has shape (20, 3), with samples in rows. Which mean removes the average of each feature across samples?

- A. X.mean()

- B. X.mean(axis=1)

- C. X.mean(axis=1, keepdims=True)

- D. X.mean(axis=0, keepdims=True)

<details>
<summary>Show answer and explanation</summary>

**D. X.mean(axis=0, keepdims=True)**

Reducing axis 0 produces one mean per feature. The resulting shape (1, 3) broadcasts across the twenty rows.

</details>

<a name="numerical-work-needs-scale-and-stability"></a>

## Cast before subtracting or a dark pixel can look bright

An unsigned byte cannot store −5. Convert the input to a suitable floating type before subtracting. A constant row has standard deviation zero, so decide how to represent it before standardizing. Large sums lose precision when small terms disappear into rounding. Accumulate in a wider type if that affects your result.

| Pixel change | 10 − 15 | Meaning |
| --- | --- | --- |
| Unsigned byte | 251 | wrapped |
| Signed integer | −5 | darker |

For a different scale problem, try exponentiating 1,000 and 1,001 for softmax. Divide every exponential by exp(1,001) algebraically first. The calculation becomes exp(−1) and exp(0), both harmless. The ratio is unchanged. An infinite input still needs separate handling.

<a name="pandas-is-an-indexed-data-model"></a>

## Join predictions to labels by ID, even after sorting

An inference batch finishes C, A, B. The source table lists A, B, C. Writing the returned values by position assigns every prediction to the wrong image. Give the Pandas Series an ID index or join the DataFrames on a stable key. Ask the merge to validate one-to-one membership when that’s the intended contract.

| Source IDs | A | B | C |
| --- | --- | --- | --- |
| Batch order | C | A | B |
| Batch score | 0.2 | 0.9 | 0.4 |
| Score by ID | 0.9 | 0.4 | 0.2 |

Two rows on each side with the same key produce four joined pairs. An outer join with an indicator also reveals unmatched IDs. Keep a status alongside the score. Missing because decoding failed and missing because no vehicle was found lead to different decisions.

### Self-check

Predictions were sorted by confidence. Labels are still in frame order. Which operation preserves the pairing?

- A. Drop the original IDs before comparing

- B. Sort labels by class first

- C. Join on a stable frame ID and inspect unmatched rows

- D. Assign labels in their current order

<details>
<summary>Show answer and explanation</summary>

**C. Join on a stable frame ID and inspect unmatched rows**

Sorting changes row positions. A stable identifier links a prediction to its actual frame, while unmatched rows reveal omissions.

</details>

<a name="eda-and-useful-visualizations"></a>

## Plot confidence against object size and colour by camera

Start with one point per prediction, area horizontally and confidence vertically. Colour by camera. A second band might be a new object population, or a camera storing pixels in [0, 1] instead of [0, 255]. Open a few examples from each band and check ranges.

![Small vehicles have lower confidence on camera B even at the same width. Illustrative observations.](assets/atlas/1-5.svg)

Count independent recordings as well as rows. Plot histograms with common bins, box or violin plots per source and a confusion matrix for directional mistakes. Seaborn is convenient for quick comparisons. Plotly Express and Bokeh’s HoverTool can reveal the ID behind a point. Always keep a route from an attractive plot back to the actual crop.

<a name="retained-practice-routes"></a>

## Pairwise distances between N birds need N² entries

In Boids, each simulated bird responds to neighbours. Let positions have shape (N, 2). Subtract the same positions with a singleton axis inserted so every bird meets every other bird. The resulting offsets have shape (N, N, 2). At 10,000 birds and four bytes per value the output alone needs 800 MB.

| Birds | Pairs incl. self | Float32 matrix |
| --- | --- | --- |
| 100 | 10,000 | 40 kB |
| 1,000 | 1,000,000 | 4 MB |
| 10,000 | 100,000,000 | 400 MB |

Broadcasting saved you from writing two loops. It didn’t make the answer smaller. Process blocks of rows or use a spatial index, exclude each bird from its own neighbourhood and handle two birds at identical coordinates.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://cs231n.github.io/python-numpy-tutorial/](http://cs231n.github.io/python-numpy-tutorial/)

- [http://www.numpy.org/](http://www.numpy.org/)

- [https://colab.research.google.com/github/pb111/Data-Analysis-and-Visualization-with-Python/blob/master/Plotly%20basics.ipynb#scrollTo=H6Z5_cV2IEs7](https://colab.research.google.com/github/pb111/Data-Analysis-and-Visualization-with-Python/blob/master/Plotly%20basics.ipynb#scrollTo=H6Z5_cV2IEs7)

- [https://github.com/guipsamora/pandas_exercises](https://github.com/guipsamora/pandas_exercises)

- [https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Titanic_Desaster](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Titanic_Desaster)

- [https://github.com/rajivramanjani/UdemyPythonDSML/tree/master/06-Data-Visualization-with-Seaborn](https://github.com/rajivramanjani/UdemyPythonDSML/tree/master/06-Data-Visualization-with-Seaborn)

- [https://github.com/rougier/numpy-100](https://github.com/rougier/numpy-100)

- [https://plotly.com/python/plotly-express/](https://plotly.com/python/plotly-express/)

- [https://www.kaggle.com/code/kanncaa1/plotly-tutorial-for-beginners](https://www.kaggle.com/code/kanncaa1/plotly-tutorial-for-beginners)

- [https://www.kaggle.com/learn/overview](https://www.kaggle.com/learn/overview)

- [https://www.kaggle.com/pmarcelino/comprehensive-data-exploration-with-python](https://www.kaggle.com/pmarcelino/comprehensive-data-exploration-with-python)

- [https://www.labri.fr/perso/nrougier/from-python-to-numpy/#id5](https://www.labri.fr/perso/nrougier/from-python-to-numpy/#id5)

- [https://www.tutorialspoint.com/numpy/index.htm](https://www.tutorialspoint.com/numpy/index.htm)

- [https://www.tutorialspoint.com/python_pandas/index.htm](https://www.tutorialspoint.com/python_pandas/index.htm)

- [https://www.tutorialspoint.com/python_pandas/python_pandas_indexing_and_selecting_data.htm](https://www.tutorialspoint.com/python_pandas/python_pandas_indexing_and_selecting_data.htm)

</details>

**Try it yourself**

What shape holds a separate mean for each channel of an H × W × 3 image?

<details>
<summary>Check my reasoning</summary>

A length-three vector works here because channels come last. For 3 × H × W use (3, 1, 1).

</details>

<!-- trainee-navigation -->
[← Previous — Linux, Git, containers and Python foundations](development-foundations.md) · [Next → — Writing good code](good-code.md)
<!-- /trainee-navigation -->
