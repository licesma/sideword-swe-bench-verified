---
style: plain
---

## <module> {doc}

===================================
Early stopping of Gradient Boosting
===================================

Gradient boosting is an ensembling technique where several weak learners
(regression trees) are combined to yield a powerful single model, in an
iterative fashion.

Early stopping support in Gradient Boosting enables us to find the least number
of iterations which is sufficient to build a model that generalizes well to
unseen data.

The concept of early stopping is simple. We specify a ``validation_fraction``
which denotes the fraction of the whole dataset that will be kept aside from
training to assess the validation loss of the model. The gradient boosting
model is trained using the training set and evaluated using the validation set.
When each additional stage of regression tree is added, the validation set is
used to score the model.  This is continued until the scores of the model in
the last ``n_iter_no_change`` stages do not improve by atleast `tol`. After
that the model is considered to have converged and further addition of stages
is "stopped early".

The number of stages of the final model is available at the attribute
``n_estimators_``.

This example illustrates how the early stopping can used in the
:class:`sklearn.ensemble.GradientBoostingClassifier` model to achieve
almost the same accuracy as compared to a model built without early stopping
using many fewer estimators. This can significantly reduce training time,
memory usage and prediction latency.


## <module>#import:time {lead}
Authors: Vighnesh Birodkar <vighneshbirodkar@nyu.edu>
         Raghav RV <rvraghav93@gmail.com>
License: BSD 3 clause

## gbes {lead}
We specify that if the scores don't improve by atleast 0.01 for the last
10 stages, stop fitting additional stages

## <module>#call:plt.figure~1 {lead}
\######################################################################
Compare scores with and without early stopping
----------------------------------------------

## autolabel {doc}

    Attach a text label above each bar displaying n_estimators of each model
    

## <module>#call:plt.figure~2 {lead}
\######################################################################
Compare fit times with and without early stopping
-------------------------------------------------
