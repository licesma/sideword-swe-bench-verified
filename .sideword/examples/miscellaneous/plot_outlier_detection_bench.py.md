---
style: plain
---

## <module> {doc}

==========================================
Evaluation of outlier detection estimators
==========================================

This example benchmarks outlier detection algorithms, :ref:`local_outlier_factor`
(LOF) and :ref:`isolation_forest` (IForest), using ROC curves on
classical anomaly detection datasets. The algorithm performance
is assessed in an outlier detection context:

1. The algorithms are trained on the whole dataset which is assumed to
contain outliers.

2. The ROC curve from :class:`~sklearn.metrics.RocCurveDisplay` is computed
on the same dataset using the knowledge of the labels.



## <module>#call:print {lead}
Author: Pharuj Rajborirug <pharuj.ra@kmitl.ac.th>
License: BSD 3 clause

## <module>#import:numpy {lead}
Define a data preprocessing function
------------------------------------

The example uses real-world datasets available in
:class:`sklearn.datasets` and the sample size of some datasets is reduced
to speed up computation. After the data preprocessing, the datasets' targets
will have two classes, 0 representing inliers and 1 representing outliers.
The `preprocess_dataset` function returns data and target.

## preprocess_dataset#call:print {lead}
loading and vectorization

## preprocess_dataset#if:dataset_name in ["http", "smtp", "SA", "SF"]/if:dataset_name == "SF"/assign:X~1 {trail}
reduce the sample size

## preprocess_dataset#if:dataset_name in ["http", "smtp", "SA", "SF"]/if:dataset_name == "SF"/elif:dataset_name == "SA"/assign:X~1 {trail}
reduce the sample size

## preprocess_dataset#if:dataset_name == "forestcover"/assign:X~2 {trail}
reduce the sample size

## preprocess_dataset#if:dataset_name == "forestcover"/assign:s {lead}
inliers are those with attribute 2
outliers are those with attribute 4

## preprocess_dataset#if:dataset_name in ["glass", "wdbc", "cardiotocography"]/if:dataset_name == "wdbc"/assign:idx {lead}
downsampled to 39 points (9.8% outliers)

## preprocess_dataset#assign:y {lead}
0 represents inliers, and 1 represents outliers

## <module>#import:sklearn.neighbors {lead}
Define an outlier prediction function
-------------------------------------
There is no particular reason to choose algorithms
:class:`~sklearn.neighbors.LocalOutlierFactor` and
:class:`~sklearn.ensemble.IsolationForest`. The goal is to show that
different algorithm performs well on different datasets. The following
`compute_prediction` function returns average outlier score of X.

## <module>#import:math {lead}
Plot and interpret results
--------------------------

The algorithm performance relates to how good the true positive rate (TPR)
is at low value of the false positive rate (FPR). The best algorithms
have the curve on the top-left of the plot and the area under curve (AUC)
close to 1. The diagonal dashed line represents a random classification
of outliers and inliers.

## cols {lead}
plotting parameters

## pos_label {trail}
mean 0 belongs to positive class

## <module>#call:plt.tight_layout/arg:pad {trail}
spacing between subplots
