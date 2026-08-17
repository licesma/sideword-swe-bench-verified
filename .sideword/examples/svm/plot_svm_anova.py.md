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


## <module>#assign:X, y {lead}
\#############################################################################
Import some data to play with

## <module>#call:np.random.seed {lead}
Add non-informative features

## clf {lead}
\#############################################################################
Create a feature-selection transform, a scaler and an instance of SVM that we
combine together to have an full-blown estimator

## score_means {lead}
\#############################################################################
Plot the cross-validation score as a function of percentile of features
