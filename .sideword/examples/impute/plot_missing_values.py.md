---
style: plain
---

## <module> {doc}

====================================================
Imputing missing values before building an estimator
====================================================

Missing values can be replaced by the mean, the median or the most frequent
value using the basic :class:`~sklearn.impute.SimpleImputer`.

In this example we will investigate different imputation techniques:

- imputation by the constant value 0
- imputation by the mean value of each feature combined with a missing-ness
  indicator auxiliary variable
- k nearest neighbor imputation
- iterative imputation

We will use two datasets: Diabetes dataset which consists of 10 feature
variables collected from diabetes patients with an aim to predict disease
progression and California Housing dataset for which the target is the median
house value for California districts.

As neither of these datasets have missing values, we will remove some
values to create new versions with artificially missing data. The performance
of
:class:`~sklearn.ensemble.RandomForestRegressor` on the full original dataset
is then compared the performance on the altered datasets with the artificially
missing values imputed using different techniques.



## <module> {lead}
Authors: Maria Telenczuk  <https://github.com/maikia>
License: BSD 3 clause

## <module>#import:numpy {lead}
Download the data and make missing values sets
\###############################################

First we download the two datasets. Diabetes dataset is shipped with
scikit-learn. It has 442 entries, each with 10 features. California Housing
dataset is much larger with 20640 entries and 8 features. It needs to be
downloaded. We will only use the first 400 entries for the sake of speeding
up the calculations but feel free to use the whole dataset.


## add_missing_values#assign:missing_rate {lead}
Add missing values in 75% of the lines

## <module>#assign:rng~2 {lead}
Impute the missing data and score
\#################################
Now we will write a function which will score the results on the differently
imputed data. Let's look at each imputer separately:


## <module>#import:sklearn.experimental {lead}
To use the experimental IterativeImputer, we need to explicitly ask for it:

## get_scores_for_imputer {lead}
Missing information
-------------------
In addition to imputing the missing values, the imputers have an
`add_indicator` parameter that marks the values that were missing, which
might carry some information.


## get_full_score {lead}
Estimate the score
------------------
First, we want to estimate the score on the original data:


## get_impute_zero_score {lead}
Replace missing values by 0
---------------------------

Now we will estimate the score on the data where the missing values are
replaced by 0:


## get_impute_knn_score {lead}
kNN-imputation of the missing values
------------------------------------

:class:`~sklearn.impute.KNNImputer` imputes missing values using the weighted
or unweighted mean of the desired number of nearest neighbors.

## get_impute_mean {lead}
Impute missing values with mean
-------------------------------


## get_impute_iterative {lead}
Iterative imputation of the missing values
------------------------------------------

Another option is the :class:`~sklearn.impute.IterativeImputer`. This uses
round-robin linear regression, modeling each feature with missing values as a
function of other features, in turn.
The version implemented assumes Gaussian (output) variables. If your features
are obviously non-normal, consider transforming them to look more normal
to potentially improve performance.


## <module>#import:matplotlib.pyplot {lead}
Plot the results
\################

Finally we are going to visualize the score:


## <module>#call:plt.figure {lead}
plot diabetes results

## ax2 {lead}
plot california dataset results

## <module> {post}
You can also try different techniques. For instance, the median is a more
robust estimator for data with high magnitude variables which could dominate
results (otherwise known as a 'long tail').
