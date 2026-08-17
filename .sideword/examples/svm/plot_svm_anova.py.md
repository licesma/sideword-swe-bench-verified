---
style: plain
---

## <module> {doc}

=================================================
SVM-Anova: SVM with univariate feature selection
=================================================

This example shows how to perform univariate feature selection before running a
SVC (support vector classifier) to improve the classification scores. We use
the iris dataset (4 features) and add 36 non-informative features. We can find
that our model achieves best performance when we select around 10% of features.



## <module>#import:numpy {lead}
Load some data to play with
---------------------------

## rng {lead}
Add non-informative features

## <module>#import:sklearn.pipeline {lead}
Create the pipeline
-------------------

## clf {lead}
Create a feature-selection transform, a scaler and an instance of SVM that we
combine together to have a full-blown estimator

## <module>#import:matplotlib.pyplot {lead}
Plot the cross-validation score as a function of percentile of features
-----------------------------------------------------------------------
