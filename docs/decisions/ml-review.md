# Machine learning editorial review

The first six chapters follow the [ML syllabus](../syllabi/ml.md). The two extensions retain their existing status outside that sequence. All nine readings received a substantive revision. The scores below are the author's judgments after rendering. They do not represent independent acceptance or human usability results.

| Reading | Intuition /20 | Visual /20 | Flow /15 | Math /15 | Skim /10 | Example /10 | Code /5 | Judgment /5 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Foundations](../reading/ml-foundations.html) | 18 | 17 | 13 | 14 | 8 | 9 | 5 | 5 | 89 |
| [Validation](../reading/ml-bias-validation.html) | 18 | 17 | 13 | 13 | 9 | 9 | 4 | 5 | 88 |
| [Metrics](../reading/ml-metrics.html) | 18 | 18 | 13 | 13 | 9 | 10 | 5 | 5 | 91 |
| [Neighbors and margins](../reading/ml-generative-neighbors.html) | 18 | 17 | 13 | 14 | 9 | 9 | 4 | 5 | 89 |
| [Ensembles](../reading/ml-trees-ensembles.html) | 19 | 18 | 14 | 14 | 9 | 10 | 5 | 5 | 94 |
| [Unsupervised learning](../reading/ml-unsupervised.html) | 18 | 18 | 13 | 13 | 9 | 9 | 5 | 5 | 90 |
| [Limited supervision and ranking](../reading/ml-advanced-learning.html) | 17 | 16 | 13 | 12 | 8 | 9 | 5 | 5 | 85 |
| [Probabilistic survey](../reading/ml-probabilistic-survey.html) | 17 | 16 | 12 | 14 | 8 | 9 | 4 | 5 | 85 |
| [Evaluation companion](../lessons/03-metrics-ml.md) | 18 | 16 | 14 | 13 | 9 | 10 | 4 | 5 | 89 |

## What survives a fast scroll

**Foundations.** With basic arithmetic, arrays and a reminder that the derivative is a local slope, follow apartment sales to residuals, then see three ways the weight can approach or miss the optimum. A sigmoid plot connects the logit to probability. The original update lacked a stability boundary. New dashed lines distinguish oscillation from monotone decay. Python gave 1.4, 2.36, 1.784 and 2.1296. A rate of 0.6 drove the displayed loss to 29.516. Changing the input to 20 makes the one-step rate 1/400. The switch from sales to spam still asks the reader to transfer the idea of a score between domains.

**Validation.** After learning least squares, compare two sets of predictions with the same expected squared miss. The split diagram holds the number of validation clips fixed and removes every shared camera. Replacing a duplicate camera illustration with the depot counterexample reveals why collecting both behaviors matters. Python found all three cameras shared versus none. The bootstrap control spans means +2 and −4. New question for a reviewer — would two IDs at one junction pass the test? Yes, which explains why the grouping unit may need to be the junction. The three-source example cannot give reliable real-world interval estimates.

**Metrics.** Starting from independent decisions, inspect a ranked prefix and the changing precision and recall denominators. The overlap image shows a lower-confidence prediction winning under stricter matching. The initial draft left the six-alert budget unanswered. The new text distinguishes reranking from lowering a cutoff. Python reproduced stepwise AP 0.756 and the empty queue displayed undefined precision. Reordering the second and third predictions raises AP to 0.867. The later regression and retrieval examples are smaller hand calculations.

**Neighbors and margins.** With conditional probability and logs, trace the Gaussian crossing from 6 to 6.55 metres. Filled circles identify who votes at each k. The support-vector strip then shows a different boundary objective. A duplicated margin explanation was consolidated. Python returned the critical prior 0.168, and changing the prior from 1% to 99% flipped the predicted class. Moving the farthest training point from 4 to 40 leaves the example margin unchanged. Covariance estimation still needs more matrix background than the length example.

**Ensembles.** After learning score thresholds and weighted averages, the six columns show the mistake moving from 0.6 to 0.4. The vote grid distinguishes repairable errors from a shared blind spot. A revision derives the exponential factors from the signed score before solving for the vote. Python and the two-round control agreed on −0.294 at 0.55. With only those thresholds, a new 0.45 must get the same decision as 0.55 in every round. The example deliberately limits the weak learner family and does not benchmark external boosting packages.

**Unsupervised learning.** Starting from variance and distance, see four crops collapse to two coordinates. Two crops then change groups on successive passes despite staying still. The second diagram corrected a gap where the movement of the midpoint had been available only in prose. Python and the control settled at 1.667 and 8.5. Increasing the neighborhood radius to five joins the groups through a bridge. Nonlinear map interpretation is explained qualitatively without fitting either algorithm on a real image collection.

**Limited supervision.** With target types and binary scores, compare three labels spent on A against one each on A, B and C. The gap drawing shows why a correct rank can still incur a loss. A repeated introduction became a night-camera blind spot. The selection program returned A1, B1 and C1 and lifting the cap returned A1, A2 and A3. A broken tracker can bypass the cap, motivating the separate audit. Recommendation and anomaly methods remain survey material.

**Probabilistic survey.** With Gaussian densities and conditional probability, see a widening uncertainty band and two paths contributing to the same observation. The original definitions became alternative questions about a lost truck. Python gave mean 1.213 and standard deviation 0.795 at one second. The control goes from a pinned offset to nearly prior uncertainty. A noisy first reading would widen the band even at zero. The two-road example explains poor mixing without implementing a route sampler. The final policy and topic sections rely on prose for their numeric examples.

**Evaluation companion.** After all six core readings, the edit table shows exact accuracy staying at 75% as character error quadruples. The motion subheading exposes future leakage. The final table shows why two useful proposals impose a recall ceiling. The first mobile layout hid the edit count behind horizontal scrolling. Three columns now expose it directly. Assertions on hand-counted edits verified 6.25% and 25%. A detector miss on the helped plate removes the only gain. Neither OCR nor the detector ran on private imagery.

## Acceptance evidence and open work

- Tests 1, 6 and 8 used hand calculations and execution of every marked Python example. The examples use illustrative data. Probabilistic reasoning and model family comparisons are explanatory, not benchmarks.
- Tests 2 through 5, 7 and 9 were author reviews. Each entry above gives the recovered mechanism, a correction or original gap, a transfer or failure case and a remaining limitation. Reduced views omitted paragraphs, code, controls and answer details. These assessments do not prove beginner comprehension.
- Tests 10 and 11 used offline Chromium at 390 and 1200 CSS pixels with reduced motion. The eight local pages scrolled without document overflow, broken images, failed requests or page errors. Each slider responded to Home and End, and Reset restored its initial output. Rendered figure, control and reduced-page captures informed the revisions. The companion used Pandoc GFM with the reading stylesheet in Chromium, not hosted GitHub. Screen-reader and cross-browser behavior remain unverified.
- Test 12 compared all original HTML IDs and eleven self-check sections against main. The current syllabus, exercise and provenance links remain in place. The integrated course-link, curriculum and Markdown checks are tracked separately. The subsequent independent review corrected the two tree and distance headings, the linearity caption and the sensor scatterplot.
