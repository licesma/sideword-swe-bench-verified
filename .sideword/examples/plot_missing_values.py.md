---
style: plain
---

## <module> {doc}

====================================================
Imputing missing values before building an estimator
====================================================

This example shows that imputing the missing values can give better
results than discarding the samples containing any missing value.
Imputing does not always improve the predictions, so please check via
cross-validation.  Sometimes dropping rows or using marker values is
more effective.

Missing values can be replaced by the mean, the median or the most frequent
value using the basic :func:`sklearn.impute.SimpleImputer`.
The median is a more robust estimator for data with high magnitude variables
which could dominate results (otherwise known as a 'long tail').

In addition of using an imputing method, we can also keep an indication of the
missing information using :func:`sklearn.impute.MissingIndicator` which might
carry some information.


## get_results#assign:estimator~1 {lead}
Estimate the score on the entire dataset, with no missing values

## get_results#assign:missing_rate {lead}
Add missing values in 75% of the lines

## get_results#assign:X_missing~1 {lead}
Estimate the score after replacing missing values by 0

## get_results#assign:X_missing~2 {lead}
Estimate the score after imputation (mean strategy) of the missing values

## <module>#call:plt.figure {lead}
plot diabetes results

## ax2 {lead}
plot boston results
