---
style: numpy
---

## <module> {doc}

Generalized Linear Models with Exponential Dispersion Family


## <module>#import:numbers {lead}
Author: Christian Lorentzen <lorentzen.ch@gmail.com>
some parts and tricks stolen from other sklearn files.
License: BSD 3 clause

## _GeneralizedLinearRegressor {doc}
Regression via a penalized Generalized Linear Model (GLM).

    GLMs based on a reproductive Exponential Dispersion Model (EDM) aim at fitting and
    predicting the mean of the target y as y_pred=h(X*w) with coefficients w.
    Therefore, the fit minimizes the following objective function with L2 priors as
    regularizer::

        1/(2*sum(s_i)) * sum(s_i * deviance(y_i, h(x_i*w)) + 1/2 * alpha * ||w||_2^2

    with inverse link function h, s=sample_weight and per observation (unit) deviance
    deviance(y_i, h(x_i*w)). Note that for an EDM, 1/2 * deviance is the negative
    log-likelihood up to a constant (in w) term.
    The parameter ``alpha`` corresponds to the lambda parameter in glmnet.

    Instead of implementing the EDM family and a link function separately, we directly
    use the loss functions `from sklearn._loss` which have the link functions included
    in them for performance reasons. We pick the loss functions that implement
    (1/2 times) EDM deviances.

    Read more in the :ref:`User Guide <Generalized_linear_models>`.

    .. versionadded:: 0.23

    Parameters
    ----------
    alpha : float, default=1
        Constant that multiplies the penalty term and thus determines the
        regularization strength. ``alpha = 0`` is equivalent to unpenalized
        GLMs. In this case, the design matrix `X` must have full column rank
        (no collinearities).
        Values must be in the range `[0.0, inf)`.

    fit_intercept : bool, default=True
        Specifies if a constant (a.k.a. bias or intercept) should be
        added to the linear predictor (X @ coef + intercept).

    solver : {'lbfgs', 'newton-cholesky'}, default='lbfgs'
        Algorithm to use in the optimization problem:

        'lbfgs'
            Calls scipy's L-BFGS-B optimizer.

        'newton-cholesky'
            Uses Newton-Raphson steps (in arbitrary precision arithmetic equivalent to
            iterated reweighted least squares) with an inner Cholesky based solver.
            This solver is a good choice for `n_samples` >> `n_features`, especially
            with one-hot encoded categorical features with rare categories. Be aware
            that the memory usage of this solver has a quadratic dependency on
            `n_features` because it explicitly computes the Hessian matrix.

            .. versionadded:: 1.2

    max_iter : int, default=100
        The maximal number of iterations for the solver.
        Values must be in the range `[1, inf)`.

    tol : float, default=1e-4
        Stopping criterion. For the lbfgs solver,
        the iteration will stop when ``max{|g_j|, j = 1, ..., d} <= tol``
        where ``g_j`` is the j-th component of the gradient (derivative) of
        the objective function.
        Values must be in the range `(0.0, inf)`.

    warm_start : bool, default=False
        If set to ``True``, reuse the solution of the previous call to ``fit``
        as initialization for ``coef_`` and ``intercept_``.

    verbose : int, default=0
        For the lbfgs solver set verbose to any positive number for verbosity.
        Values must be in the range `[0, inf)`.

    Attributes
    ----------
    coef_ : array of shape (n_features,)
        Estimated coefficients for the linear predictor (`X @ coef_ +
        intercept_`) in the GLM.

    intercept_ : float
        Intercept (a.k.a. bias) added to linear predictor.

    n_iter_ : int
        Actual number of iterations used in the solver.

    _base_loss : BaseLoss, default=HalfSquaredError()
        This is set during fit via `self._get_loss()`.
        A `_base_loss` contains a specific loss function as well as the link
        function. The loss to be minimized specifies the distributional assumption of
        the GLM, i.e. the distribution from the EDM. Here are some examples:

        =======================  ========  ==========================
        _base_loss               Link      Target Domain
        =======================  ========  ==========================
        HalfSquaredError         identity  y any real number
        HalfPoissonLoss          log       0 <= y
        HalfGammaLoss            log       0 < y
        HalfTweedieLoss          log       dependend on tweedie power
        HalfTweedieLossIdentity  identity  dependend on tweedie power
        =======================  ========  ==========================

        The link function of the GLM, i.e. mapping from linear predictor
        `X @ coeff + intercept` to prediction `y_pred`. For instance, with a log link,
        we have `y_pred = exp(X @ coeff + intercept)`.
    

## _GeneralizedLinearRegressor._parameter_constraints {lead}
We allow for NewtonSolver classes for the "solver" parameter but do not
make them public in the docstrings. This facilitates testing and
benchmarking.

## _GeneralizedLinearRegressor.fit {doc}
Fit a Generalized Linear Model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights.

        Returns
        -------
        self : object
            Fitted model.
        

## _GeneralizedLinearRegressor.fit#if:self.solver == "lbfgs"~1 {lead}
required by losses

## _GeneralizedLinearRegressor.fit#if:self.solver == "lbfgs"~1/assign:loss_dtype {lead}
lbfgs will force coef and therefore raw_prediction to be float64. The
base_loss needs y, X @ coef and sample_weight all of same dtype
(and contiguous).

## _GeneralizedLinearRegressor.fit#assign:sample_weight~1 {lead}
TODO: We could support samples_weight=None as the losses support it.
Note that _check_sample_weight calls check_array(order="C") required by
losses.

## _GeneralizedLinearRegressor.fit#assign:sample_weight~2 {lead~1}
TODO: if alpha=0 check that X is not rank deficient

## _GeneralizedLinearRegressor.fit#assign:sample_weight~2 {lead~2}
IMPORTANT NOTE: Rescaling of sample_weight:
We want to minimize
    obj = 1/(2*sum(sample_weight)) * sum(sample_weight * deviance)
        + 1/2 * alpha * L2,
with
    deviance = 2 * loss.
The objective is invariant to multiplying sample_weight by a constant. We
choose this constant such that sum(sample_weight) = 1. Thus, we end up with
    obj = sum(sample_weight * loss) + 1/2 * alpha * L2.
Note that LinearModelLoss.loss() computes sum(sample_weight * loss).

## _GeneralizedLinearRegressor.fit#if:self.warm_start and hasattr(self, "coef_")/if:self.fit_intercept/assign:coef {lead}
LinearModelLoss needs intercept at the end of coefficient array.

## _GeneralizedLinearRegressor.fit#if:self.solver == "lbfgs"~2 {lead}
Algorithms for optimization:
Note again that our losses implement 1/2 * deviance.

## _GeneralizedLinearRegressor.fit#if:self.solver == "lbfgs"~2/assign:opt_res/arg:options/key:maxls {trail}
default is 20

## _GeneralizedLinearRegressor.fit#if:self.solver == "lbfgs"~2/assign:opt_res/arg:options/key:ftol {lead}
The constant 64 was found empirically to pass the test suite.
The point is that ftol is very small, but a bit larger than
machine precision for float64, which is the dtype used by lbfgs.

## _GeneralizedLinearRegressor.fit#if:self.fit_intercept/else/assign:self.intercept_ {lead}
set intercept to zero as the other linear models do

## _GeneralizedLinearRegressor._linear_predictor {doc}
Compute the linear_predictor = `X @ coef_ + intercept_`.

        Note that we often use the term raw_prediction instead of linear predictor.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Samples.

        Returns
        -------
        y_pred : array of shape (n_samples,)
            Returns predicted values of linear predictor.
        

## _GeneralizedLinearRegressor.predict {doc}
Predict using GLM with feature matrix X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Samples.

        Returns
        -------
        y_pred : array of shape (n_samples,)
            Returns predicted values.
        

## _GeneralizedLinearRegressor.predict#assign:raw_prediction {lead}
check_array is done in _linear_predictor

## _GeneralizedLinearRegressor.score {doc}
Compute D^2, the percentage of deviance explained.

        D^2 is a generalization of the coefficient of determination R^2.
        R^2 uses squared error and D^2 uses the deviance of this GLM, see the
        :ref:`User Guide <regression_metrics>`.

        D^2 is defined as
        :math:`D^2 = 1-\\frac{D(y_{true},y_{pred})}{D_{null}}`,
        :math:`D_{null}` is the null deviance, i.e. the deviance of a model
        with intercept alone, which corresponds to :math:`y_{pred} = \\bar{y}`.
        The mean :math:`\\bar{y}` is averaged by sample_weight.
        Best possible score is 1.0 and it can be negative (because the model
        can be arbitrarily worse).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Test samples.

        y : array-like of shape (n_samples,)
            True values of target.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights.

        Returns
        -------
        score : float
            D^2 of self.predict(X) w.r.t. y.
        

## _GeneralizedLinearRegressor.score#assign:raw_prediction {lead}
TODO: Adapt link to User Guide in the docstring, once
https://github.com/scikit-learn/scikit-learn/pull/22118 is merged.

Note, default score defined in RegressorMixin is R^2 score.
TODO: make D^2 a score function in module metrics (and thereby get
      input validation and so on)

## _GeneralizedLinearRegressor.score#assign:raw_prediction/arg:X {trail}
validates X

## _GeneralizedLinearRegressor.score#assign:y {lead}
required by losses

## _GeneralizedLinearRegressor.score#if:sample_weight is not None~1/assign:sample_weight {lead}
Note that _check_sample_weight calls check_array(order="C") required by
losses.

## _GeneralizedLinearRegressor.score#assign:constant {lead}
Note that constant_to_optimal_zero is already multiplied by sample_weight.

## _GeneralizedLinearRegressor.score#assign:deviance {lead}
Missing factor of 2 in deviance cancels out.

## _GeneralizedLinearRegressor._more_tags#try/assign:base_loss {lead}
Create instance of BaseLoss if fit wasn't called yet. This is necessary as
TweedieRegressor might set the used loss during fit different from
self._base_loss.

## _GeneralizedLinearRegressor._more_tags#try/except:(ValueError, AttributeError, TypeError)/return {lead}
This happens when the link or power parameter of TweedieRegressor is
invalid. We fallback on the default tags in that case.

## _GeneralizedLinearRegressor._get_loss {doc}
This is only necessary because of the link and power arguments of the
        TweedieRegressor.

        Note that we do not need to pass sample_weight to the loss class as this is
        only needed to set loss.constant_hessian on which GLMs do not rely.
        

## _GeneralizedLinearRegressor.family#decorator:deprecated {lead}
TODO(1.3): remove

## _GeneralizedLinearRegressor.family {doc}
Ensure backward compatibility for the time of deprecation.

        .. deprecated:: 1.1
            Will be removed in 1.3
        

## TweedieRegressor._get_loss#if:self.link == "auto"/if:self.power <= 0/return {lead}
identity link

## TweedieRegressor._get_loss#if:self.link == "auto"/if:self.power <= 0/else/return {lead}
log link
