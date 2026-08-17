---
style: numpy
---

## <module> {doc}

This module contains the loss classes.

Specific losses are used for regression, binary classification or multiclass
classification.


## <module> {lead}
Author: Nicolas Hug

## <module>#try {trail}
logsumexp was moved from mist to special in 0.19

## BaseLoss {doc}
Base class for a loss.

## BaseLoss.need_update_leaves_values {lead}
This variable indicates whether the loss requires the leaves values to
be updated once the tree has been trained. The trees are trained to
predict a Newton-Raphson step (see grower._finalize_leaf()). But for
some losses (e.g. least absolute deviation) we need to adjust the tree
values to account for the "line search" of the gradient descent
procedure. See the original paper Greedy Function Approximation: A
Gradient Boosting Machine by Friedman
(https://statweb.stanford.edu/~jhf/ftp/trebst.pdf) for the theory.

## BaseLoss.init_gradients_and_hessians {doc}
Return initial gradients and hessians.

        Unless hessians are constant, arrays are initialized with undefined
        values.

        Parameters
        ----------
        n_samples : int
            The number of samples passed to `fit()`.
        prediction_dim : int
            The dimension of a raw prediction, i.e. the number of trees
            built at each iteration. Equals 1 for regression and binary
            classification, or K where K is the number of classes for
            multiclass classification.

        Returns
        -------
        gradients : ndarray, shape (prediction_dim, n_samples)
            The initial gradients. The array is not initialized.
        hessians : ndarray, shape (prediction_dim, n_samples)
            If hessians are constant (e.g. for `LeastSquares` loss, the
            array is initialized to ``1``. Otherwise, the array is allocated
            without being initialized.
        

## BaseLoss.init_gradients_and_hessians#if:self.hessians_are_constant/assign:hessians {lead}
If the hessians are constant, we consider they are equal to 1.
- This is correct for the half LS loss
- For LAD loss, hessians are actually 0, but they are always
  ignored anyway.

## BaseLoss.get_baseline_prediction {doc}
Return initial predictions (before the first iteration).

        Parameters
        ----------
        y_train : ndarray, shape (n_samples,)
            The target training values.
        prediction_dim : int
            The dimension of one prediction: 1 for binary classification and
            regression, n_classes for multiclass classification.

        Returns
        -------
        baseline_prediction : float or ndarray, shape (1, prediction_dim)
            The baseline prediction.
        

## BaseLoss.update_gradients_and_hessians {doc}
Update gradients and hessians arrays, inplace.

        The gradients (resp. hessians) are the first (resp. second) order
        derivatives of the loss for each sample with respect to the
        predictions of model, evaluated at iteration ``i - 1``.

        Parameters
        ----------
        gradients : ndarray, shape (prediction_dim, n_samples)
            The gradients (treated as OUT array).
        hessians : ndarray, shape (prediction_dim, n_samples) or \
            (1,)
            The hessians (treated as OUT array).
        y_true : ndarray, shape (n_samples,)
            The true target values or each training sample.
        raw_predictions : ndarray, shape (prediction_dim, n_samples)
            The raw_predictions (i.e. values from the trees) of the tree
            ensemble at iteration ``i - 1``.
        

## LeastSquares {doc}
Least squares loss, for regression.

    For a given sample x_i, least squares loss is defined as::

        loss(x_i) = 0.5 * (y_true_i - raw_pred_i)**2

    This actually computes the half least squares loss to optimize simplify
    the computation of the gradients and get a unit hessian (and be consistent
    with what is done in LightGBM).
    

## LeastSquares.__call__#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## LeastSquares.update_gradients_and_hessians#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## LeastAbsoluteDeviation {doc}
Least asbolute deviation, for regression.

    For a given sample x_i, the loss is defined as::

        loss(x_i) = |y_true_i - raw_pred_i|
    

## LeastAbsoluteDeviation.need_update_leaves_values {lead}
This variable indicates whether the loss requires the leaves values to
be updated once the tree has been trained. The trees are trained to
predict a Newton-Raphson step (see grower._finalize_leaf()). But for
some losses (e.g. least absolute deviation) we need to adjust the tree
values to account for the "line search" of the gradient descent
procedure. See the original paper Greedy Function Approximation: A
Gradient Boosting Machine by Friedman
(https://statweb.stanford.edu/~jhf/ftp/trebst.pdf) for the theory.

## LeastAbsoluteDeviation.__call__#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## LeastAbsoluteDeviation.update_gradients_and_hessians#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## LeastAbsoluteDeviation.update_leaves_values#param:self {post}
Update the values predicted by the tree with
median(y_true - raw_predictions).
See note about need_update_leaves_values in BaseLoss.

## LeastAbsoluteDeviation.update_leaves_values#for:leaf in grower.finalized_leaves {lead}
TODO: ideally this should be computed in parallel over the leaves
using something similar to _update_raw_predictions(), but this
requires a cython version of median()

## LeastAbsoluteDeviation.update_leaves_values#for:leaf in grower.finalized_leaves/assign:leaf.value {post}
Note that the regularization is ignored here

## BinaryCrossEntropy {doc}
Binary cross-entropy loss, for binary classification.

    For a given sample x_i, the binary cross-entropy loss is defined as the
    negative log-likelihood of the model which can be expressed as::

        loss(x_i) = log(1 + exp(raw_pred_i)) - y_true_i * raw_pred_i

    See The Elements of Statistical Learning, by Hastie, Tibshirani, Friedman,
    section 4.4.1 (about logistic regression).
    

## BinaryCrossEntropy.__call__#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## BinaryCrossEntropy.__call__#assign:loss {lead}
logaddexp(0, x) = log(1 + exp(x))

## BinaryCrossEntropy.get_baseline_prediction#return {lead}
log(x / 1 - x) is the anti function of sigmoid, or the link function
of the Binomial model.

## BinaryCrossEntropy.update_gradients_and_hessians#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## BinaryCrossEntropy.predict_proba#assign:raw_predictions {lead}
shape (1, n_samples) --> (n_samples,). reshape(-1) is more likely to
return a view.

## CategoricalCrossEntropy {doc}
Categorical cross-entropy loss, for multiclass classification.

    For a given sample x_i, the categorical cross-entropy loss is defined as
    the negative log-likelihood of the model and generalizes the binary
    cross-entropy to more than 2 classes.
    

## CategoricalCrossEntropy.predict_proba#assign:proba {lead}
TODO: This could be done in parallel
compute softmax (using exp(log(softmax)))
