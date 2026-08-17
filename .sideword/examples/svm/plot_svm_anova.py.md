---
style: plain
---

## <module> {doc}

=================================================
SVM-Anova: SVM with univariate feature selection
=================================================

This example shows how to perform univariate feature selection before running a
SVC (support vector classifier) to improve the classification scores.


## digits {lead}
\#############################################################################
Import some data to play with

## <module>#assign:y~2 {lead}
Throw away data, to be in the curse of dimension settings

## <module>#assign:X~3 {lead}
add 200 non-informative features

## transform {lead}
\#############################################################################
Create a feature-selection transform and an instance of SVM that we
combine together to have an full-blown estimator

## score_means {lead}
\#############################################################################
Plot the cross-validation score as a function of percentile of features

## this_scores {lead}
Compute cross-validation score using 1 CPU
