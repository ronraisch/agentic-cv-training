# Evaluation and classical ML

<!-- trainee-navigation -->
[← Previous — PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.md) · [Next → — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md)
<!-- /trainee-navigation -->

[ML syllabus](../syllabi/ml.md) · [Evaluation and ML](../../labs/research/03-evaluation-ml.md)

Your plate reader now returns more correct strings on the crops it can rectify.
Should the team ship the change? Try scoring the four invented cases below before
reading the answer. This companion is optional if you can already demonstrate the reasoning.

## Freeze the evaluation before comparing the readers

Start with the decision you want to change. A gate may require an exact plate to open.
A reviewer correcting text may care more about the number of character edits. Pick the
primary metric and a baseline before changing the system. Decide what one independent
example means. Several crops from a car, overlapping satellite tiles and photographs from
one flight can all share information across a random row split.

Use [grouped splits](../reading/ml-bias-validation.md#split-by-the-actual-independence-unit).
Fit preprocessing on training data, choose hyperparameters and thresholds on validation
data, then freeze the decision and measure it on the locked test set. Save the split and
data hashes alongside the model versions so a teammate can reconstruct the comparison.

## Paired license-plate recognition evaluation

### Exact matches stay flat while character errors quadruple

Keep the detector, recognizer and text normalization fixed. Compare a path that reads
each crop directly with a path that tries Hough rectification first. Our example uses
uppercase letters and digits as supplied. Both paths see the same four plate regions.

| Plate | Direct → new | Character edits |
|---|---|---|
| AB12 | AB72 → AB12 | 1 → 0 |
| CD34 | CD34 → CD34 | 0 → 0 |
| EF56 | EF56 → EF56 | 0 → 0 |
| GH78 | GH78 → empty | 0 → 4 |

![Three exact matches in each run. Fixing one character and losing a four-character plate changes the total from one edit to four.](../reading/assets/plate-errors.svg)

On AB12 the angled 1 becomes legible. CD34 reads correctly either way.
For EF56 there are no usable lines, so the system reads the original crop.
On GH78 a returned warp cuts off the text.

The first two cases make the new path look better. Include the fallback and failed read
and both paths get **three exact matches out of four**. Yet the direct reader needs one
character edit and the new reader needs four. An empty prediction costs one deletion per
reference character.

**Character error rate (CER)** adds the minimum numbers of insertions, deletions and
substitutions and divides by the total reference length. Here it rises from 1/16 = 6.25%
to 4/16 = 25%. Giving each plate equal weight in a mean of individual rates would change
the question for unequal lengths. In this example an empty reference is a data error to
audit before comparison. An empty prediction stays in the score.

Try a one-character plate and a nine-character plate. Only the short plate is wrong,
with one substitution. Averaging the two rates gives (100% + 0%)/2 = 50%. Pool all
ten characters and CER is 10%. Decide which denominator matches the work you count.

```python
# Four hand-checked edit distances for each path, in table order.
truth = ["AB12", "CD34", "EF56", "GH78"]
direct = [1, 0, 0, 0]
changed = [0, 0, 0, 4]

def evaluate(edits):
    assert len(edits) == len(truth) and all(truth)
    return edits.count(0) / len(truth), sum(edits) / sum(map(len, truth))

assert evaluate(direct) == (.75, .0625)
assert evaluate(changed) == (.75, .25)
```

Three of the four cases returned a warp. Only two produced correct text from that warp.
Record warp coverage, fallback and failure separately, along with latency. Inspect the
helped and harmed examples by angle, size and lighting. If you add a fallback for empty
reads, test it on fresh examples. These four cases just influenced the design.

Supplied regions of interest (ROIs) isolate the recognizer. For the end-to-end result,
include detector misses too. If the detector missed AB12, the new path would never get
its chance to fix it. Resample independent vehicles, videos or flight groups together
with both paths' results when estimating uncertainty. Four cases illustrate the
calculation and support no population-level claim.

## Motion from tracklets

### Using the last frame changes a decision made at second two

A **tracklet** is a time-ordered fragment of observations that a tracker links to one
apparent object. At times 0, 1, 2 and 3 seconds a tracked center has horizontal positions
100, 101, 101 and 131 pixels. At second two the average signed velocity so far is
(101 − 100)/2 = 0.5 pixels per second. Using the completed sequence gives about 10.3.
A rule that declares motion above 5 would reverse its answer.

For an online decision at second two, even the eventual duration of the track leaks
future information. A retrospective report can use the full track if that is its
contract. Check timestamps and missing frames, identity switches and fragmentation
before summarizing speed, direction changes, stops or stability. A panning camera can
move the image of a stationary car. Converting pixels to metres requires calibration
and appropriate geometry.

Start with a speed rule or a majority baseline. Try a small model such as XGBoost.
[Boosting](../reading/ml-trees-ensembles.md#boosting) adds learners in sequence.
Bootstrapping resamples observations. Limit the configurations, inspect where the
winner failed and save feature order and missing-value rules. Reload the selected
artifact in a fresh process and pass an unseen sequence through the actual feature
code. Compare its score with the selected estimator's score. A search log cannot
tell you which model the service loaded.

## Detection rescoring

### A duplicate costs a review slot and an absent box caps recall

A frozen detector sees three real vehicles. It proposes two boxes for the same truck,
one car box and no box for the third vehicle. Assume all three proposals pass the
class and overlap rule for the vehicle they cover.

| Review budget | Original order | After rescoring |
|---|---|---|
| First box | Truck | Truck |
| First two | Truck and duplicate | Truck and car |
| All three | Two distinct vehicles | Two distinct vehicles |

Before looking at the totals, mark each proposal as a hit (1) or a miss (0). The
original queue reads 1, 0, 1. After rescoring it reads 1, 1, 0. In both queues the
duplicate gets zero even if it overlaps the truck perfectly.

With two reviews, precision rises from 1/2 to 2/2 and recall from 1/3 to 2/3.
The best possible recall is still 2/3. No ranking can bring back an absent proposal.
Use independent annotations and match each object at most once, in the order being
evaluated. State class mapping, box format and intersection over union (IoU), the
overlap area divided by the union area. Keep the detector frozen. Train on predictions
from groups excluded from fitting that detector or use out-of-fold predictions. Reserve
a separate test of the combined system.

Try the raw score, a simple size rule and a learned score with and without metadata.
A ten-pixel width at a ground sample distance (GSD) of 0.3 metres per pixel suggests a
three-metre span under suitable geometry. An axis-aligned box around a rotated car
can span more than the car's width. Clipping, partial views and bad metadata can
invalidate that estimate. Record sensor, class, geometry, image quality, units, angle
convention and missing values. Test viewing-angle effects on new scenes and sensors
before drawing conclusions about vertical imagery.

### Check which claim the evidence supports

Compare [precision and recall](../reading/ml-metrics.md) with counts, confusion tables,
slices and a stated policy for absent classes and zero denominators. Rare classes can
disappear inside a high accuracy score. A better ordering, the best operating
threshold under a review budget and a calibrated probability are distinct claims.
For calibration, compare predicted probabilities with observed frequencies and
report a suitable scoring rule. Improved precision–recall or a lower Brier score
alone cannot establish better calibration.

If a [linear or logistic model](../reading/ml-foundations.md) wins, check whether
correlated features make its coefficients unstable. They do not establish causality.
Scaling affects optimization, regularization and distances used by
[neighbors and support vector machines](../reading/ml-generative-neighbors.md).
An equivalent rescaling of an unregularized full-rank least-squares design can
leave predictions unchanged. Compare these assumptions with a tree's threshold splits.
Use [PCA and clustering](../reading/ml-unsupervised.md) to investigate structure.
Full expectation–maximization, spectral clustering and visualization algorithm exercises
are optional. Even perfect separation in a tiny high-dimensional sample still needs
testing on independent groups.

<!-- trainee-navigation -->
[← Previous — PCA, clustering, t-SNE and UMAP](../reading/ml-unsupervised.md) · [Next → — Evaluate a change and train two small classical models](../../labs/research/03-evaluation-ml.md)
<!-- /trainee-navigation -->
