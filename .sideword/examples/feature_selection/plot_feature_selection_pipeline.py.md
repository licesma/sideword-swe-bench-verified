---
style: plain
---

## <module> {doc}

==================
Pipeline Anova SVM
==================

Simple usage of Pipeline that runs successively a univariate
feature selection with anova and then a SVM of the selected features.

Using a sub-pipeline, the fitted coefficients can be mapped back into
the original feature space.


## <module>#assign:X, y {lead}
import some data to play with

## anova_filter {lead}
ANOVA SVM-C
1) anova filter, take 3 best ranked features

## clf {lead}
2) svm
