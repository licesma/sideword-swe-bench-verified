---
style: plain
---

## <module> {doc}

Comparison between grid search and successive halving
=====================================================

This example compares the parameter search performed by
:class:`~sklearn.model_selection.HalvingGridSearchCV` and
:class:`~sklearn.model_selection.GridSearchCV`.



## rng {lead}
We first define the parameter space for an :class:`~sklearn.svm.SVC`
estimator, and compute the time required to train a
:class:`~sklearn.model_selection.HalvingGridSearchCV` instance, as well as a
:class:`~sklearn.model_selection.GridSearchCV` instance.

## make_heatmap {lead}
We now plot heatmaps for both search estimators.

## make_heatmap {doc}
Helper to make a heatmap.

## make_heatmap#if:is_sh~1/assign:scores_matrix {lead}
SH dataframe: get mean_test_score values for the highest iter

## make_heatmap#call:plt.setp {lead}
Rotate the tick labels and set their alignment.

## <module> {post}
The heatmaps show the mean test score of the parameter combinations for an
:class:`~sklearn.svm.SVC` instance. The
:class:`~sklearn.model_selection.HalvingGridSearchCV` also shows the
iteration at which the combinations where last used. The combinations marked
as ``0`` were only evaluated at the first iteration, while the ones with
``5`` are the parameter combinations that are considered the best ones.

We can see that the :class:`~sklearn.model_selection.HalvingGridSearchCV`
class is able to find parameter combinations that are just as accurate as
:class:`~sklearn.model_selection.GridSearchCV`, in much less time.
