<!-- reading-navigation -->
[Open full HTML edition](gentle-visual-intro-to-data-analysis-python-pandas.html) · [← Previous · A visual introduction to NumPy](visual-numpy.html) · [Contents](README.md) · [Next · Broadcasting arrays →](computation-on-arrays-broadcasting.md)
<!-- /reading-navigation -->

> [Reading index](README.md) · [Original](https://jalammar.github.io/gentle-visual-intro-to-data-analysis-python-pandas/) · [Pinned source](https://github.com/jalammar/jalammar.github.io/blob/e4dbd4bb1cd3f05375d842b6c12f69ff37b01475/_posts/2018-10-29-gentle-visual-intro-to-data-analysis-python-pandas.md)<br>
> Jay Alammar · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [author notice](https://jalammar.github.io/illustrated-transformer/)<br>
> Markdown edition. Formatting and resource links converted for this collection.

---

# A Gentle Visual Intro to Data Analysis in Python Using Pandas

<span class="discussion">Discussions:
<a href="https://news.ycombinator.com/item?id=18351685" class="hn-link">Hacker News (195 points, 51 comments)</a>, <a href="https://www.reddit.com/r/Python/comments/9scznd/a_gentle_visual_intro_to_data_analysis_in_python/" class="">Reddit r/Python (140 points, 18 comments)</a>
</span>


If you're planning to learn data analysis, machine learning, or data science tools in python, you're most likely going to be using the wonderful <a href="https://pandas.pydata.org/">pandas</a> library. Pandas is an open source library for data manipulation and analysis in python.

## Loading Data
One of the easiest ways to think about that, is that you can load tables (and excel files) and then slice and dice them in multiple ways:

<img src="media/7c19b1829a452d4548519930.png" />

<!--more-->

Pandas allows us to load a spreadsheet and manipulate it programmatically in python. The central concept in pandas is the type of object called a *DataFrame* -- basically a table of values which has a label for each row and column. Let's load this basic CSV file containing data from a music streaming service:

    df = pandas.read_csv('music.csv')

Now the variable `df` is a pandas DataFrame:

<img src="media/c28f93a3c47888ff032c1b01.png" />

## Selection
We can select any column using its label:

<img src="media/db7eecb8d38c344a5575f4d8.png" />


We can select one or multiple rows using their numbers:

<img src="media/496a6bd85c04f4e90ff4cf43.png" />

We can select any slice of the table using a both column label and row numbers using `loc` (but here it would be inclusive of both bounding row numbers):

<img src="media/58f44dc1cfe57bb8303d7b47.png" />


## Filtering

Now it gets more interesting. We can easily filter rows using the values of a specific row. For example, here are our jazz musicians:

<img src="media/2649de08e80d0c02d7b8c26d.png" />

Here are the artists who have more than 1,800,000 listeners:

<img src="media/53981e22bf0057cca93f79b5.png" />

## Dealing with Missing Values

Many datasets you'll deal with in your data science journey will have missing values. Let's say our data frame has a missing value:

<img src="media/7aaab2865df55245f8bcd186.png" />

Pandas provides multiple ways to deal with this. The easiest is to just drop rows with missing values:

<img src="media/97103366ff27362410f218e6.png" />

Another way would be to fill-in the missing value using <a href="https://pandas.pydata.org/pandas-docs/stable/generated/pandas.DataFrame.fillna.html">`fillna()`</a> (with 0, for example).

## Grouping

Things start to get really interesting when you start grouping rows with certain criteria and aggregating their data. For example, let's group our dataset by genre and see how many listeners and plays each genre has:

<img src="media/64090e11038b5c29c61e079a.png" />

Pandas grouped the the two "Jazz" rows into one, and since we used `sum()` for aggregation, it added together the listeners and plays for the two Jazz artists and shows the sums in the combined Jazz column.

This is not only nifty, but is an extremely powerful data analysis method. Now that you know `groupby()`, you wield immense power to fold datasets and uncover insights from them. Aggregation is the first <a href='https://www.amazon.com/Seven-Pillars-Statistical-Wisdom/dp/0674088913'>pillar of statistical wisdom</a>, and so is one of the foundational tools of statistics.

In addition to `sum()`, pandas provides multiple aggregation functions including `mean()` to compute the average value, `min()`, `max()`, and multiple other functions. More on `groupyby()` in the <a href="https://pandas.pydata.org/pandas-docs/stable/groupby.html">Group By User Guide</a>.

If you use `groupby()` to its full potential, and use nothing else in pandas, then you'd be putting pandas to great use. But the library can still offer you much, much more.


## Creating New Columns from Existing Columns

Often in the data analysis process, we find ourselves needing to create new columns from existing ones. Pandas makes this a breeze.

<img src="media/8c133464baaa320ef569d4ad.png" />

By telling Pandas to divide a column by another column, it realizes that we want to do is divide the individual values respectively (i.e. each row's "Plays" value by that row's "Listeners" value).

## Get Hands On!
You can get started playing with Pandas in your browser right now through this basic <a href="https://colab.research.google.com/github/jalammar/pandas-intro/blob/master/Pandas_Intro.ipynb">notebook hosted in Google Colab</a>. The notebook is also <a href="https://github.com/jalammar/pandas-intro/blob/master/Pandas_Intro.ipynb">available on Github</a> if you have your local environment set up.

## Learn More Pandas
Want to learn more? Be sure to check out the <a href="https://pandas.pydata.org/pandas-docs/stable/10min.html">10 Minutes to pandas</a> tutorial in the official Pandas docs. Thanks to <a href="https://twitter.com/datapythonista">Marc Garcia</a> for initiating the thoughts for these visualizations and continuing to improve the pandas documentation.

## Your feedback is appreciated!
Did you find this tutorial helpful? Any suggestions for improvement? Please let me know (<a href="https://twitter.com/JayAlammar">@JayAlammar</a>) know on Twitter. Thanks!

<!-- reading-navigation -->
[Open full HTML edition](gentle-visual-intro-to-data-analysis-python-pandas.html) · [← Previous · A visual introduction to NumPy](visual-numpy.html) · [Contents](README.md) · [Next · Broadcasting arrays →](computation-on-arrays-broadcasting.md)
<!-- /reading-navigation -->
