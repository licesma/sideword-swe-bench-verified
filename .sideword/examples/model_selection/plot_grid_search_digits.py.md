---
style: plain
---

## <module> {doc}

============================================================
Parameter estimation using grid search with cross-validation
============================================================

This examples shows how a classifier is optimized by cross-validation,
which is done using the :class:`sklearn.model_selection.GridSearchCV` object
on a development set that comprises only half of the available labeled data.

The performance of the selected hyper-parameters and trained model is
then measured on a dedicated evaluation set that was not used during
the model selection step.

More details on tools available for model selection can be found in the
sections on :ref:`cross_validation` and :ref:`grid_search`.



## digits {lead}
Loading the Digits dataset

## n_samples {lead}
To apply an classifier on this data, we need to flatten the image, to
turn the data in a (samples, feature) matrix:

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split the dataset in two equal parts

## tuned_parameters {lead}
Set the parameters by cross-validation

## <module> {post}
Note the problem is too easy: the hyperparameter plateau is too flat and the
output model is the same for precision and recall with ties in quality.
