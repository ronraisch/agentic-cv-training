# PCA, clustering, t-SNE and UMAP

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Can an excellent compression scheme erase the one feature that distinguishes cars from trucks? Start with a folder of unlabeled crops. We will choose one number to store per crop, use that number to form groups, then check whether the groups mean what we hoped.

<details>
<summary>Jump to a concept</summary>

- [A crop can resemble another in shape or in lighting](#structure-depends-on-representation)

- [Principal component analysis rotates the axes to keep the most variance](#principal-component-analysis)

- [K-means moves centers while hierarchical clustering merges groups](#k-means-and-hierarchical-clustering)

- [DBSCAN follows chains of dense neighborhoods](#density-and-graph-methods)

- [t-SNE and UMAP preserve parts of the neighborhood structure](#nonlinear-visualization)

- [Inspect unusual crops before calling them errors](#outliers-and-practical-interpretation)

</details>

<a name="structure-depends-on-representation"></a>

## A crop can resemble another in shape or in lighting

Unsupervised methods optimize a structure criterion without direct class supervision. A cluster is not automatically a semantic category. Feature scaling, distance, density and acquisition artifacts all change the discovered structure. Inspect examples and stability before assigning meaning. Keep data used for exploratory visualization distinct from a claim of predictive performance.

<a name="principal-component-analysis"></a>

## Principal component analysis rotates the axes to keep the most variance

### Which direction captures the variation?

Plot width and height for a group of rectangular image crops. If wide crops also tend to be tall, the dots look like a tilted cloud. You could store width alone as a one-number summary. Another choice is to store each crop's position along the cloud's long axis, so both measurements contribute to that one number.

PCA finds that axis from the data. First subtract the average crop size so the cloud is centered. Then imagine rotating a ruler through the center. Project each point onto the ruler and measure how spread out the marks are. The direction with the most spread is the first principal component. The next component is perpendicular and captures the most remaining variation.

A crop that is unusually wide for its height may stand out mainly in the second component. If you keep only the first, that signal can disappear. Decide what a useful projection must preserve and check examples before using it for anomaly detection. The input units matter too. A measurement with a much larger numeric scale can dominate the spread unless you account for that scale.

Center a training feature matrix, then compute its singular value decomposition. Principal directions are orthogonal directions of maximal variance; projecting onto the leading directions minimizes squared reconstruction error among linear projections of the same rank. Explained variance describes representation variance, not class information. A low-variance direction can be essential to classification and a high-variance direction can be illumination or sensor identity.

Standardization changes the optimization from raw units to scaled units. Whitening additionally rescales principal coordinates and can amplify low-variance noise. Select dimensionality with a stated objective and evaluate downstream consequences. Fit the mean, scaling and PCA only on the training portion of a predictive pipeline. A reconstruction check and a plot of variance versus dimension reveal different aspects of the approximation.

### Which variation would the first component keep?

Suppose you measure average brightness and aspect ratio on image crops. There are bright and dark captures of both cars and trucks. Brightness changes strongly across captures, while aspect ratio varies less but helps distinguish the vehicle types. If the variation in brightness dominates the representation, the first principal component can mostly describe lighting. Keeping only that component can discard useful shape information.

Before looking at the numbers, make a bet. If we standardize each feature by dividing its centered values by its own standard deviation, will the first component have to pick shape?

### Keep 90% of the variance and lose every shape distinction

Use centered brightness values −3 and 3 and centered shape measurements −1 and 1. Take every combination once. Brightness has mean square 9, shape has mean square 1, and their products average to zero. Project a crop (x, y) onto a unit direction (a, b) by computing ax + by. Square and average. The middle term 2abxy averages to zero, leaving projected variance 9a² + b² = 1 + 8a² because a² + b² = 1. The maximum occurs at |a| = 1.

![Projection along brightness leaves the two shapes at each lighting level on the same coordinate.](assets/ml-unsupervised-experiment.svg)

The vertical segments show reconstruction errors. Reconstructing from brightness alone puts every shape at zero, so each crop loses exactly one unit of squared distance. If shape encoded class, the compressed pairs are now indistinguishable. Standardize both features and each variance becomes 1. The projected variance becomes a² + b² = 1 in every direction. Scaling removes the preference for brightness but leaves a tie, so shape can still disappear.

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

## K-means moves centers while hierarchical clustering merges groups

### Which crop switches groups on the second pass?

Now retain one coordinate for five crops, with values 0, 2, 3, 8 and 9. Pick two initial centers 0 and 3. Every point chooses the closer center. The boundary lies halfway between, at 1.5. Only 0 chooses the first center, so it stays at 0. The other center moves to (2 + 3 + 8 + 9)/4 = 5.5.

![Four rows show boundaries moving from 1.5 to 2.75, 3.83 and 5.08.](assets/ml-unsupervised-evidence.svg)

Triangles mark centers, vertical lines their midpoints. Read down from crop 2, then crop 3. Both start on the right. They switch on different passes because reassigning 2 changes both means.

The new midpoint is 2.75. The crop at 2 crosses into the left group without moving at all. The centers become 1 and 20/3. This shifts the boundary past 3 as well, and the next update gives 5/3 and 8.5. No crop changes sides after that.

Centers 0, 5.5 · boundary 2.75 · groups [0, 2] and [3, 8, 9]

```python
from statistics import mean

xs = [0, 2, 3, 8, 9]
a, b = 0, 3
for _ in range(4):
    mid = (a+b)/2
    left = [x for x in xs if x <= mid]
    right = [x for x in xs if x > mid]
    assert left and right
    a, b = mean(left), mean(right)
    print(round(a, 3), round(b, 3))
assert (a, b) == (5/3, 8.5)
```

The last two printed pairs both read 1.667 and 8.5. Each update minimizes the sum of squared distances within a group. Differentiate the sum of (x − c)² over the assigned points with respect to center c. Setting 2Σ(c − x) to zero gives c = Σx / n, their mean. Empty groups have no mean. This tiny example stops if one occurs. A practical implementation can reseed that center and record the restart.

K-means alternates assignment to the nearest center and center updates to cluster means, reducing within-cluster squared Euclidean distance. Initialization and K matter; multiple restarts help with local solutions. It prefers compact roughly isotropic groups and requires a convention for empty clusters. A small objective does not establish that the clusters match useful classes.

Agglomerative hierarchical clustering repeatedly merges groups using a linkage criterion. Try merging (2, 3) with (8, 9). Single linkage uses the nearest pair, 3 and 8, for distance 5. Complete linkage uses the farthest, 2 and 9, for distance 7. A cutoff of 6 accepts only the first of those two merges. Single linkage can chain through bridges; complete linkage prefers compact groups; average linkage averages cross-group distances. A dendrogram shows a hierarchy, but cutting it at one distance is a modeling decision. Computational and memory costs can grow quadratically, so a demonstration on a small sample may not scale to millions of proposals.

<a name="density-and-graph-methods"></a>

## DBSCAN follows chains of dense neighborhoods

What if the number of groups is unknown? DBSCAN connects samples through dense neighborhoods and can leave isolated points unassigned. A graph method represents each sample as a node and links similar neighbors. Spectral clustering uses that graph to find groups. Try changing the distance scale before interpreting a cluster as a new object class.

Try those five positions again with DBSCAN, the density-based spatial clustering of applications with noise algorithm. Count the point itself and require two points within radius 1, inclusive. The pairs (2, 3) and (8, 9) qualify, while 0 is noise. Increase the radius to 2 and 0 joins the first pair. At 5, a single bridge from 3 to 8 joins both groups. A chain of locally valid links can span the entire scene.

Spectral clustering gives an alternative when you can score affinity between pairs. Imagine labeling graph nodes with numbers that change very little across strong links. A constant solves this trivially. The graph Laplacian, the degree matrix minus the symmetric affinity matrix, lets us find the next smooth directions through its low eigenvalues. Cluster those coordinates instead of the original measurements. If the links mostly connect crops from one sensor, the result may simply reproduce sensor identity.

<a name="nonlinear-visualization"></a>

## t-SNE and UMAP preserve parts of the neighborhood structure

t-SNE emphasizes local neighbor relationships by matching probability distributions in high and low dimensions. Perplexity, learning rate, initialization and sample density affect its map. Visual cluster area is not population size or original variance, and distances between separated groups are not a calibrated semantic distance. Repeat with several settings before interpreting an apparent island.

UMAP constructs a weighted neighborhood graph and optimizes a low-dimensional representation. Neighbor count and minimum distance change the local/global appearance. It can provide useful projections and transformations, but a clean picture remains a model output. Validate meaningful neighborhood structure in the original representation and with actual examples. Do not use a visually separated t-SNE figure as evidence that a classifier will generalize to new sensors.

<a name="start-with-a-case"></a>

## Two clusters, two possible explanations

An embedding plot separates a dataset into two attractive islands. Looking at the images reveals that one island is bright and the other dark; both contain cars and trucks. The grouping is real, but it may not reflect the distinction we wanted.

![The same eight points split by brightness on the left. Each island contains both cars and trucks on the right.](assets/ml-unsupervised-toy.svg)

Unsupervised methods organize the representation and relationships we give them. PCA favours high-variance directions, while clustering and nonlinear visualizations impose other criteria. Colouring the same plot by class, sensor and collection time can reveal which structure each method has captured.

That makes representation, scaling and distance part of the explanation, rather than details to choose after seeing the plot.

<a name="outliers-and-practical-interpretation"></a>

## Inspect unusual crops before calling them errors

An anomaly is unusual relative to a reference distribution, not necessarily an error or threat. Density models, one-class methods and reconstruction residuals reveal different notions of unusualness. A new legitimate sensor can look anomalous while an adversarially plausible failure appears normal. In the proposal-retrieval workflow, show nearest examples for each discovered group, audit noise points and record the sampling design. Ask your agent for a plausible alternative explanation for each cluster, then test it on metadata and held-out inputs.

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

<!-- trainee-navigation -->
[← Previous — Trees, forests, AdaBoost, gradient boosting and model combination](ml-trees-ensembles.md) · [Next → — Evaluation and classical ML](../lessons/03-metrics-ml.md)
<!-- /trainee-navigation -->
