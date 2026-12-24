# PCA, clustering, t-SNE and UMAP

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Limited labels and active learning](ml-advanced-learning.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Did the model discover cars and trucks, or just two cameras?

![Each of two point clouds contains both car circles and truck squares.](assets/openings/ml-unsupervised.svg)

Each point represents an image. The symbol tells you what the photographer saw. What else could explain the two islands?

<details>
<summary>Check your prediction</summary>

Both shapes appear on both islands. Colour the points by camera before naming the clusters. The watermark in the corner might have had a very successful training run.

</details>

<details>
<summary>Jump to a concept</summary>

- [Feature scale decides which differences dominate distance](#structure-depends-on-representation)

- [PCA keeps the directions with the most variation](#principal-component-analysis)

- [K-means moves centres. Hierarchical clustering merges groups](#k-means-and-hierarchical-clustering)

- [Density can connect a curved cluster that a centre would split](#density-and-graph-methods)

- [Nearby points on a t-SNE map tell you more than distant gaps](#nonlinear-visualization)

- [Colour clusters by camera before naming them after vehicles](#start-with-a-case)

- [Inspect the source image before discarding an outlier](#outliers-and-practical-interpretation)

</details>

<a name="structure-depends-on-representation"></a>

## Feature scale decides which differences dominate distance

Somebody sends you a scatterplot with two gorgeous islands. “We’ve found cars and trucks.” You change the point colour to camera ID. Suddenly you’ve found two cameras.

| Feature | Difference | Squared distance |
| --- | --- | --- |
| Length in m | 2 | 4 |
| Length in cm | 200 | 40,000 |

Each point is an embedding, a vector of measurements. If one coordinate records a watermark, that watermark gets a vote in every distance calculation. Duplicate the coordinate and its contribution to squared Euclidean distance doubles. Measure a length in centimetres instead of metres and its squared contribution grows ten thousandfold. Inspect a few nearest pairs before naming any clusters.

<a name="principal-component-analysis"></a>

## PCA keeps the directions with the most variation

Start with three vehicles whose measured width and height are (1, 1), (2, 2) and (3, 3). Predicting one coordinate from the other is embarrassingly easy. Could we save just one number per vehicle?

![All three vehicles vary along the green diagonal. Project onto the dashed perpendicular and all three land at the centre.](assets/worked/ml-unsupervised-0.svg)

All three vehicles vary along the green diagonal. Project onto the dashed perpendicular and all three land at the centre.

Subtract the mean (2, 2). The points now run along the unit vector (1, 1)/√2. Their dot products with it are −√2, 0 and √2. Multiply each score by the direction and add back the mean. Both measurements return exactly. Along the perpendicular direction every score was zero.

Principal component analysis looks for the direction with the largest spread of projected values. For a centred matrix X with one example per row, projection onto a unit vector v gives Xv. Square those entries, sum and divide by n − 1 to get vᵀXᵀXv/(n − 1). The leading eigenvector of the covariance matrix maximizes that expression. The next component takes the best remaining perpendicular direction.

In an SVD of X, use the right singular vectors for those directions. Each squared singular value divided by the sum of all squares gives a share of variance. Standardization changes which measurements dominate. Fit the transformation on training data. Check recognition after projection because a tiny low-variance marking may be the only clue that separates two vehicle types.

### Self-check

Brightness varies much more than shape, while shape predicts vehicle type. What might retaining only the highest-variance component discard?

- A. The number of training examples

- B. Every variation in brightness

- C. The labels used by PCA during fitting

- D. Useful shape information

<details>
<summary>Show answer and explanation</summary>

**D. Useful shape information**

PCA chooses directions of variance without class labels. High variance can describe illumination rather than the distinction relevant to the task.

</details>

<a name="k-means-and-hierarchical-clustering"></a>

## K-means moves centres. Hierarchical clustering merges groups

Once you’ve picked a distance, put two centres on the line at 0 and 8. Each point chooses the closer one. Move each centre to the average of its volunteers. Who gets to move in the next round?

```python
points, centres = [0, 2, 8, 10], [0, 8]
groups = {c: [] for c in centres}
for x in points:
    groups[min(centres, key=lambda c: abs(x-c))].append(x)
print(groups)
print([sum(g)/len(g) for g in groups.values()])
```

```text
{0: [0, 2], 8: [8, 10]}
[1.0, 9.0]
```

K-means minimizes the total squared distance from points to their assigned centres. Choosing the nearest centre minimizes the objective with centres fixed. Taking the average minimizes it with groups fixed. Both steps can improve the fit, yet different starting points may end at different solutions. Try multiple seeds and decide how to handle an empty group.

![Each ring moves to the mean of its assigned dots. Watch the colours change when a different ring becomes closer.](assets/means.gif)

Each ring moves to the mean of its assigned dots. Watch the colours change when a different ring becomes closer.

Agglomerative clustering begins at the other extreme, one group per example. Single linkage merges using the closest pair and can form long chains. Complete linkage uses the farthest pair and favours compact groups. Ward’s method asks which merge increases within-group squared error least. Cutting the tree at a different height changes how many groups survive.

<a name="density-and-graph-methods"></a>

## Density can connect a curved cluster that a centre would split

Two crescent-shaped roads can have almost the same centre. A distance-to-centre rule will cut through them. DBSCAN instead asks whether you can walk along each road through crowded neighbourhoods. Pick a radius and a minimum count. Points meeting that count form the dense core. Nearby border points can join, while isolated examples may stay unassigned. One radius can be a poor compromise for city and desert.

![Neighbours trace two arcs even though the centres lie in the gap.](assets/atlas/13-3.svg)

Spectral clustering links similar examples in a graph. A useful split cuts few strong links. Change the neighbourhood scale and inspect which bridges appear before interpreting a new group as a discovery.

<a name="nonlinear-visualization"></a>

## Nearby points on a t-SNE map tell you more than distant gaps

Imagine a seating plan that tries to put friends together. Two tables at opposite ends of the room needn’t contain sworn enemies. The room just ran out of space. Read a two-dimensional embedding with the same caution.

![Both maps preserve local groups. The distance between groups changes.](assets/atlas/13-4.svg)

t-SNE tries to preserve neighbourhood probabilities. Perplexity adjusts their effective scale. UMAP builds a locally scaled neighbour graph and lays out weighted connections. Its neighbour count and minimum distance affect the picture. Rerun with several settings and check neighbours in the original vectors before making a claim about a gap.

<a name="start-with-a-case"></a>

## Colour clusters by camera before naming them after vehicles

Go back to the two islands. Pick a car in each and two different vehicles on the same island. Look for matching borders, timestamp overlays and compression. Remove just the suspected cue and re-encode the same examples. If cross-camera vehicle retrieval improves while camera prediction weakens, the shortcut hypothesis has survived a useful test.

![The prettiest cluster might be a sensor. Appearance axis; Semantic labels; Two competing structures](assets/ml-unsupervised-toy.svg)

<a name="outliers-and-practical-interpretation"></a>

## Inspect the source image before discarding an outlier

A lone dot might be a rare truck. It might be a corrupt JPEG. Open the image and trace it to its source. Rank the first K examples a reviewer could realistically inspect and measure how many matter. Keep a random comparison sample. The most important failure may be sitting comfortably inside the biggest cluster.

| Isolated point | Next check |
| --- | --- |
| Rare truck | other views |
| Corrupt file | decoded pixels |

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://cs229.stanford.edu/notes/cs229-notes7a.pdf](http://cs229.stanford.edu/notes/cs229-notes7a.pdf)

- [http://cs229.stanford.edu/notes2019fall/cs229-notes10.pdf](http://cs229.stanford.edu/notes2019fall/cs229-notes10.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-13.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-13.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-14.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-14.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-16.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-16.pdf)

- [https://distill.pub/2016/misread-tsne/](https://distill.pub/2016/misread-tsne/)

- [https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/14_feat-extract/14_feat-extract__slides.pdf](https://github.com/rasbt/stat479-machine-learning-fs19/blob/master/14_feat-extract/14_feat-extract__slides.pdf)

- [https://medium.com/data-science/a-guide-to-clustering-algorithms-e28af85da0b7](https://medium.com/data-science/a-guide-to-clustering-algorithms-e28af85da0b7)

- [https://muttinenisairohith.medium.com/regression-classification-and-clustering-understanding-core-machine-learning-concepts-8a546bfc1a96](https://muttinenisairohith.medium.com/regression-classification-and-clustering-understanding-core-machine-learning-concepts-8a546bfc1a96)

- [https://pair-code.github.io/understanding-umap/](https://pair-code.github.io/understanding-umap/)

- [https://towardsdatascience.com/dbscan-clustering-explained-97556a2ad556](https://towardsdatascience.com/dbscan-clustering-explained-97556a2ad556)

- [https://towardsdatascience.com/k-means-clustering-explained-4528df86a120](https://towardsdatascience.com/k-means-clustering-explained-4528df86a120)

- [https://towardsdatascience.com/t-sne-clearly-explained-d84c537f53a](https://towardsdatascience.com/t-sne-clearly-explained-d84c537f53a)

- [https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68](https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68)

- [https://www.kaggle.com/code/vipulgandhi/spectral-clustering-detailed-explanation](https://www.kaggle.com/code/vipulgandhi/spectral-clustering-detailed-explanation)

</details>

**Try it yourself**

For points 0, 2, 8 and 10, start centres at 0 and 8. Where do they move after one step?

<details>
<summary>Check my reasoning</summary>

The groups are {0, 2} and {8, 10}. Their means are 1 and 9.

</details>

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Limited labels and active learning](ml-advanced-learning.md)
<!-- /trainee-navigation -->
