# NumPy, Pandas, data contracts and visual exploration

<!-- trainee-navigation -->
[← Previous — Linux, Git, containers and Python foundations](development-foundations.md) · [Next → — Writing good code](good-code.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Two frames, three measurements per frame. You subtract an average and the whole table now averages zero. Did you remove each measurement’s baseline, or did you force each frame’s average to zero? Both operations pass that first check.

<details>
<summary>Jump to a concept</summary>

- [Read a 2 × 3 array as frames by measurements](#arrays-describe-both-values-and-layout)

- [Axis 0 combines rows and leaves three column means](#indexing-slicing-and-broadcasting)

- [A zero spread makes normalization undefined](#numerical-work-needs-scale-and-stability)

- [Pandas aligns by labels even after rows move](#pandas-is-an-indexed-data-model)

- [Split exploratory plots by source to expose missing records](#eda-and-useful-visualizations)

- [Retained practice routes](#retained-practice-routes)

</details>

<a name="arrays-describe-both-values-and-layout"></a>

## Read a 2 × 3 array as frames by measurements

![Columns A, B, C have means 2, 20, 200. Centering leaves opposite values within each column.](assets/program-means.svg)

Read down column B. Average 10 and 30 to get 20, then subtract that 20 from both entries. The green residuals sum to zero in each column.

Shape gives the lengths of the axes. Here the first index picks a frame, the second a measurement. For a contiguous array of 32-bit floats, each value occupies four bytes. Advancing one column moves four bytes. Advancing one row skips three values, or twelve bytes. These byte steps are the **strides**. Transposing swaps them, so the same storage can answer a different indexing request.

A NumPy array has shape, dtype, strides and an underlying storage buffer. A three-channel image could be height × width × channels (HWC) or channels × height × width (CHW); the number of dimensions alone does not distinguish them. Define channel order, value range, coordinate units and batch dimension. An unsigned byte subtraction can wrap around; convert to a suitable signed or floating type before computing differences. A reshape reorganizes indexing and may share storage, while a transpose changes axis order. Neither operation by itself converts RGB to BGR.

<a name="indexing-slicing-and-broadcasting"></a>

## Axis 0 combines rows and leaves three column means

The column means form one row, shape (1, 3). NumPy lines up the final dimensions first. Three means fit three measurements. The one row can serve both frames. This automatic reuse along an axis of length one is called **broadcasting**.

Now switch to averaging each frame’s three measurements. Only do this if the measurements share a meaningful scale. Each frame needs its own number, reused across columns. That gives a (2, 1) column. Predict the sign of frame 101’s last residual before switching axes.

With row means, 100 − (1 + 10 + 100)/3 = 63. The alternative calculation gave −100. Checking the sign of that single entry is more informative than checking the grand mean. Both grand means vanish because each group’s deviations sum to zero.

Basic slices often return views. If `b = a[:, :3]`, editing b may change a. Advanced integer or boolean indexing normally produces a copy, so editing that result may leave a unchanged. Check the intended mutation explicitly rather than guessing from matching printed values. A mask over rows is not a mask over channels. Keep stable sample IDs alongside filtering and reordering.

Broadcasting aligns shapes from the right. Dimensions are compatible if they are equal or one is 1. For an N-by-D feature matrix, a length-D mean can be subtracted per feature. A length-N vector is not automatically a column of sample weights: reshape it to N-by-1. With N equal to D, the wrong operation may run successfully and normalize the wrong axis. Design a non-square counterexample. Vectorized code moves loops into efficient implementations, but materializing N-by-N distances can use far more memory than chunked computation.

<a name="start-with-a-case"></a>

## A square array can hide a normalization bug

Consider two objects described by three features: `[[1,10,100],[3,30,300]]`. To centre each feature, subtract its mean across objects. The means are `[2,20,200]`, so the two centred rows should be `[-1,-10,-100]` and `[1,10,100]`.

With three objects and three features, an incorrectly oriented operation may still run because both axes have length three. This two-by-three example makes the roles of the axes visible. The goal is to check what the operation means, not merely whether NumPy accepts it.

```python
import numpy as np

x = np.array([[1, 10, 100], [3, 30, 300]])
feature_means = x.mean(axis=0, keepdims=True)
centered = x - feature_means
print(centered.tolist())
```

This prints:

```text
[[-1.0, -10.0, -100.0], [1.0, 10.0, 100.0]]
```

To see the silent bug, drop the last column. The row means are 5.5 and 16.5. Remove `keepdims=True` and NumPy treats the resulting pair as a correction for the two columns. It subtracts 16.5 from 10 in the first row, even though 16.5 came from the second row.

```python
import numpy as np

square = np.array([[1, 10], [3, 30]])
wrong = square - square.mean(axis=1)
right = square - square.mean(axis=1, keepdims=True)
print(wrong.sum(axis=1), right.sum(axis=1))
assert np.allclose(right.sum(axis=1), 0)
```

```text
[-11.  11.] [0. 0.]
```

For the original three columns keep a (1, 3) feature mean. For row centering keep a (2, 1) frame mean. The singleton axis marks where reuse occurs.

Shapes, dtypes and indexing become much easier to reason about once every axis has a named role.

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

## A zero spread makes normalization undefined

Consider a fourth measurement that is always 7. Centering turns the entire column into zeros. Standardizing would also divide by its standard deviation, the typical size of a deviation from the mean. That spread is zero here. Flag the constant column and agree whether to drop it or deliberately map it to zero. A new nonconstant value at inference then deserves attention.

### Center each column, then divide by its spread unless that spread is zero

For B the deviations are −10 and +10. Average their squares and take the square root to get σ = √100 = 10. Dividing by ten puts B on the same scale as A. Here we divide the sum of squares by the number of observations.

![The first three columns all become minus one and plus one. The constant fourth column has no spread.](assets/column-spread.svg)

Use the training means and spreads again at test time. A constant training column needs an explicit policy before division.

Floating-point sums depend on order and precision; compare with tolerances justified by scale, not exact equality by default. Normalize features using statistics fitted only on training data and reuse those values at validation/inference. Protect zero denominators explicitly and report degenerate inputs. If every pixel in a patch is constant, normalized correlation has no defined variance normalization; returning a perfect score would invent evidence.

<a name="pandas-is-an-indexed-data-model"></a>

## Pandas aligns by labels even after rows move

A DataFrame pairs columns with row labels. Operations align on index labels, which can silently reorder or introduce missing values. Use `loc` for label-oriented selection and `iloc` for positions. A merge can multiply rows when keys are not unique. Before joining predictions and labels, assert expected key uniqueness and use merge validation; inspect unmatched IDs. Grouping by source video or acquisition session is different from grouping by class and is essential when creating independent evaluation sets.

Missingness carries information. Distinguish absent measurements, failed parsing and a genuine zero. Choose imputation based on the data-generating process; fit its parameters on training data. A date parsed in the wrong timezone can change a cohort or temporal split. Persist schema and units and verify that saving and reloading preserve intended meaning.

### Attach predictions to records by identity

Suppose an inference batch contains frames 101, 102 and 103. A downstream operation sorts predictions by confidence, giving order 103, 101, 102. If you append the ground-truth labels as a plain list in the original order, the row counts still match. The evaluation now compares three predictions with the wrong frames.

![Frame 103 on top matches the bottom label. Frames 101 and 102 move up one row.](assets/program-join.svg)

Each line connects equal frame IDs. Compare by position instead and all three pairs are wrong.

A DataFrame can align values by index or join records on an explicit key. Use a stable frame identifier and check the expected relationship before joining. For one prediction per frame, duplicate IDs deserve investigation. For detections, many rows per frame may be normal, so you need the appropriate frame and detection identity for the task. Also check unmatched rows. A join that silently discards frames with no prediction can make a detector appear more complete than it is.

```python
import pandas as pd

truth = pd.DataFrame({"frame": [101, 102, 103], "cars": [2, 0, 1]})
pred = pd.DataFrame({"frame": [103, 101], "estimate": [1, 2]})
audit = truth.merge(pred, on="frame", how="outer",
                    validate="one_to_one", indicator=True)
print(audit.loc[audit["_merge"] == "left_only", "frame"].tolist())
```

```text
[102]
```

Here we deliberately lost the final prediction after sorting. An outer join keeps IDs from either table. The indicator marks IDs found only on the left or right, or in both. Frame 102 had zero cars, yet its missing prediction tells us nothing about what the model would have reported. Duplicate frame 101 in the prediction table to see the one-to-one check reject a different error.

This is a useful companion to the array example. Shape checks catch many mistakes about axes. They cannot tell whether one row still refers to the same real example after sorting or filtering.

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

## Split exploratory plots by source to expose missing records

Suppose all 90 daylight frames and only five of ten night frames have predictions. A report of 95% coverage hides a 50% failure rate after dark. Count expected frames before filtering. For exploratory data analysis (EDA), plot the available fraction by source with each denominator alongside it.

Start with row counts, duplicate IDs, missingness, ranges and label frequencies. Plot distributions split by class, source, sensor or time, rather than only a global average. Scatterplots reveal relationships and outliers; histograms show distributions and depend on binning; box/violin plots compare groups; a confusion matrix shows directional mistakes. Seaborn gives concise statistical plots, Plotly Express adds hover and selections, and Bokeh offers interactive plots and HoverTools. A library choice does not repair a biased sample.

For an experiment comparison, show effect size and uncertainty alongside the aggregate score. Add representative successful outputs and deliberately selected failure cases, then state how they were chosen. An attractive montage of easy cases is not an unbiased evaluation. Export the plotting data and configuration so another person can regenerate the figure without rerunning training.

## Retained practice routes

The legacy NumPy selection was: 1–31 except 2, 4, 5, 23, 27, 28, 31; then 35, 37–40, 45, 46, 50; then 52–55, 58, 59, 61, 64, 65, 70–72, 74, 75, 83, 89. Use those exercises as remediation if useful, with no requirement to repeat an already understood concept. The Pandas route selected one dataset from sections 1–5 and optionally the Titanic exploration. Boids illustrates interacting agents, vectorized pairwise distances and update-order effects. The current application exercises supply the default practical setting; these historical exercises remain available through the source map.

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

<!-- trainee-navigation -->
[← Previous — Linux, Git, containers and Python foundations](development-foundations.md) · [Next → — Writing good code](good-code.md)
<!-- /trainee-navigation -->
