# Learning paradigms, probability, estimation and linear models

<!-- trainee-navigation -->
[← Previous — Machine Learning course videos and reading](ml.md) · [Next → — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## What would you pay for another ten square metres?

![Three apartments sit on a straight line at area and rent pairs (40, 3), (60, 4), (80, 5). The rent at area 70 is missing.](assets/openings/ml-foundations.svg)

Area is in square metres. Rent is in thousands per month. A fourth listing has no price yet.

<details>
<summary>Check your prediction</summary>

The two observed increases are identical. If the pattern holds between listings, ten extra square metres add half a thousand. Now try pricing a balcony with the same rule. Which assumption just became uncomfortable?

</details>

<details>
<summary>Jump to a concept</summary>

- [The same listings teach different tasks depending on which fields you hide](#five-ways-to-get-a-learning-signal)

- [Linear regression prices each extra square metre at the same rate](#fit-a-line-to-apartment-prices)

- [Gaussian noise leads to squared error. Outliers can dominate it](#what-assumptions-make-a-loss-reasonable)

- [Logistic regression maps a score to a probability](#from-a-numerical-prediction-to-a-class-decision)

- [Changing the units changes the nearest neighbours](#decide-what-a-new-example-is-similar-to)

- [A motion model can use only the frames available at decision time](#carry-the-same-questions-into-tracklet-motion)

</details>

<a name="five-ways-to-get-a-learning-signal"></a>

## The same listings teach different tasks depending on which fields you hide

Your landlord has a model. It says that every extra square metre raises the rent. You have three listings, a tape measure and some doubts.

| Listing | Known | Predict |
| --- | --- | --- |
| Supervised | area, rent | rent on new homes |
| Self-supervised | other fields | a hidden field |
| Unsupervised | area, location | groups |

With a rent attached to each listing, you can compare a prediction with an observed answer. That’s supervised learning. Predict a number and you have regression. Ask whether it exceeds your budget and you have classification. The very same rows support both tasks.

Now hide the rents. Can you find groups of similar apartments? Unsupervised learning looks for structure without a target column. If you deliberately cover a field you already have and reward a model for recovering it, you’ve created a self-supervised task. Next-token prediction and recovering hidden image patches use the same idea.

A few verified rents and many unpriced listings invite semi-supervised learning. A first model might suggest prices for the unlabelled rows. If the labelled homes are all downtown, confident guesses about suburbs can reinforce a bad assumption. Reserve genuinely labelled suburbs to find out.

Finally imagine making bids. Your action changes which outcomes you observe. A reinforcement learner uses rewards to learn a policy. It must sometimes try an unfamiliar action to find out what it pays. A spreadsheet of accepted bids doesn’t tell you what would have happened had you offered less.

| Learning setup | Where the feedback comes from | Example result |
| --- | --- | --- |
| Supervised | Observed targets attached to examples | Estimate a selling price or classify a labelled type of email |
| Unsupervised | Structure in observations without task labels | Identify network sessions worth investigating |
| Self-supervised | Targets derived from the input data itself | Predict a next token from existing text |
| Semi-supervised | A mix of labelled and unlabelled examples | Train a spam classifier with reviewed messages and selected pseudo-labels |
| Reinforcement learning | Rewards from actions and their consequences | Choose movements that help a robot reach a charger |

[Self-supervision and embeddings](dl-self-supervision.md)

### Self-check

A model learns to predict each next token from prefixes in existing text. Where do its targets come from?

- A. The next tokens already present in the text

- B. Rewards after taking actions

- C. Human labels of document topics

- D. Clusters of unrelated documents

<details>
<summary>Show answer and explanation</summary>

**A. The next tokens already present in the text**

The text supplies both prefix and target. That derived prediction task is self-supervised.

</details>

<a name="fit-a-line-to-apartment-prices"></a>

## Linear regression prices each extra square metre at the same rate

Every 20 m² in the opening adds one thousand to the rent. The slope is therefore 1/20 in thousands per square metre. At 40 m² the area term explains two of the three thousand. The other one is the intercept. Call the area a, the slope w and the intercept b. Our model is $\hat y=w\,a+b$.

![The fourth listing falls halfway between the last two rents if you trust the straight line.](assets/worked/ml-foundations-0.svg)

The fourth listing falls halfway between the last two rents if you trust the straight line.

At 70 m² you get 4.5. At zero square metres you still pay a thousand. That second prediction ought to make you nervous about extrapolation.

### Squared error gives the largest residual the most weight

Move to the selling prices in the table below. A line through the first point with slope 18 predicts 1,000, 1,360 and 1,720. The vertical gaps, or residuals, are 0, 40 and 80. Their mean squared error is $\frac{0^2+40^2+80^2}{3}\approx2666.7$. The last home supplies four fifths of the total penalty. Try the two slopes in code.

```python
for slope in [18, 20]:
    gaps = [price - (1000 + slope*(area-50))
            for area, price in [(50,1000), (70,1400), (90,1800)]]
    print(slope, gaps, round(sum(g*g for g in gaps)/3, 1))
```

```text
18 [0, 40, 80] 2666.7
20 [0, 0, 0] 0.0
```

Add floor, neighbourhood and age as columns. You now multiply each feature by its own coefficient, then add the results. In vector notation that is $\hat y=w^\top x+b$. At a least-squares optimum the residual vector is perpendicular to each feature column. QR factorization uses perpendicular columns to turn fitting into a triangular solve. SVD reveals directions barely supported by the data. Identical columns are an extreme case. Only the sum of their weights matters.

### The gradient tells us which way to move the slope

Take a single input 2 with target 4, no intercept and weight 3. Our prediction is 6. Half the squared error has derivative ŷ − y with respect to the prediction. Multiply by the input to get $(\hat y-y)\times2=4$. Subtract a tenth of that and the weight becomes $3-0.1\times4=2.6$. A batch averages contributions from several examples.

### What if the street gets more expensive as homes get bigger?

Add area squared as another column. The curve $\hat y=b+w_1a+w_2a^2$ bends in area while staying linear in its unknown coefficients. Adding more powers can fit the training points almost perfectly and wobble wildly between them. L2 penalizes large squared coefficients. L1 can drive some coefficients to zero. Fit scaling on the training split first so switching from metres to centimetres doesn’t quietly change the penalty.

| Floor area in m² | Observed selling price |
| --- | --- |
| 50 | 1,000 |
| 70 | 1,400 |
| 90 | 1,800 |

![Three apartment sales lie on the blue fitted line. The orange candidate line predicts prices 40 and 80 thousand shekels below the 70 and 90 square metre sales.](assets/ml-apartment-fit.svg)
![The line through the endpoints misses the middle point. A curve using the squared feature passes through all three points.](assets/ml-foundations-toy.svg)

### Self-check

A model is b + w₁x + w₂x². Why can it be fitted by linear least squares?

- A. Its computed columns x and x² enter linearly in the unknown weights

- B. Squaring the feature removes the residuals

- C. Its graph is always a straight line in x

- D. The coefficient w₂ is fixed by the input

<details>
<summary>Show answer and explanation</summary>

**A. Its computed columns x and x² enter linearly in the unknown weights**

Once x² is computed, the coefficients multiply fixed feature columns. The fit is linear in those coefficients even though the prediction curves as x varies.

</details>

<a name="what-assumptions-make-a-loss-reasonable"></a>

## Gaussian noise leads to squared error. Outliers can dominate it

Pick one apartment size. The distribution of rents you see is $P(y\mid x)$, with x standing for the features and y for rent. Turn the question around. Among homes at a particular rent, what sizes occur? That’s $P(x\mid y)$. Bayes’ rule relates the two through the base frequencies of features and targets.

| Residual | 1 | 2 | 10 |
| --- | --- | --- | --- |
| Absolute loss | 1 | 2 | 10 |
| Squared loss | 1 | 4 | 100 |

Suppose independent errors around our line have a Gaussian distribution with constant variance. Multiply the densities assigned to the observed rents. Maximizing this likelihood rewards lines that make the data plausible. Take the negative logarithm. Products become sums, and the part that depends on the line is the sum of squared residuals divided by twice the variance. There’s our loss again.

Laplace errors give absolute residuals instead. If you also place a centred Gaussian prior on the weights, maximizing posterior probability adds a quadratic penalty. Choosing a loss is a claim about the mistakes you expect to see.

[Bias, variance and validation](ml-bias-validation.md)

<a name="from-a-numerical-prediction-to-a-class-decision"></a>

## Logistic regression maps a score to a probability

The estate agent asks a different question. Will a tenant accept? Logistic regression makes log odds, log(p/(1 − p)), linear in the features. Solving for p gives 1/(1 + exp(−z)) where z is the linear score. A score of zero gives even odds. A positive example costs −log p and a negative one costs −log(1 − p). Confident mistakes get expensive quickly.

![A logistic curve crosses one half at score zero and saturates in both tails.](assets/atlas/8-3.svg)

Predicting a probability and deciding when to act are separate steps. If silence on a positive costs nine and a false alert costs one, compare 9p with 1 − p. Given calibrated probabilities and just those costs, act above 0.1. For exclusive categories use a softmax distribution. For independent tags such as furnished and accessible, each can have its own decision.

[Decision boundaries playground](../playgrounds/decision-boundaries.html)

<a name="decide-what-a-new-example-is-similar-to"></a>

## Changing the units changes the nearest neighbours

Instead of fitting a line, borrow rents from the nearest homes. That works only when you can find meaningful neighbours. In a uniform unit square a centred box covering half the observations in expectation has side √0.5. In twenty dimensions it needs side 0.5^(1/20), about 0.966. You’re searching almost the whole range of every feature just to capture half the mass. Extra irrelevant features can make “nearby” surprisingly unhelpful.

| From query | Area gap | Rent gap |
| --- | --- | --- |
| Home A | 1 m² | 50 |
| Home B | 2 m² | 5 |

[Nearest neighbours, probabilistic classifiers and SVMs](ml-generative-neighbors.md)

<a name="carry-the-same-questions-into-tracklet-motion"></a>

## A motion model can use only the frames available at decision time

Replace a listing with a tracklet, a short chain of positions belonging to one apparent object. A vehicle appears at columns 10, 16 and 28 at times 0, 1 and 3 seconds. Both intervals imply six pixels per second. A careless average gives nine pixels per observation. The units tell you the difference.

| Decision at 2 s | 1 s | 2 s | 3 s |
| --- | --- | --- | --- |
| Position | 8 px | 13 px | hidden |

Predicting whether the vehicle moved now depends on camera motion, timestamps and viewpoint. Hold out entire recordings. The landlord’s mistake would be to assume that a rule fitted on this street works in every city. Don’t make it with cameras.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://cs.stanford.edu/people/karpathy/convnetjs/demo/classify2d.html](http://cs.stanford.edu/people/karpathy/convnetjs/demo/classify2d.html)

- [http://cs229.stanford.edu/notes2019fall/cs229-notes1.pdf](http://cs229.stanford.edu/notes2019fall/cs229-notes1.pdf)

- [http://deeplearning.stanford.edu/tutorial/](http://deeplearning.stanford.edu/tutorial/)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-2.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-2.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-3.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-3.pdf)

- [http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-5.pdf](http://www.ai.mit.edu/courses/6.867-f04/lectures/lecture-5.pdf)

- [https://bjlkeng.github.io/posts/probabilistic-interpretation-of-regularization/](https://bjlkeng.github.io/posts/probabilistic-interpretation-of-regularization/)

- [https://cs231n.github.io/classification/](https://cs231n.github.io/classification/)

- [https://cs231n.github.io/linear-classify/](https://cs231n.github.io/linear-classify/)

- [https://cs231n.stanford.edu/slides/2025/lecture_2.pdf](https://cs231n.stanford.edu/slides/2025/lecture_2.pdf)

- [https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent-exercise](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent-exercise)

- [https://developers.google.com/machine-learning/crash-course/linear-regression/quiz](https://developers.google.com/machine-learning/crash-course/linear-regression/quiz)

- [https://developers.google.com/machine-learning/intro-to-ml/what-is-ml](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml)

- [https://drive.google.com/file/d/13_HENQfNwAG1dOlZHsy4De7wJbm9vNYx/view](https://drive.google.com/file/d/13_HENQfNwAG1dOlZHsy4De7wJbm9vNYx/view)

- [https://medium.com/datadriveninvestor/l1-l2-regularization-7f1b4fe948f2](https://medium.com/datadriveninvestor/l1-l2-regularization-7f1b4fe948f2)

- [https://see.stanford.edu/materials/aimlcs229/cs229-notes5.pdf](https://see.stanford.edu/materials/aimlcs229/cs229-notes5.pdf)

- [https://www.cs.cmu.edu/~hn1/documents/machine-learning/notes.pdf](https://www.cs.cmu.edu/~hn1/documents/machine-learning/notes.pdf)

- [https://www.geeksforgeeks.org/machine-learning/curse-of-dimensionality-in-machine-learning/](https://www.geeksforgeeks.org/machine-learning/curse-of-dimensionality-in-machine-learning/)

- [https://www.geeksforgeeks.org/machine-learning/difference-between-supervised-and-unsupervised-learning/](https://www.geeksforgeeks.org/machine-learning/difference-between-supervised-and-unsupervised-learning/)

- [https://www.ibm.com/think/topics/machine-learning-types](https://www.ibm.com/think/topics/machine-learning-types)

</details>

**Try it yourself**

An 80 m² listing actually costs 7 thousand. What is its squared error under the original line?

<details>
<summary>Check my reasoning</summary>

The prediction is 5, the residual is 2 and the squared error is 4 in squared thousands.

</details>

<!-- trainee-navigation -->
[← Previous — Machine Learning course videos and reading](ml.md) · [Next → — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md)
<!-- /trainee-navigation -->
