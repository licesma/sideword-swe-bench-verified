---
style: plain
---

## <module> {doc}

===================================================
Recursive feature elimination with cross-validation
===================================================

A Recursive Feature Elimination (RFE) example with automatic tuning of the
number of features selected with cross-validation.



## <module>#import:sklearn.datasets {lead}
Data generation
---------------

We build a classification task using 3 informative features. The introduction
of 2 additional redundant (i.e. correlated) features has the effect that the
selected features vary depending on the cross-validation fold. The remaining
features are non-informative as they are drawn at random.

## <module>#import:sklearn.feature_selection {lead}
Model training and selection
----------------------------

We create the RFE object and compute the cross-validated scores. The scoring
strategy "accuracy" optimizes the proportion of correctly classified samples.

## min_features_to_select {trail}
Minimum number of features to consider

## <module>#import:matplotlib.pyplot {lead}
In the present case, the model with 3 features (which corresponds to the true
generative model) is found to be the most optimal.

Plot number of features VS. cross-validation scores
---------------------------------------------------

## <module> {post}
From the plot above one can further notice a plateau of equivalent scores
(similar mean value and overlapping errorbars) for 3 to 5 selected features.
This is the result of introducing correlated features. Indeed, the optimal
model selected by the RFE can lie within this range, depending on the
cross-validation technique. The test accuracy decreases above 5 selected
features, this is, keeping non-informative features leads to over-fitting and
is therefore detrimental for the statistical performance of the models.
