# PCA, clustering, t-SNE and UMAP

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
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

- [Structure depends on representation](#structure-depends-on-representation)

- [Principal component analysis](#principal-component-analysis)

- [K-means and hierarchical clustering](#k-means-and-hierarchical-clustering)

- [Density and graph methods](#density-and-graph-methods)

- [Nonlinear visualization](#nonlinear-visualization)

- [Outliers and practical interpretation](#outliers-and-practical-interpretation)

</details>

## Structure depends on representation

An embedding is a list of numbers used to represent an example. Distance measures similarity only in the features that made it into that list. A camera watermark can be a wonderfully consistent feature.

A clustering algorithm sees distances, densities or neighbourhood relations. To understand the consequences, duplicate a feature. In squared Euclidean distance its difference now counts twice. Switching metres to centimetres multiplies its squared contribution by 10,000. Repeat the clustering with physically justified units and with standardized features. Inspect which neighbours changed before choosing an interpretation.

## Principal component analysis

Centre the points by subtracting their mean. Principal component analysis finds the direction along which their projections vary most. Project onto it by taking a dot product. The next direction captures as much remaining variation as possible while staying perpendicular.

Put three measurements at (1, 1), (2, 2) and (3, 3). After centring, every point lies on the line with unit direction (1, 1)/√2. Dot products with that direction give −√2, 0 and √2. Multiply each score by the direction and add the mean to recover the original data exactly. The perpendicular coordinate carries zero variance.

For a centred matrix X with observations in rows, variance along a unit direction v is vᵀXᵀXv/(n − 1). Its maximum occurs at the leading eigenvector of the covariance matrix. Equivalently, the right singular vectors of X supply the directions. Squared singular values divided by their total give explained variance fractions.

Large variance could come from illumination. A small low-variance feature might distinguish the rare class. Fit centring and projection only on training data and compare held-out task performance across retained dimensions. When visualizing an extreme score, open the actual image.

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

## K-means and hierarchical clustering

K-means alternates two steps. Assign each point to its nearest centre, then move each centre to its assigned mean. Hierarchical clustering instead builds a nested family of groups. Where you cut the resulting tree determines the grouping.

![Each ring moves to the mean of its assigned dots. Watch the colours change when a different ring becomes closer.](assets/means.gif)

Each ring moves to the mean of its assigned dots. Watch the colours change when a different ring becomes closer.

K-means minimizes the sum of squared distances to assigned centres. Nearest-centre assignment minimizes it for fixed centres. Taking each group mean minimizes it for fixed assignments. Each step can only improve or preserve the objective, yet different starts can reach different solutions. Try multiple seeds and inspect empty clusters.

Agglomerative clustering starts with singletons. Single linkage merges through the nearest pair and can chain groups through a few points. Complete linkage uses the farthest pair and favours compact groups. Ward’s method chooses the smallest increase in within-group squared error. Read the merge height before cutting the dendrogram.

## Density and graph methods

What if the number of groups is unknown? DBSCAN connects samples through dense neighborhoods and can leave isolated points unassigned. A graph method represents each sample as a node and links similar neighbors. Spectral clustering uses that graph to find groups. Try changing the distance scale before interpreting a cluster as a new object class.

## Nonlinear visualization

t-SNE and UMAP try to keep important neighbourhood relationships in a low-dimensional picture. Layout changes with settings and initialization. Measure neighbour agreement in the original space before interpreting a gap on the screen.

t-SNE turns nearby high-dimensional pairs into large conditional probabilities and fits a low-dimensional distribution with heavier tails. Perplexity influences the effective neighbourhood size. UMAP builds a locally scaled neighbour graph and tries to preserve its weighted connections. Its neighbour count and minimum distance affect the result. Run multiple seeds and compare actual nearest neighbours before calling two islands separate populations.

<a name="start-with-a-case"></a>

## Two clusters, two possible explanations

Colour the same plot by camera, then by vehicle type. If camera explains the split, repeat the analysis inside each camera. Look for cross-camera neighbours depicting the same vehicle type.

Choose two images in different islands that show the same vehicle type. Now find two from one island that show different types. Compare borders, compression, timestamp overlays and brightness. Remove one suspected cue and re-encode. If camera labels become harder to predict while vehicle retrieval improves, you have evidence that the representation was spending capacity on a shortcut.

![The prettiest cluster might be a sensor. Appearance axis; Semantic labels; Two competing structures](assets/ml-unsupervised-toy.svg)

## Outliers and practical interpretation

An isolated point could be rare equipment or a decoding error. Open the crop, trace its source and check whether the same conclusion survives another representation.

An anomaly score depends on the reference population. A snow-covered road can be anomalous relative to summer imagery and ordinary in winter. Build a review set containing data errors, rare valid cases and common examples. Measure precision among the first K items a reviewer can open. Keep a random sample to estimate which failures never reach the top of the queue.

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

- [https://www.geeksforgeeks.org/machine-learning/ml-expectation-maximization-algorithm/](https://www.geeksforgeeks.org/machine-learning/ml-expectation-maximization-algorithm/)

- [https://www.kaggle.com/code/vipulgandhi/spectral-clustering-detailed-explanation](https://www.kaggle.com/code/vipulgandhi/spectral-clustering-detailed-explanation)

</details>

**Try it yourself**

For points 0, 2, 8 and 10, start centres at 0 and 8. Where do they move after one step?

<details>
<summary>Check my reasoning</summary>

The groups are {0, 2} and {8, 10}. Their means are 1 and 9.

</details>

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
<!-- /trainee-navigation -->
