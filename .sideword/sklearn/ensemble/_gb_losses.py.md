---
style: numpy
---

## <module> {doc}
Losses and corresponding default initial estimators for gradient boosting
decision trees.


## LossFunction {doc}
Abstract base class for various loss functions.

    Parameters
    ----------
    n_classes : int
        Number of classes.

    Attributes
    ----------
    K : int
        The number of regression trees to be induced;
        1 for regression and binary classification;
        ``n_classes`` for multi-class classification.
    

## LossFunction.init_estimator {doc}
Default ``init`` estimator for loss function.

## LossFunction.__call__ {doc}
Compute the loss.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves).

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## LossFunction.negative_gradient {doc}
Compute the negative gradient.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            The target labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        

## LossFunction.update_terminal_regions {doc}
Update the terminal regions (=leaves) of the given tree and
        updates the current predictions of the model. Traverses tree
        and invokes template method `_update_terminal_region`.

        Parameters
        ----------
        tree : tree.Tree
            The tree object.
        X : ndarray of shape (n_samples, n_features)
            The data array.
        y : ndarray of shape (n_samples,)
            The target labels.
        residual : ndarray of shape (n_samples,)
            The residuals (usually the negative gradient).
        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        sample_weight : ndarray of shape (n_samples,)
            The weight of each sample.
        sample_mask : ndarray of shape (n_samples,)
            The sample mask to be used.
        learning_rate : float, default=0.1
            Learning rate shrinks the contribution of each tree by
             ``learning_rate``.
        k : int, default=0
            The index of the estimator being updated.

        

## LossFunction.update_terminal_regions#assign:terminal_regions {lead}
compute leaf for each sample in ``X``.

## LossFunction.update_terminal_regions#assign:masked_terminal_regions {lead}
mask all which are not in sample mask.

## LossFunction.update_terminal_regions#for:leaf in np.where(tree.children_left == TREE_LEAF)[0] {lead}
update each leaf (= perform line search)

## LossFunction.update_terminal_regions#assign:raw_predictions[:, k] {lead}
update predictions (both in-bag and out-of-bag)

## LossFunction._update_terminal_region {doc}
Template method for updating terminal regions (i.e., leaves).

## LossFunction.get_init_raw_predictions {doc}
Return the initial raw predictions.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The data array.
        estimator : object
            The estimator to use to compute the predictions.

        Returns
        -------
        raw_predictions : ndarray of shape (n_samples, K)
            The initial raw predictions. K is equal to 1 for binary
            classification and regression, and equal to the number of classes
            for multiclass classification. ``raw_predictions`` is casted
            into float64.
        

## RegressionLossFunction {doc}
Base class for regression loss functions.

## RegressionLossFunction.check_init_estimator {doc}
Make sure estimator has the required fit and predict methods.

        Parameters
        ----------
        estimator : object
            The init estimator to check.
        

## LeastSquaresError {doc}
Loss function for least squares (LS) estimation.
    Terminal regions do not need to be updated for least squares.

    Parameters
    ----------
    n_classes : int
        Number of classes.
    

## LeastSquaresError.__call__ {doc}
Compute the least squares loss.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves).

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## LeastSquaresError.negative_gradient {doc}
Compute half of the negative gradient.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            The target labels.

        raw_predictions : ndarray of shape (n_samples,)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        

## LeastSquaresError.update_terminal_regions {doc}
Least squares does not need to update terminal regions.

        But it has to update the predictions.

        Parameters
        ----------
        tree : tree.Tree
            The tree object.
        X : ndarray of shape (n_samples, n_features)
            The data array.
        y : ndarray of shape (n_samples,)
            The target labels.
        residual : ndarray of shape (n_samples,)
            The residuals (usually the negative gradient).
        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        sample_weight : ndarray of shape (n,)
            The weight of each sample.
        sample_mask : ndarray of shape (n,)
            The sample mask to be used.
        learning_rate : float, default=0.1
            Learning rate shrinks the contribution of each tree by
             ``learning_rate``.
        k : int, default=0
            The index of the estimator being updated.
        

## LeastSquaresError.update_terminal_regions#assign:raw_predictions[:, k] {lead}
update predictions

## LeastAbsoluteError {doc}
Loss function for least absolute deviation (LAD) regression.

    Parameters
    ----------
    n_classes : int
        Number of classes
    

## LeastAbsoluteError.__call__ {doc}
Compute the least absolute error.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves).

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## LeastAbsoluteError.negative_gradient {doc}
Compute the negative gradient.

        1.0 if y - raw_predictions > 0.0 else -1.0

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            The target labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        

## LeastAbsoluteError._update_terminal_region {doc}
LAD updates terminal regions to median estimates.

## HuberLossFunction {doc}
Huber loss function for robust regression.

    M-Regression proposed in Friedman 2001.

    Parameters
    ----------
    alpha : float, default=0.9
        Percentile at which to extract score.

    References
    ----------
    J. Friedman, Greedy Function Approximation: A Gradient Boosting
    Machine, The Annals of Statistics, Vol. 29, No. 5, 2001.
    

## HuberLossFunction.__call__ {doc}
Compute the Huber loss.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## HuberLossFunction.negative_gradient {doc}
Compute the negative gradient.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            The target labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## QuantileLossFunction {doc}
Loss function for quantile regression.

    Quantile regression allows to estimate the percentiles
    of the conditional distribution of the target.

    Parameters
    ----------
    alpha : float, default=0.9
        The percentile.
    

## QuantileLossFunction.__call__ {doc}
Compute the Quantile loss.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## QuantileLossFunction.negative_gradient {doc}
Compute the negative gradient.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            The target labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        

## ClassificationLossFunction {doc}
Base class for classification loss functions.

## ClassificationLossFunction._raw_prediction_to_proba {doc}
Template method to convert raw predictions into probabilities.

        Parameters
        ----------
        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        Returns
        -------
        probas : ndarray of shape (n_samples, K)
            The predicted probabilities.
        

## ClassificationLossFunction._raw_prediction_to_decision {doc}
Template method to convert raw predictions to decisions.

        Parameters
        ----------
        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        Returns
        -------
        encoded_predictions : ndarray of shape (n_samples, K)
            The predicted encoded labels.
        

## ClassificationLossFunction.check_init_estimator {doc}
Make sure estimator has fit and predict_proba methods.

        Parameters
        ----------
        estimator : object
            The init estimator to check.
        

## BinomialDeviance {doc}
Binomial deviance loss function for binary classification.

    Binary classification is a special case; here, we only need to
    fit one tree instead of ``n_classes`` trees.

    Parameters
    ----------
    n_classes : int
        Number of classes.
    

## BinomialDeviance.__init__#call:super().__init__ {lead}
we only need to fit one tree for binary clf.

## BinomialDeviance.init_estimator#return {lead}
return the most common class, taking into account the samples
weights

## BinomialDeviance.__call__ {doc}
Compute the deviance (= 2 * negative log-likelihood).

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## BinomialDeviance.__call__#assign:raw_predictions {lead}
logaddexp(0, v) == log(1.0 + exp(v))

## BinomialDeviance.negative_gradient {doc}
Compute half of the negative gradient.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        

## BinomialDeviance._update_terminal_region {doc}
Make a single Newton-Raphson step.

        our node estimate is given by:

            sum(w * (y - prob)) / sum(w * prob * (1 - prob))

        we take advantage that: y - prob = residual
        

## BinomialDeviance._update_terminal_region#if:abs(denominator) < 1e-150 {lead}
prevents overflow and division by zero

## BinomialDeviance.get_init_raw_predictions#assign:raw_predictions {lead}
log(x / (1 - x)) is the inverse of the sigmoid (expit) function

## MultinomialDeviance {doc}
Multinomial deviance loss function for multi-class classification.

    For multi-class classification we need to fit ``n_classes`` trees at
    each stage.

    Parameters
    ----------
    n_classes : int
        Number of classes.
    

## MultinomialDeviance.__call__ {doc}
Compute the Multinomial deviance.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## MultinomialDeviance.__call__#assign:Y {lead}
create one-hot label encoding

## MultinomialDeviance.negative_gradient {doc}
Compute negative gradient for the ``k``-th class.

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            The target labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.

        k : int, default=0
            The index of the class.
        

## MultinomialDeviance._update_terminal_region {doc}
Make a single Newton-Raphson step.

## MultinomialDeviance._update_terminal_region#if:abs(denominator) < 1e-150 {lead}
prevents overflow and division by zero

## ExponentialLoss {doc}
Exponential loss function for binary classification.

    Same loss as AdaBoost.

    Parameters
    ----------
    n_classes : int
        Number of classes.

    References
    ----------
    Greg Ridgeway, Generalized Boosted Models: A guide to the gbm package, 2007
    

## ExponentialLoss.__init__#call:super().__init__ {lead}
we only need to fit one tree for binary clf.

## ExponentialLoss.__call__ {doc}
Compute the exponential loss

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble.

        sample_weight : ndarray of shape (n_samples,), default=None
            Sample weights.
        

## ExponentialLoss.negative_gradient {doc}
Compute the residual (= negative gradient).

        Parameters
        ----------
        y : ndarray of shape (n_samples,)
            True labels.

        raw_predictions : ndarray of shape (n_samples, K)
            The raw predictions (i.e. values from the tree leaves) of the
            tree ensemble at iteration ``i - 1``.
        

## ExponentialLoss._update_terminal_region#if:abs(denominator) < 1e-150 {lead}
prevents overflow and division by zero

## ExponentialLoss.get_init_raw_predictions#assign:raw_predictions {lead}
according to The Elements of Statistical Learning sec. 10.5, the
minimizer of the exponential loss is .5 * log odds ratio. So this is
the equivalent to .5 * binomial_deviance.get_init_raw_predictions()

## LOSS_FUNCTIONS#key:deviance {lead}
TODO(1.3): Remove deviance

## LOSS_FUNCTIONS#key:deviance {trail}
for both, multinomial and binomial

## LOSS_FUNCTIONS#key:log_loss {trail}
for both, multinomial and binomial
