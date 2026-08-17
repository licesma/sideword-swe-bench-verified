---
style: numpy
---

## <module> {doc}
Solvers for Ridge and LogisticRegression using SAG algorithm

## <module>#import:warnings {lead}
Authors: Tom Dupre la Tour <tom.dupre-la-tour@m4x.org>

License: BSD 3 clause

## get_auto_step_size {doc}
Compute automatic step size for SAG solver

    The step size is set to 1 / (alpha_scaled + L + fit_intercept) where L is
    the max sum of squares for over all samples.

    Parameters
    ----------
    max_squared_sum : float
        Maximum squared sum of X over samples.

    alpha_scaled : float
        Constant that multiplies the regularization term, scaled by
        1. / n_samples, the number of samples.

    loss : string, in {"log", "squared"}
        The loss function used in SAG solver.

    fit_intercept : bool
        Specifies if a constant (a.k.a. bias or intercept) will be
        added to the decision function.

    n_samples : int, optional
        Number of rows in X. Useful if is_saga=True.

    is_saga : boolean, optional
        Whether to return step size for the SAGA algorithm or the SAG
        algorithm.

    Returns
    -------
    step_size : float
        Step size used in SAG solver.

    References
    ----------
    Schmidt, M., Roux, N. L., & Bach, F. (2013).
    Minimizing finite sums with the stochastic average gradient
    https://hal.inria.fr/hal-00860051/document

    Defazio, A., Bach F. & Lacoste-Julien S. (2014).
    SAGA: A Fast Incremental Gradient Method With Support
    for Non-Strongly Convex Composite Objectives
    https://arxiv.org/abs/1407.0202
    

## get_auto_step_size#if:loss in ('log', 'multinomial')/elif:loss == 'squared'/assign:L {lead}
inverse Lipschitz constant for squared loss

## get_auto_step_size#if:is_saga/assign:mun {lead}
SAGA theoretical step size is 1/3L or 1 / (2 * (L + mu n))
See Defazio et al. 2014

## get_auto_step_size#if:is_saga/else/assign:step {lead}
SAG theoretical step size is 1/16L but it is recommended to use 1 / L
see http://www.birs.ca//workshops//2014/14w5003/files/schmidt.pdf,
slide 65

## sag_solver#if:max_iter is None {lead}
Ridge default max_iter is None

## sag_solver#assign:alpha_scaled {lead}
As in SGD, the alpha is scaled by n_samples.

## sag_solver#assign:n_classes {lead}
if loss == 'multinomial', y should be label encoded.

## sag_solver#if:sample_weight is None {lead}
initialization

## sag_solver#if:'coef' in warm_start_mem.keys()/else/assign:coef_init {lead}
assume fit_intercept is False

## sag_solver#assign:fit_intercept {lead}
coef_init contains possibly the intercept_init at the end.
Note that Ridge centers the data before fitting, so fit_intercept=False.
