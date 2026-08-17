---
style: plain
---

## <module> {doc}

======================================
Gradient Boosting Out-of-Bag estimates
======================================
Out-of-bag (OOB) estimates can be a useful heuristic to estimate
the "optimal" number of boosting iterations.
OOB estimates are almost identical to cross-validation estimates but
they can be computed on-the-fly without the need for repeated model
fitting.
OOB estimates are only available for Stochastic Gradient Boosting
(i.e. ``subsample < 1.0``), the estimates are derived from the improvement
in loss based on the examples not included in the bootstrap sample
(the so-called out-of-bag examples).
The OOB estimator is a pessimistic estimator of the true
test loss, but remains a fairly good approximation for a small number of trees.
The figure shows the cumulative sum of the negative OOB improvements
as a function of the boosting iteration. As you can see, it tracks the test
loss for the first hundred iterations but then diverges in a
pessimistic way.
The figure also shows the performance of 3-fold cross validation which
usually gives a better estimate of the test loss
but is computationally more demanding.


## <module>#import:numpy {lead}
Author: Peter Prettenhofer <peter.prettenhofer@gmail.com>

License: BSD 3 clause

## n_samples {lead}
Generate data (adapted from G. Ridgeway's gbm example)

## params {lead}
Fit classifier with out-of-bag estimates

## heldout_score {doc}
compute deviance scores on ``X_test`` and ``y_test``.

## cv_score {lead}
Estimate best n_estimator using cross-validation

## test_score {lead}
Compute best n_estimator for test data

## cumsum {lead}
negative cumulative sum of oob improvements

## oob_best_iter {lead}
min loss according to OOB

## <module>#assign:test_score~2 {lead}
min loss according to test (normalize such that first loss is 0)

## <module>#assign:cv_score~2 {lead}
min loss according to cv (normalize such that first loss is 0)

## oob_color {lead}
color brew for the three curves

## oob_line {lead}
line type for the three curves

## <module>#call:plt.figure {lead}
plot curves and vertical lines for best iterations

## xticks {lead}
add three vertical lines to xticks
