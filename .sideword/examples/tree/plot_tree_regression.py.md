---
style: plain
---

## <module> {doc}

===================================================================
Decision Tree Regression
===================================================================

A 1D regression with decision tree.

The :ref:`decision trees <tree>` is
used to fit a sine curve with addition noisy observation. As a result, it
learns local linear regressions approximating the sine curve.

We can see that if the maximum depth of the tree (controlled by the
`max_depth` parameter) is set too high, the decision trees learn too fine
details of the training data and learn from the noise, i.e. they overfit.


## <module>#import:numpy {lead}
Import the necessary modules and libraries

## rng {lead}
Create a random dataset

## regr_1 {lead}
Fit regression model

## X_test {lead}
Predict

## <module>#call:plt.figure {lead}
Plot the results
