# PCA, clustering, EM/GMM, t-SNE and UMAP

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Did we discover two kinds of vehicle or two cameras?

You plot image embeddings, one point per crop. Two islands appear. Before naming either island, pick a few points from each and look at the original images.

<details>
<summary>Jump to a concept</summary>

- [Structure depends on representation](#structure-depends-on-representation)

- [Principal component analysis](#principal-component-analysis)

- [K-means and hierarchical clustering](#k-means-and-hierarchical-clustering)

- [Density and graph methods](#density-and-graph-methods)

- [Mixtures and expectation maximization](#mixtures-and-expectation-maximization)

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

For curved groups, ask who can reach whom through dense neighbourhoods. DBSCAN expands around points with enough nearby neighbours and can leave isolated points unassigned. Graph methods connect neighbours and search for strongly connected communities.

For DBSCAN, choose a radius and a minimum count. A core point has enough neighbours in that radius. Connected core points form groups, with nearby border points attached. A bridge of sparse points need not merge two dense regions. One radius can fail when densities vary strongly.

Spectral clustering builds a weighted neighbour graph. The graph Laplacian encodes how rapidly a quantity changes between connected points. Eigenvectors with small eigenvalues vary slowly within well-connected regions, giving coordinates in which a cut can be easier to find.

## Mixtures and expectation maximization

A Gaussian mixture gives each point a share of membership in each bell-shaped component. Expectation maximization alternates estimating those shares and updating each component’s mean, covariance and weight from them.

A mixture distribution $p(x)=\sum_k\pi_k\,\mathcal{N}(x\mid\mu_k,\Sigma_k)$ chooses a component with probability πₖ and draws a sample from its Gaussian. For one observation, multiply each density by its component weight and normalize. If the products are 0.12 and 0.08, the responsibilities are 0.6 and 0.4.

In the maximization step each component gets a weighted mean and covariance. Its new mixture weight is its total responsibility divided by the sample count. Iterate and track log likelihood. A covariance can collapse around one point, so add a small variance floor. Compare initializations and inspect components with tiny effective membership.

### Self-check

What does the E-step of Gaussian-mixture EM calculate from the current component parameters?

- A. A new set of observed measurements

- B. The final number of components

- C. Fractional membership of each observation in each component

- D. An exact global optimum

<details>
<summary>Show answer and explanation</summary>

**C. Fractional membership of each observation in each component**

The E-step estimates responsibilities under the current model. The M-step uses those responsibilities to refit parameters.

</details>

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

- [https://towardsdatascience.com/expectation-maximization-for-gmms-explained-5636161577ca](https://towardsdatascience.com/expectation-maximization-for-gmms-explained-5636161577ca)

- [https://towardsdatascience.com/k-means-clustering-explained-4528df86a120](https://towardsdatascience.com/k-means-clustering-explained-4528df86a120)

- [https://towardsdatascience.com/t-sne-clearly-explained-d84c537f53a](https://towardsdatascience.com/t-sne-clearly-explained-d84c537f53a)

- [https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68](https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68)

- [https://www.geeksforgeeks.org/machine-learning/gaussian-mixture-model/](https://www.geeksforgeeks.org/machine-learning/gaussian-mixture-model/)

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
