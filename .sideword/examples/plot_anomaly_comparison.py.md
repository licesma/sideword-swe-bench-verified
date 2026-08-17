---
style: plain
---

## <module> {doc}

============================================================================
Comparing anomaly detection algorithms for outlier detection on toy datasets
============================================================================

This example shows characteristics of different anomaly detection algorithms
on 2D datasets. Datasets contain one or two modes (regions of high density)
to illustrate the ability of algorithms to cope with multimodal data.

For each dataset, 15% of samples are generated as random uniform noise. This
proportion is the value given to the nu parameter of the OneClassSVM and the
contamination parameter of the other outlier detection algorithms.
Decision boundaries between inliers and outliers are displayed in black.

Local Outlier Factor (LOF) does not show a decision boundary in black as it
has no predict method to be applied on new data.

While these examples give some intuition about the algorithms, this
intuition might not apply to very high dimensional data.

Finally, note that parameters of the models have been here handpicked but
that in practice they need to be adjusted. In the absence of labelled data,
the problem is completely unsupervised so model selection can be a challenge.


## <module>#import:time {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Albert Thomas <albert.thomas@telecom-paristech.fr>
License: BSD 3 clause

## n_samples {lead}
Example settings

## anomaly_algorithms {lead}
define outlier/anomaly detection methods to be compared

## blobs_params {lead}
Define datasets

## <module>#assign:xx, yy {lead}
Compare given classifiers under given settings

## X {lead}
Add outliers

## <module>#for:i_dataset, X in enumerate(datasets)/for:name, algorithm in anomaly_algorithms/if:name == "Local Outlier Factor" {lead}
fit the data and tag outliers

## <module>#for:i_dataset, X in enumerate(datasets)/for:name, algorithm in anomaly_algorithms/if:name != "Local Outlier Factor" {lead}
plot the levels lines and the points

## <module>#for:i_dataset, X in enumerate(datasets)/for:name, algorithm in anomaly_algorithms/if:name != "Local Outlier Factor" {trail}
LOF does not implement predict
