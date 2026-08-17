---
style: plain
---

## <module> {doc}

===================================================
Recursive feature elimination with cross-validation
===================================================

A recursive feature elimination example with automatic tuning of the
number of features selected with cross-validation.


## <module>#assign:X, y {lead}
Build a classification task using 3 informative features

## svc {lead}
Create the RFE object and compute a cross-validated score.

## rfecv {lead}
The "accuracy" scoring is proportional to the number of correct
classifications

## <module>#call:plt.figure {lead}
Plot number of features VS. cross-validation scores
