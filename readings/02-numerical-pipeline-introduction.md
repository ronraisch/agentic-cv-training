<!-- reading-navigation -->
[← Previous · Exploring tabular data](01-tabular-data-exploration.md) · [Contents](README.md) · [Next · In Depth: Linear Regression →](linear-regression-examples.md)
<!-- /reading-navigation -->

> [Reading index](README.md) · [Original](https://inria.github.io/scikit-learn-mooc/python_scripts/02_numerical_pipeline_introduction.html) · [Pinned source](https://github.com/INRIA/scikit-learn-mooc/blob/f09e4c5e8a624611787fca45d16ba408036d06d3/jupyterlite/files/notebooks/02_numerical_pipeline_introduction.ipynb)<br>
> The scikit-learn MOOC developers · [DOI](https://doi.org/10.5281/zenodo.7220306) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [license](https://github.com/INRIA/scikit-learn-mooc/blob/3335e11/LICENSE)<br>
> Markdown edition. Formatting and resource links converted for this collection.

---

# First model with scikit-learn

In this notebook, we present how to build predictive models on tabular
datasets, with only numerical features.

In particular we highlight:

* the scikit-learn API: `.fit(X, y)`/`.predict(X)`/`.score(X, y)`;
* how to evaluate the generalization performance of a model with a train-test
  split.

Here API stands for "Application Programming Interface" and refers to a set of
conventions to build self-consistent software. Notice that you can visit the
Glossary for more info on technical jargon.

## Loading the dataset with Pandas

We use the "adult_census" dataset described in the previous notebook. For more
details about the dataset see <http://www.openml.org/d/1590>.

Numerical data is the most natural type of data used in machine learning and
can (almost) directly be fed into predictive models. Here we load a subset of
the original data with only the numerical columns.


```python
import pandas as pd

adult_census = pd.read_csv("../datasets/adult-census-numeric.csv")
```


Let's have a look at the first records of this dataframe:


```python
adult_census
```


<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>age</th>
      <th>capital-gain</th>
      <th>capital-loss</th>
      <th>hours-per-week</th>
      <th>class</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>41</td>
      <td>0</td>
      <td>0</td>
      <td>92</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>1</th>
      <td>48</td>
      <td>0</td>
      <td>0</td>
      <td>40</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>2</th>
      <td>60</td>
      <td>0</td>
      <td>0</td>
      <td>25</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>3</th>
      <td>37</td>
      <td>0</td>
      <td>0</td>
      <td>45</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>4</th>
      <td>73</td>
      <td>3273</td>
      <td>0</td>
      <td>40</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>39068</th>
      <td>45</td>
      <td>0</td>
      <td>0</td>
      <td>40</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>39069</th>
      <td>47</td>
      <td>0</td>
      <td>0</td>
      <td>60</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>39070</th>
      <td>29</td>
      <td>0</td>
      <td>1485</td>
      <td>60</td>
      <td>&gt;50K</td>
    </tr>
    <tr>
      <th>39071</th>
      <td>29</td>
      <td>0</td>
      <td>0</td>
      <td>40</td>
      <td>&lt;=50K</td>
    </tr>
    <tr>
      <th>39072</th>
      <td>46</td>
      <td>15024</td>
      <td>0</td>
      <td>55</td>
      <td>&gt;50K</td>
    </tr>
  </tbody>
</table>


We see that this CSV file contains all information: the target that we would
like to predict (i.e. `"class"`) and the data that we want to use to train our
predictive model (i.e. the remaining columns). The first step is to separate
columns to get on one side the target and on the other side the data.

## Separate the data and the target


```python
target_name = "class"
target = adult_census[target_name]
target
```



```text
0         <=50K
1         <=50K
2         <=50K
3         <=50K
4         <=50K
          ...  
39068     <=50K
39069     <=50K
39070      >50K
39071     <=50K
39072      >50K
Name: class, Length: 39073, dtype: str
```



```python
data = adult_census.drop(columns=[target_name])
data
```


<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>age</th>
      <th>capital-gain</th>
      <th>capital-loss</th>
      <th>hours-per-week</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>41</td>
      <td>0</td>
      <td>0</td>
      <td>92</td>
    </tr>
    <tr>
      <th>1</th>
      <td>48</td>
      <td>0</td>
      <td>0</td>
      <td>40</td>
    </tr>
    <tr>
      <th>2</th>
      <td>60</td>
      <td>0</td>
      <td>0</td>
      <td>25</td>
    </tr>
    <tr>
      <th>3</th>
      <td>37</td>
      <td>0</td>
      <td>0</td>
      <td>45</td>
    </tr>
    <tr>
      <th>4</th>
      <td>73</td>
      <td>3273</td>
      <td>0</td>
      <td>40</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>39068</th>
      <td>45</td>
      <td>0</td>
      <td>0</td>
      <td>40</td>
    </tr>
    <tr>
      <th>39069</th>
      <td>47</td>
      <td>0</td>
      <td>0</td>
      <td>60</td>
    </tr>
    <tr>
      <th>39070</th>
      <td>29</td>
      <td>0</td>
      <td>1485</td>
      <td>60</td>
    </tr>
    <tr>
      <th>39071</th>
      <td>29</td>
      <td>0</td>
      <td>0</td>
      <td>40</td>
    </tr>
    <tr>
      <th>39072</th>
      <td>46</td>
      <td>15024</td>
      <td>0</td>
      <td>55</td>
    </tr>
  </tbody>
</table>


We can now focus on the variables, also denominated features, that we later
use to build our predictive model. In addition, we can also check how many
samples are available in our dataset.


```python
data.columns
```



```text
Index(['age', 'capital-gain', 'capital-loss', 'hours-per-week'], dtype='str')
```



```python
print(
    f"The dataset contains {data.shape[0]} samples and "
    f"{data.shape[1]} features"
)
```



```text
The dataset contains 39073 samples and 4 features
```


## Fit a model and make predictions

We now build a classification model using the "K-nearest neighbors" strategy.
To predict the target of a new sample, a k-nearest neighbors takes into
account its `k` closest samples in the training set and predicts the majority
target of these samples.

<div class="admonition caution alert alert-warning">
<p class="first admonition-title" style="font-weight: bold;">Caution!</p>
<p class="last">We use a K-nearest neighbors here. However, be aware that it is seldom useful
in practice. We use it because it is an intuitive algorithm. In the next
notebook, we will introduce better models.</p>
</div>

The `fit` method is called to train the model from the input (features) and
target data.


```python
from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier()
_ = model.fit(data, target)
```


Learning can be represented as follows:

![Predictor fit diagram](media/1ca742d7446bbac56f55a109.svg)

In scikit-learn an object that has a `fit` method is called an **estimator**.
If the estimator additionally has :
- a  `predict` method, it is called a **predictor**. Examples of predictors
  are classifiers or regressors.
- a `transform` method, it is called a **transformer**. Examples of
  transformers are scalers or encoders. We will see more about transformers in
  the next notebook.

The method `fit` is composed of two elements: (i) a **learning algorithm** and
(ii) some **model states**. The learning algorithm takes the training data and
training target as input and sets the model states. These model states are
later used to either predict or transform data as explained above. See the
glossary for more detailed definitions.

Both the learning algorithm and the type of model states are specific to each
type of model.

<div class="admonition note alert alert-info">
<p class="first admonition-title" style="font-weight: bold;">Note</p>
<p class="last">Here and later, we use the name <tt class="docutils literal">data</tt> and <tt class="docutils literal">target</tt> to be explicit. In
scikit-learn documentation, <tt class="docutils literal">data</tt> is commonly named <tt class="docutils literal">X</tt> and <tt class="docutils literal">target</tt> is
commonly called <tt class="docutils literal">y</tt>.</p>
</div>

Let's use our model to make some predictions using the same dataset.


```python
target_predicted = model.predict(data)
```


We can illustrate the prediction mechanism as follows:

![Predictor predict diagram](media/fd06ffe2fca74105bf79e0d1.svg)

To predict, a model uses a **prediction function** that uses the input data
together with the model states. As for the learning algorithm and the model
states, the prediction function is specific for each type of model.

Let's now have a look at the computed predictions. For the sake of simplicity,
we look at the five first predicted targets.


```python
target_predicted[:5]
```



```text
array([' >50K', ' <=50K', ' <=50K', ' <=50K', ' <=50K'], dtype=object)
```


Indeed, we can compare these predictions to the actual data...


```python
target[:5]
```



```text
0     <=50K
1     <=50K
2     <=50K
3     <=50K
4     <=50K
Name: class, dtype: str
```


...and we could even check if the predictions agree with the real targets:


```python
target[:5] == target_predicted[:5]
```



```text
0    False
1     True
2     True
3     True
4     True
Name: class, dtype: bool
```



```python
print(
    "Number of correct prediction: "
    f"{(target[:5] == target_predicted[:5]).sum()} / 5"
)
```



```text
Number of correct prediction: 4 / 5
```


Here, we see that our model makes a mistake when predicting for the first
sample.

To get a better assessment, we can compute the average success rate.


```python
(target == target_predicted).mean()
```



```text
np.float64(0.8242776341719346)
```


This result means that the model makes a correct prediction for approximately
82 samples out of 100. Note that we used the same data to train and evaluate
our model. Can this evaluation be trusted or is it too good to be true?

## Train-test data split

When building a machine learning model, it is important to evaluate the
trained model on data that was not used to fit it, as **generalization** is
more than memorization (meaning we want a rule that generalizes to new data,
without comparing to data we memorized). It is harder to conclude on
never-seen instances than on already seen ones.

Correct evaluation is easily done by leaving out a subset of the data when
training the model and using it afterwards for model evaluation. The data used
to fit a model is called training data while the data used to assess a model
is called testing data.

We can load more data, which was actually left-out from the original data set.


```python
adult_census_test = pd.read_csv("../datasets/adult-census-numeric-test.csv")
```


From this new data, we separate our input features and the target to predict,
as in the beginning of this notebook.


```python
target_test = adult_census_test[target_name]
data_test = adult_census_test.drop(columns=[target_name])
```


We can check the number of features and samples available in this new set.


```python
print(
    f"The testing dataset contains {data_test.shape[0]} samples and "
    f"{data_test.shape[1]} features"
)
```



```text
The testing dataset contains 9769 samples and 4 features
```


Instead of computing the prediction and manually computing the average success
rate, we can use the method `score`. When dealing with classifiers this method
returns their performance metric.


```python
accuracy = model.score(data_test, target_test)
model_name = model.__class__.__name__

print(f"The test accuracy using a {model_name} is {accuracy:.3f}")
```



```text
The test accuracy using a KNeighborsClassifier is 0.804
```


We use the generic term **model** for objects whose goodness of fit can be
measured using the `score` method. Let's check the underlying mechanism when
calling `score`:

![Predictor score diagram](media/df6d93fb0a2fec090df97af8.svg)

To compute the score, the predictor first computes the predictions (using the
`predict` method) and then uses a scoring function to compare the true target
`y` and the predictions. Finally, the score is returned.

If we compare with the accuracy obtained by wrongly evaluating the model on
the training set, we find that this evaluation was indeed optimistic compared
to the score obtained on a held-out test set.

It shows the importance to always testing the generalization performance of
predictive models on a different set than the one used to train these models.
We will discuss later in more detail how predictive models should be
evaluated.

<div class="admonition note alert alert-info">
<p class="first admonition-title" style="font-weight: bold;">Note</p>
<p class="last">In this MOOC, we refer to <strong>generalization performance</strong> of a model when
referring to the test score or test error obtained by comparing the prediction
of a model and the true targets. Equivalent terms for <strong>generalization
performance</strong> are predictive performance and statistical performance. We refer
to <strong>computational performance</strong> of a predictive model when assessing the
computational costs of training a predictive model or using it to make
predictions.</p>
</div>

## Notebook Recap

In this notebook we:

* fitted a **k-nearest neighbors** model on a training dataset;
* evaluated its generalization performance on the testing data;
* introduced the scikit-learn API `.fit(X, y)` (to train a model),
  `.predict(X)` (to make predictions) and `.score(X, y)` (to evaluate a
  model);
* introduced the jargon for estimator, predictor and model.

<!-- reading-navigation -->
[← Previous · Exploring tabular data](01-tabular-data-exploration.md) · [Contents](README.md) · [Next · In Depth: Linear Regression →](linear-regression-examples.md)
<!-- /reading-navigation -->
