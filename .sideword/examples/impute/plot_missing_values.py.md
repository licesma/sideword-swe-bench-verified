---
style: plain
---

## <module> {doc}

====================================================
Imputing missing values before building an estimator
====================================================

Missing values can be replaced by the mean, the median or the most frequent
value using the basic :class:`sklearn.impute.SimpleImputer`.
The median is a more robust estimator for data with high magnitude variables
which could dominate results (otherwise known as a 'long tail').

With ``KNNImputer``, missing values can be imputed using the weighted
or unweighted mean of the desired number of nearest neighbors.

Another option is the :class:`sklearn.impute.IterativeImputer`. This uses
round-robin linear regression, treating every variable as an output in
turn. The version implemented assumes Gaussian (output) variables. If your
features are obviously non-Normal, consider transforming them to look more
Normal so as to potentially improve performance.

In addition of using an imputing method, we can also keep an indication of the
missing information using :func:`sklearn.impute.MissingIndicator` which might
carry some information.


## <module>#import:sklearn.experimental {lead}
To use the experimental IterativeImputer, we need to explicitly ask for it:

## get_results#assign:full_scores {lead}
Estimate the score on the entire dataset, with no missing values

## get_results#assign:missing_rate {lead}
Add missing values in 75% of the lines

## get_results#assign:imputer~1 {lead}
Estimate the score after replacing missing values by 0

## get_results#assign:imputer~2 {lead}
Estimate the score after imputation (mean strategy) of the missing values

## get_results#assign:imputer~3 {lead}
Estimate the score after kNN-imputation of the missing values

## get_results#assign:imputer~4 {lead}
Estimate the score after iterative imputation of the missing values

## <module>#call:plt.figure {lead}
plot diabetes results

## ax2 {lead}
plot boston results
