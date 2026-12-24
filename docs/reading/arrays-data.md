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

- [Arrays describe both values and layout](#arrays-describe-both-values-and-layout)

- [Indexing, slicing and broadcasting](#indexing-slicing-and-broadcasting)

- [Numerical work needs scale and stability](#numerical-work-needs-scale-and-stability)

- [Pandas is an indexed data model](#pandas-is-an-indexed-data-model)

- [EDA and useful visualizations](#eda-and-useful-visualizations)

- [Retained practice routes](#retained-practice-routes)

</details>

## Arrays describe both values and layout

Take a two-by-two grayscale image with rows [10, 20] and [30, 40]. You want to subtract each row’s mean. The means are [15, 35]. Try the subtraction on paper before handing it to NumPy.

An array carries a shape, a type for each value and strides that describe how far to move through memory along each axis. Convert unsigned pixels to a floating type before subtracting so negative differences survive.

A contiguous RGB byte image of width 640 advances three bytes per column and 1,920 per row. A crop 100 pixels wide can retain that original row stride. Its visible pixels occupy 300 bytes per row but successive starts are still 1,920 bytes apart. Code passing a raw pointer to a native routine must respect strides or make a contiguous copy.

HWC and CHW specify whether channels come last or first. Transposing changes axis order. RGB and BGR specify what the channel values mean. Transposing alone leaves red and blue in the same channel order. Use one unmistakably red pixel at a known location to verify both conversions.

## Indexing, slicing and broadcasting

NumPy lines up shapes from the right. A vector of length two matches the last axis, so the first row becomes [−5, −15]. A slice can also share memory with its parent. Editing the crop may edit the image.

Take three rows with two columns, area and speed. Subtract [20, 4] and NumPy applies 20 to every area and 4 to every speed. To subtract a distinct scalar per row, use shape (3, 1). Compare dimensions from the right. Equal sizes work, a singleton can stretch, and other mismatches fail.

Basic slicing usually returns a view. Integer-array and Boolean indexing generally return copies. If you hold a tiny slice of a huge allocation, the parent can remain alive. A deliberate copy can therefore reduce long-term memory use.

<a name="start-with-a-case"></a>

## A square array can hide a normalization bug

Keep the row axis and leave a singleton column with x.mean(axis=1, keepdims=True). The shape is now (2, 1). Each mean repeats across its row and both rows become [−5, 5]. Test a rectangular image too.

The following two rows have three features that differ by factors of ten. Average down the rows to obtain [2, 20, 200]. Subtract that vector and each column should sum to zero. Now imagine adding a third row. Subtracting a length-three vector of row means also runs, even though it puts the wrong quantity in every column. Check the zero-sum invariant as well as the shape.

![The code runs. The wrong axis wins. Objects × features; Feature means; Try a 2 × 3 input](assets/arrays-data-toy.svg)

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

## Numerical work needs scale and stability

A constant row has zero standard deviation. Decide what a normalized constant row should mean before dividing. For exponentials in a softmax, subtract the largest score first. The common factor cancels in the ratio.

Floating-point addition rounds after each operation. Adding tiny values to a large running total can lose them. Accumulate in a wider type when accuracy matters. For softmax, divide numerator and denominator by exp(max score) before evaluating. The largest exponential becomes one and every other term is at most one. Check for nonfinite inputs before applying that trick.

## Pandas is an indexed data model

Pandas aligns Series by index labels. Two tables can have the same length and a different order. Join predictions to annotations by a stable key and check how many times each key appears on both sides.

An inference worker finishes images C, A, B. The annotation table lists A, B, C. Assigning the raw output array by position attaches every answer to the wrong image. Give each prediction its image ID and merge with a declared one-to-one expectation. An outer join with an indicator exposes IDs present on only one side.

A missing confidence can mean a failed job, no detection or an older record. Keep a status column until you know which. Replacing every missing score with zero turns a service failure into an apparently confident negative.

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

## EDA and useful visualizations

Start exploration with a histogram of pixel ranges by camera. Then open images near each peak. A second peak may reveal a camera storing values from 0 to 1 alongside cameras storing 0 to 255.

Count unique sources before drawing a chart. A histogram of every frame may mostly describe one long recording. Plot distributions per camera with shared bins, show group sizes and inspect examples from the tails. For a model comparison, plot paired differences on the same inputs. A mean improvement can conceal one camera on which every result got worse.

Build a Pandas DataFrame with one row per prediction, then plot score against box area. Colour by camera and label a few outliers by image ID. Use Seaborn for a quick distribution comparison, Plotly Express for selectable points or a Bokeh HoverTool for custom fields. A confusion matrix reveals which classes get mistaken for which others. A violin plot shows density within a group, but check sample sizes before interpreting its shape.

## Retained practice routes

Try the same checks on a real crop. Print its shape and strides before and after transposing it. Predict which index moves one pixel to the right and confirm by reading two adjacent values.

In a Boids simulation each agent reacts to nearby positions and velocities. Broadcasting a position array of shape (N, 2) against a version with an inserted axis can produce (N, N, 2) pairwise offsets. At N = 10,000, float32 offsets alone need about 800 MB. Process rows in chunks or use a spatial index. Exclude self-pairs and decide what happens when two agents coincide.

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
