---
style: plain
---

## <module> {doc}

=================================================================
Selecting dimensionality reduction with Pipeline and GridSearchCV
=================================================================

This example constructs a pipeline that does dimensionality
reduction followed by prediction with a support vector
classifier. It demonstrates the use of ``GridSearchCV`` and
``Pipeline`` to optimize over different classes of estimators in a
single CV run -- unsupervised ``PCA`` and ``NMF`` dimensionality
reductions are compared to univariate feature selection during
the grid search.

Additionally, ``Pipeline`` can be instantiated with the ``memory``
argument to memoize the transformers within the pipeline, avoiding to fit
again the same transformers over and over.

Note that the use of ``memory`` to enable caching becomes interesting when the
fitting of a transformer is costly.


## <module> {lead}
\##############################################################################
Illustration of ``Pipeline`` and ``GridSearchCV``
\##############################################################################
This section illustrates the use of a ``Pipeline`` with
``GridSearchCV``

## <module>#import:numpy {lead}
Authors: Robert McGibbon, Joel Nothman, Guillaume Lemaitre

## pipe#arg:[ ('reduce_dim', 'passthrough'), ('classify', LinearSVC(dual=False, max_iter=10000)) ]/item:('reduce_dim', 'passthrough') {lead}
the reduce_dim stage is populated by the param_grid

## <module>#assign:mean_scores~2 {lead}
scores are in the order of param_grid iteration, which is alphabetical

## <module>#assign:mean_scores~3 {lead}
select score for best C

## <module>#import:tempfile {lead}
\##############################################################################
Caching transformers within a ``Pipeline``
\##############################################################################
It is sometimes worthwhile storing the state of a specific transformer
since it could be used again. Using a pipeline in ``GridSearchCV`` triggers
such situations. Therefore, we use the argument ``memory`` to enable caching.

.. warning::
    Note that this example is, however, only an illustration since for this
    specific case fitting PCA is not necessarily slower than loading the
    cache. Hence, use the ``memory`` constructor parameter when the fitting
    of a transformer is costly.

## cachedir {lead}
Create a temporary folder to store the transformers of the pipeline

## <module>#assign:grid~2 {lead}
This time, a cached pipeline will be used within the grid search

## <module>#call:rmtree {lead}
Delete the temporary cache before exiting

## <module> {post}
\##############################################################################
The ``PCA`` fitting is only computed at the evaluation of the first
configuration of the ``C`` parameter of the ``LinearSVC`` classifier. The
other configurations of ``C`` will trigger the loading of the cached ``PCA``
estimator data, leading to save processing time. Therefore, the use of
caching the pipeline using ``memory`` is highly beneficial when fitting
a transformer is costly.
