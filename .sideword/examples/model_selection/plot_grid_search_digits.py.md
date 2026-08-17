---
style: numpy
---

## <module> {doc}

============================================================
Custom refit strategy of a grid search with cross-validation
============================================================

This examples shows how a classifier is optimized by cross-validation,
which is done using the :class:`~sklearn.model_selection.GridSearchCV` object
on a development set that comprises only half of the available labeled data.

The performance of the selected hyper-parameters and trained model is
then measured on a dedicated evaluation set that was not used during
the model selection step.

More details on tools available for model selection can be found in the
sections on :ref:`cross_validation` and :ref:`grid_search`.


## <module>#import:sklearn {lead}
The dataset
-----------

We will work with the `digits` dataset. The goal is to classify handwritten
digits images.
We transform the problem into a binary classification for easier
understanding: the goal is to identify whether a digit is `8` or not.

## n_samples {lead}
In order to train a classifier on images, we need to flatten them into vectors.
Each image of 8 by 8 pixels needs to be transformed to a vector of 64 pixels.
Thus, we will get a final data array of shape `(n_images, n_pixels)`.

## <module>#import:sklearn.model_selection~1 {lead}
As presented in the introduction, the data will be split into a training
and a testing set of equal size.

## scores {lead}
Define our grid-search strategy
-------------------------------

We will select a classifier by searching the best hyper-parameters on folds
of the training set. To do this, we need to define
the scores to select the best candidate.

## <module>#import:pandas {lead}
We can also define a function to be passed to the `refit` parameter of the
:class:`~sklearn.model_selection.GridSearchCV` instance. It will implement the
custom strategy to select the best candidate from the `cv_results_` attribute
of the :class:`~sklearn.model_selection.GridSearchCV`. Once the candidate is
selected, it is automatically refitted by the
:class:`~sklearn.model_selection.GridSearchCV` instance.

Here, the strategy is to short-list the models which are the best in terms of
precision and recall. From the selected models, we finally select the fastest
model at predicting. Notice that these custom choices are completely
arbitrary.

## print_dataframe {doc}
Pretty print for filtered dataframe

## refit_strategy {doc}
Define the strategy to select the best estimator.

    The strategy defined here is to filter-out all results below a precision threshold
    of 0.98, rank the remaining by recall and keep all models with one standard
    deviation of the best by recall. Once these models are selected, we can select the
    fastest model to predict.

    Parameters
    ----------
    cv_results : dict of numpy (masked) ndarrays
        CV results as returned by the `GridSearchCV`.

    Returns
    -------
    best_index : int
        The index of the best estimator as it appears in `cv_results`.
    

## refit_strategy#assign:precision_threshold {lead}
print the info about the grid-search for the different scores

## refit_strategy#assign:high_precision_cv_results~1 {lead}
Filter-out all results below the threshold

## refit_strategy#assign:best_recall_std {lead}
Select the most performant models in terms of recall
(within 1 sigma from the best)

## refit_strategy#assign:fastest_top_recall_high_precision_index {lead}
From the best candidates, select the fastest model to predict

## <module>#import:sklearn.model_selection~2 {lead}

Tuning hyper-parameters
-----------------------

Once we defined our strategy to select the best model, we define the values
of the hyper-parameters and create the grid-search instance:

## <module>#expr:grid_search.best_params_ {lead}

The parameters selected by the grid-search with our custom strategy are:

## <module>#import:sklearn.metrics {lead}

Finally, we evaluate the fine-tuned model on the left-out evaluation set: the
`grid_search` object **has automatically been refit** on the full training
set with the parameters selected by our custom refit strategy.

We can use the classification report to compute standard classification
metrics on the left-out set:

## <module> {post}
.. note::
   The problem is too easy: the hyperparameter plateau is too flat and the
   output model is the same for precision and recall with ties in quality.
