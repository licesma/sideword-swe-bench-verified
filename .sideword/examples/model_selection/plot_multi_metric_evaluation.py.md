---
style: plain
---

## <module> {doc}

============================================================================
Demonstration of multi-metric evaluation on cross_val_score and GridSearchCV
============================================================================

Multiple metric parameter search can be done by setting the ``scoring``
parameter to a list of metric scorer names or a dict mapping the scorer names
to the scorer callables.

The scores of all the scorers are available in the ``cv_results_`` dict at keys
ending in ``'_<scorer_name>'`` (``'mean_test_precision'``,
``'rank_test_precision'``, etc...)

The ``best_estimator_``, ``best_index_``, ``best_score_`` and ``best_params_``
correspond to the scorer (key) that is set to the ``refit`` attribute.


## <module>#import:numpy {lead}
Author: Raghav RV <rvraghav93@gmail.com>
License: BSD

## <module>#assign:X, y {lead}
\##############################################################################
Running ``GridSearchCV`` using multiple evaluation metrics
----------------------------------------------------------


## scoring {lead}
The scorers can be either be one of the predefined metric strings or a scorer
callable, like the one returned by make_scorer

## gs {lead}
Setting refit='AUC', refits an estimator on the whole dataset with the
parameter setting that has the best cross-validated AUC score.
That estimator is made available at ``gs.best_estimator_`` along with
parameters like ``gs.best_score_``, ``gs.best_parameters_`` and
``gs.best_index_``

## <module>#call:plt.figure {lead}
\##############################################################################
Plotting the result
-------------------

## X_axis {lead}
Get the regular numpy array from the MaskedArray

## <module>#for:scorer, color in zip(sorted(scoring), ['g', 'k'])/call:ax.plot {lead}
Plot a dotted vertical line at the best score for that scorer marked by x

## <module>#for:scorer, color in zip(sorted(scoring), ['g', 'k'])/call:ax.annotate {lead}
Annotate the best score for that scorer
