# Learning paradigms, probability, estimation and linear models

<!-- trainee-navigation -->
[← Previous — Machine Learning course videos and reading](ml.md) · [Next → — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A flat of 80 m² just sold for ₪1.4 million. A line that matched every sale in our training set predicted ₪1.6 million. How could a simpler rule have beaten it? Follow a tiny set of sales from the source of the answers through a fitted line, one update at a time. Then try the same reasoning when the answer is a class.

Train on past sales with the prices attached and you have a supervised learning problem. Remove the prices and you can still ask which apartments look alike. The available evidence determines what we can learn.

<details>
<summary>Jump to a concept</summary>

- [Where does the model get an answer to learn from?](#five-ways-to-get-a-learning-signal)

- [Fit a line to apartment prices](#fit-a-line-to-apartment-prices)

- [A noise model explains why least squares punishes large errors](#what-assumptions-make-a-loss-reasonable)

- [Logistic regression turns a linear score into a probability](#from-a-numerical-prediction-to-a-class-decision)

- [Decide what a new example is similar to](#decide-what-a-new-example-is-similar-to)

- [Carry the same questions into tracklet motion](#carry-the-same-questions-into-tracklet-motion)

</details>

<a name="five-ways-to-get-a-learning-signal"></a>

## Where does the model get an answer to learn from?

### Supervised learning uses answers from past examples

In the apartment dataset, each row has **features** such as size and location and a **target** such as the observed selling price. The features are what the model will receive at prediction time. The target tells it what prediction would have matched the historical outcome. During training it sees both. When it predicts for an apartment that has yet to sell, it sees only the features.

Predicting a price is **regression** because the target is numerical. Predicting whether an email is spam is **classification** because the target is a category. For supervised spam classification, the training rows contain examples already marked as spam or legitimate. In both tasks the labels can come from ordinary records or from people reviewing examples.

### Unsupervised learning looks for structure without those answers

Imagine collecting network logs with fields such as request count, the number of destinations contacted and bytes transferred. You have a month of traffic, with no label saying which sessions were attacks. You could model what a typical session looks like and flag sessions that differ sharply. A host that usually connects to three destinations and suddenly contacts a thousand might be worth investigating.

The model has learned which patterns are unusual in the data it saw. An unusual session could be a security incident, a legitimate backup job or a change in how logs are collected. A reviewer can investigate flagged sessions and provide labels for a later supervised model. The same distinction applies to email. Grouping messages by recurring patterns without spam labels is unsupervised. Learning to predict spam from manually marked messages is supervised.

### Self-supervised learning makes its targets from the data

Consider the sentence “The package arrived at the door.” A system can hide the last word and use the hidden word as a target. Nobody had to label the sentence. The original text supplied both the input and the answer.

Many large language models (LLMs) use a related task at scale. Given a prefix, they predict the next **token**, which can be a word, part of a word or punctuation. Each token in an existing text can supply another training target. Predicting these continuations gives the model a reason to learn patterns in language. A next-token model can later be used for tasks that look quite different from its pretraining objective.

The same idea works for images. A system could hide part of an image and learn to recover information about that patch. Both the task and its target come from the image. The aim is often to learn a useful representation that another model can reuse. The vision version is developed further in the self-supervision chapter. [Self-supervision and embeddings](dl-self-supervision.md)

### Semi-supervised learning combines a few labels with many unlabelled examples

Suppose a reviewer labels 500 emails, and you have 50,000 more emails without labels. A simple approach trains a classifier on the reviewed emails. It predicts labels for the rest, then uses some of the high-confidence predictions as additional training examples. These predicted targets are called **pseudo-labels**.

The extra messages can help the classifier learn what varies across ordinary email. Their pseudo-labels can also carry its original mistakes. If the first model is confidently wrong about legitimate bulk mail, adding those predictions to training can reinforce that error. Keep independently reviewed examples for evaluation.

### Reinforcement learning uses feedback from actions

Imagine a robot learning to reach a charging station. At each step it observes its surroundings and chooses a movement. Reaching the station earns a reward. Moving in a circle or getting stuck gives less useful feedback. The robot can learn a **policy**, a rule for choosing an action given its observations.

A record of apartment sales tells us the price for each past example. In the robot example, a reward can arrive several actions after the decision that helped earn it. The learner has to figure out which choices contributed to the outcome, and its choices affect what it observes next. That feedback loop is what makes the setup different.

| Learning setup | Where the feedback comes from | Example result |
| --- | --- | --- |
| Supervised | Observed targets attached to examples | Estimate a selling price or classify a labelled type of email |
| Unsupervised | Structure in observations without task labels | Identify network sessions worth investigating |
| Self-supervised | Targets derived from the input data itself | Predict a next token from existing text |
| Semi-supervised | A mix of labelled and unlabelled examples | Train a spam classifier with reviewed messages and selected pseudo-labels |
| Reinforcement learning | Rewards from actions and their consequences | Choose movements that help a robot reach a charger |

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

## Fit a line to apartment prices

Return to the supervised example. Start with a deliberately small dataset where floor area is the only feature. Prices in this example are in thousands of shekels.

| Floor area in m² | Observed selling price |
| --- | --- |
| 50 | 1,000 |
| 70 | 1,400 |
| 90 | 1,800 |

On a plot, area goes along the horizontal axis and price up the vertical axis. Here every increase of 20 m² goes with an increase of 400 in price. A line with slope 20 and intercept zero goes through all three points. For an apartment of 80 m², that line predicts 1,600, or ₪1.6 million.

The line is the model. Its formula is $`\hat y=w\,a+b`$. Here *a* is floor area and the left-hand side is the predicted price. The slope `w` tells us how much the prediction changes for one additional square metre. The intercept `b` sets the height of the line at zero area. Real sales rarely line up perfectly. **Fitting** means using the training data to choose the slope and intercept according to a specified rule.

Try a candidate line with `w = 18` and `b = 100`. It predicts 1,000, 1,360 and 1,720 on the three rows. Define the residual as observed minus predicted. The residuals are 0, 40 and 80. Their mean squared value is $`\frac{0^2+40^2+80^2}{3}\approx2666.7`$ in squared price units. Squaring prevents positive and negative residuals from cancelling and makes a large miss contribute more heavily. A mean absolute error would instead average 0, 40 and 80 directly in price units.

![Three apartment sales lie on the blue fitted line. The orange candidate line predicts prices 40 and 80 thousand shekels below the 70 and 90 square metre sales.](assets/ml-apartment-fit.svg)

**Least squares** chooses the line with the smallest sum of squared residuals. In these toy rows the line with slope 20 and intercept zero gives zero training error. That is a statement about these three rows. To learn how useful it is for future sales, evaluate it on sales kept out of the fit. A future-month split may make more sense than mixing dates randomly if the system will price future transactions.

Start the comparison with a baseline you can calculate without any fitted slope. The average price of these training sales is 1,400, so a constant predictor would give that number for every apartment. It is right at 70 m² and misses the other two prices by 400 in opposite directions. On our opening sale the average wins by ₪200,000. Does that settle it? A second 80 m² sale at ₪1.8 million would reverse the verdict for that sale. One lucky hit tells us little about future errors. On real data, compare the constant and line on the same held-out sales. A more elaborate model earns its place when it improves the decisions you care about on examples it has not seen.

### More features give the model more information

Two apartments of equal size can sell for different prices because of location or condition. A model with several features gives each numerical feature a weight. For example, it could use area and an indicator for whether the building has a lift. The indicator is 1 when a lift is present and 0 otherwise, so its weight adds a fixed amount to the prediction in this particular model.

In vector notation the same model is $`\hat y=w^\top x+b`$. Each position in `x` holds a feature, and the corresponding position in `w` tells the model how much to weight it. For a dataset, a matrix `X` places examples in rows and features in columns. If two columns measure almost the same thing, many combinations of weights can make similar predictions. This is why individual coefficients can be unstable even when prediction is reasonably stable. Interpret an estimated association with due regard for which features the data includes.

### How an optimizer changes the line

A **loss** puts a number on a miss. To reduce it, try nudging just one weight. How much does the loss change per unit of that nudge? As the nudge shrinks toward zero, that ratio gives the derivative. A **gradient** tells us the local direction in which the loss increases. Gradient descent moves in the opposite direction, scaled by a learning rate.

For a one-weight example, predict `w × 2` when the target is 4. With `w = 3` the prediction is 6. Define the loss as half the squared error. Increase w by 0.01. The loss becomes 2.02²/2 = 2.0402. Divide the change by 0.01 to get 4.02. For a nudge h, expanding (2 + 2h)²/2 gives 2 + 4h + 2h². The ratio 4 + 2h approaches 4. Equivalently, multiply the prediction error by the input. The derivative with respect to w is $`(\hat y-y)\times2=4`$. At learning rate 0.1 the update is $`3-0.1\times4=2.6`$. The new prediction is 5.2, with loss 0.72 instead of 2. The gradient and learning rate both matter. A sufficiently large step can cross the minimum and increase the loss.

### Crossing the minimum can still shrink the error

Subtract the best weight, 2, from the current weight and call this gap d. The loss becomes 2d² and the gradient becomes 4d. A step of size η therefore leaves **next gap = (1 − 4η)d**. A negative multiplier flips the side. Only its magnitude decides whether we get closer.

![All three runs start at +1. One decays, one oscillates while shrinking and one keeps bouncing.](assets/ml-foundations-experiment.svg)

Read steps 0 through 4 from left to right. At 0.1 (solid) and 0.4 (long dashes) the gap shrinks by the same factor of 0.6 in magnitude. At 0.5 (short dashes) the gap jumps between +1 and −1 forever.

η = 0.10 · gaps 1, 0.6, 0.36, 0.216, 0.1296

```python
w = 3.0
for _ in range(4):
    gradient = (2*w - 4) * 2
    w -= .4 * gradient
    print(round(w, 4))
assert round(w, 4) == 2.1296
```

The weights are 1.4, 2.36, 1.784 and 2.1296. Set η to 0.25 and the line lands exactly on the answer in one step. Would that work after changing the input from 2 to 20? The gradient now changes by 400 for each unit of weight. The one-step rate becomes 1/400. This is one reason to revisit feature scaling when a familiar learning rate fails.

**Watch the sign.** Our residual was observed minus predicted. At a target of 4 and prediction of 6 it is −2. The derivative of half the squared loss with respect to the prediction is the opposite, +2. Raising the prediction makes the loss worse. Multiplying by the input 2 gives the weight gradient +4, so the update must decrease the weight.

For squared loss on many rows, the gradient with respect to the weights is proportional to `Xᵀ(Xw − y)`, taking the intercept into account separately or through a constant feature. Each residual contributes according to the features of its row. For ordinary least squares, a numerical solver based on QR or SVD is often more direct. Those solvers can handle difficult feature matrices more reliably than explicitly inverting `XᵀX`.

### A curved fit can still be linear in its weights

Now imagine observations where larger apartments command a rising price per additional square metre. A straight line uses a constant slope, so it may miss that bend. Add a feature computed from floor area squared and the model becomes $`\hat y=b+w_1a+w_2a^2`$.

For a tiny numerical illustration, use values of x equal to 0, 1 and 2 and targets 1, 3 and 9. The figure compares a straight line with the curve `1 + 2x²`. The curve fits because the feature x² changes nonlinearly with x. Once the feature is computed, the fit still chooses coefficients that multiply fixed columns. That is the sense in which the model is linear in its parameters.

![The line through the endpoints misses the middle point. A curve using the squared feature passes through all three points.](assets/ml-foundations-toy.svg)

The same trick works with x³ or interactions between features. It gives the model more flexibility, including more ways to follow accidental patterns in training data. High-degree curves can also behave surprisingly far outside the observed range. Check that the feature computation and any normalization are fitted using only the training portion of each split.

Scale matters for interpretation as well as fitting. If area is measured in tens of square metres, the coefficient of that feature changes even though the prediction can stay the same. For the same reason, the raw magnitude of a coefficient does not directly tell you which feature matters most. The feature definition, its units and the range it takes in the data belong alongside the estimated weight.

### Why penalize large weights?

When many features compete to explain a small dataset, fitting the training rows closely may require weights that are sensitive to tiny changes in the data. A **regularizer** adds a penalty to the training objective. **Ridge** adds a term proportional to the sum of squared weights. It tends to shrink them. **Lasso** adds a term proportional to the sum of absolute weights. Under suitable conditions some coefficients become exactly zero.

The weights and intercept are **parameters** learned by fitting. The penalty strength is a **hyperparameter** chosen as part of model selection. The intercept is often left out of the penalty. Feature units matter because changing a feature's scale changes the weight needed for the same prediction. This is one reason scaling belongs inside the fitted preprocessing pipeline.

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

## A noise model explains why least squares punishes large errors

The sale price for two apparently similar apartments can differ because of details the features do not capture. A **random variable** assigns a number to each possible outcome, like the price of the next sale. Its distribution tells us how likely different ranges are. Here we can describe a distribution of prices `y` given features `x`, written $`P(y\mid x)`$. The reverse expression $`P(x\mid y)`$ asks a different question, such as what sizes are common among apartments sold at a given price.

Try reading the bar as “among”. Of ten sales, four are large and five expensive. Two are both. The share expensive among large is 2/4. Reverse the question and you get 2/5.

Now keep area fixed. If prices 40 above and 40 below the mean are equally likely and the only possibilities, the average squared distance from the mean is 1,600. That is the **variance**. Its square root, the standard deviation σ, is 40 in our original units.

For a smoother model, imagine a bell-shaped curve centred on each prediction, with the same σ for every sale. This is Gaussian noise. Area under the curve over a price interval gives its probability. Height gives density. To compare candidate lines, hold the observed prices fixed and compare their joint density under each line. This function of the weights is the **likelihood**.

Read exp(t) as e raised to t, where e ≈ 2.718. The natural logarithm ln asks which exponent gives a number. For example exp(0) = 1 and ln(1) = 0. Multiplying powers adds their exponents, so ln(ab) = ln(a) + ln(b) for positive a and b.

Write rᵢ for the observed price minus the prediction on sale i. With standard deviation σ, each Gaussian density contributes a factor proportional to exp(−rᵢ²/(2σ²)). Independence lets us multiply those factors. Taking ln turns the product into a sum. Negating that sum makes the most likely line the one with the smallest loss. All terms constant in the weights go into C.

```math
-\ln L(w)=C+\frac{1}{2\sigma^2}\sum_i r_i^2
```

For the trial line above the squared residuals sum to 8,000. At σ = 40 this adds 2.5 to C, while the perfect line adds zero. A value twice as far from the line adds four times as much. If sales have different known noise levels, each term gets its own denominator. Noisy observations then have less influence.

**Maximum likelihood estimation (MLE)** picks the weights with highest likelihood. But suppose we had two candidate lines, A and B, and before seeing the sales we gave A four times the probability of B. These starting probabilities form our **prior**. The data are twice as likely under B. Which line wins?

MLE picks B. Bayes’ rule multiplies each prior by its likelihood and divides by the sum of those products. The updated probabilities, or **posterior**, are in the ratio 4 × 1 to 1 × 2, so A gets 2/3. **Maximum a posteriori estimation** (MAP) picks A. Keeping only this winner loses the uncertainty about B.

For continuous weights, MAP maximizes posterior density. That amounts to maximizing `log likelihood + log prior`. Independent zero-centred Gaussian priors give the squared-weight penalty of ridge (L2). With Laplace priors the negative log density grows with absolute distance from zero, giving lasso (L1).

Imagine collecting many independent datasets from the same population and fitting a slope to each. If the mean of those fitted slopes equals the true slope, the estimator is statistically unbiased for that quantity. The slopes can still vary a lot. A penalty can introduce some bias while reducing variance enough to improve mean squared error. Dataset bias is a separate question about what examples and labels were collected. [Bias, variance and validation](ml-bias-validation.md)

<a name="from-a-numerical-prediction-to-a-class-decision"></a>

## Logistic regression turns a linear score into a probability

For spam filtering, a useful output is the chance that a message belongs to the spam class. Start with a linear score formed from features such as link count and sender history. Map that score through a **sigmoid**, a function that turns any real-valued score into a number between 0 and 1. A score of zero gives 0.5. Larger scores move the output toward 1, and smaller ones move it toward 0.

![The sigmoid rises rapidly through 0.5 at score zero, flattening near zero and one.](assets/ml-foundations-evidence.svg)

A two-unit change from 0 to 2 moves the probability from 0.50 to about 0.88. The same change from 2 to 4 only reaches about 0.98. Equal score increments have different probability effects.

```math
p=\frac{1}{1+e^{-z}}\qquad \ell=-y\ln p-(1-y)\ln(1-p)
```

Here z is the linear score, p the predicted spam probability and y the recorded label. A spam message has y = 1, so only −ln p remains. A legitimate message leaves −ln(1 − p). If the model gives spam probability 0.9, those losses are about 0.105 and 2.303 respectively. The two terms let one expression select the probability of the observed answer.

This is binary **logistic regression**. With observed labels of 0 or 1, the negative log likelihood is binary cross entropy. It assigns a much larger loss when a model confidently gives the actual class a very small probability. Implementations typically work from the raw score, or **logit**, for numerical stability.

Training the score and choosing how to act on it are separate decisions. A mailbox might quarantine messages only above a high threshold because incorrectly blocking an important message is expensive. Choose the threshold using validation data and evaluate the final choice on held-out data. If the application interprets a score as a probability, check calibration independently. A strong ranking or large margin alone does not establish that an output of 0.8 corresponds to an 80% observed frequency.

When exactly one of several classes applies, a softmax can turn their scores into a distribution and multiclass cross entropy can train the model. When several labels can apply to one input, independent sigmoid outputs can represent them separately. A video clip, for example, can show both a road and an outdoor scene. Treating those as mutually exclusive classes would encode the wrong task.

Train a small classifier and compare which boundaries different features let it learn. [Decision boundaries playground](../playgrounds/decision-boundaries.html)

## Decide what a new example is similar to

Fitting a line is one way to use past sales. Another is to keep the records and predict from nearby apartments. You could choose the three sales most similar in size and location and average their prices. That is an instance-based approach such as K-nearest neighbours. A model-based approach such as linear regression instead stores fitted parameters summarizing the observations. The two approaches use the same supervision, with different representations of what they learned.

Similarity gets harder to define as features accumulate. With a fixed number of examples in a high-dimensional space, observations can be sparse. Irrelevant columns can dominate distances, and features with large numerical scales can outweigh smaller ones. Scaling, meaningful domain features, regularization, more representative observations and learned embeddings are different ways to address parts of the problem. If you use labels to select features, make that selection inside the training folds. Selecting on the full dataset leaks information even if the final fit uses only training rows. [Nearest neighbours, probabilistic classifiers and SVMs](ml-generative-neighbors.md)

## Carry the same questions into tracklet motion

A **tracklet** is a short, time-ordered fragment of observations that a tracker has linked to one apparent object. For example, five boxes around the same car in five frames form one tracklet. Each observation can include a timestamp and box geometry. Gaps or tracking errors can split one car into several tracklets or join observations from different cars. You might turn those observations into features such as average speed and change in direction, then train a model to distinguish moving and stationary objects. The target should match the decision you want to make. If you need to decide after five frames, features computed from later frames are unavailable at that decision point.

Apparent size can be useful, but it may also identify the camera instead of the motion. Evaluate on separated video sources to see how much of the prediction survives a change of scene. This brings the apartment example back to a practical research question. First define the input and target. Then choose the representation, fit a model and check whether the result transfers to the examples you actually care about.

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

<!-- trainee-navigation -->
[← Previous — Machine Learning course videos and reading](ml.md) · [Next → — Bias, variance, dataset shift and trustworthy validation](ml-bias-validation.md)
<!-- /trainee-navigation -->
