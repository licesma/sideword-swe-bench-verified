---
style: numpy
---

## <module> {doc}

Loss functions for linear models with raw_prediction = X @ coef


## LinearModelLoss {doc}
General class for loss functions with raw_prediction = X @ coef + intercept.

    Note that raw_prediction is also known as linear predictor.

    The loss is the sum of per sample losses and includes a term for L2
    regularization::

        loss = sum_i s_i loss(y_i, X_i @ coef + intercept)
               + 1/2 * l2_reg_strength * ||coef||_2^2

    with sample weights s_i=1 if sample_weight=None.

    Gradient and hessian, for simplicity without intercept, are::

        gradient = X.T @ loss.gradient + l2_reg_strength * coef
        hessian = X.T @ diag(loss.hessian) @ X + l2_reg_strength * identity

    Conventions:
        if fit_intercept:
            n_dof =  n_features + 1
        else:
            n_dof = n_features

        if base_loss.is_multiclass:
            coef.shape = (n_classes, n_dof) or ravelled (n_classes * n_dof,)
        else:
            coef.shape = (n_dof,)

        The intercept term is at the end of the coef array:
        if base_loss.is_multiclass:
            if coef.shape (n_classes, n_dof):
                intercept = coef[:, -1]
            if coef.shape (n_classes * n_dof,)
                intercept = coef[n_features::n_dof] = coef[(n_dof-1)::n_dof]
            intercept.shape = (n_classes,)
        else:
            intercept = coef[-1]

    Note: If coef has shape (n_classes * n_dof,), the 2d-array can be reconstructed as

        coef.reshape((n_classes, -1), order="F")

    The option order="F" makes coef[:, i] contiguous. This, in turn, makes the
    coefficients without intercept, coef[:, :-1], contiguous and speeds up
    matrix-vector computations.

    Note: If the average loss per sample is wanted instead of the sum of the loss per
    sample, one can simply use a rescaled sample_weight such that
    sum(sample_weight) = 1.

    Parameters
    ----------
    base_loss : instance of class BaseLoss from sklearn._loss.
    fit_intercept : bool
    

## LinearModelLoss.init_zero_coef {doc}
Allocate coef of correct shape with zeros.

        Parameters:
        -----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.
        dtype : data-type, default=None
            Overrides the data type of coef. With dtype=None, coef will have the same
            dtype as X.

        Returns
        -------
        coef : ndarray of shape (n_dof,) or (n_classes, n_dof)
            Coefficients of a linear model.
        

## LinearModelLoss.weight_intercept {doc}
Helper function to get coefficients and intercept.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").

        Returns
        -------
        weights : ndarray of shape (n_features,) or (n_classes, n_features)
            Coefficients without intercept term.
        intercept : float or ndarray of shape (n_classes,)
            Intercept terms.
        

## LinearModelLoss.weight_intercept#if:not self.base_loss.is_multiclass/else/if:coef.ndim == 1 {lead}
reshape to (n_classes, n_dof)

## LinearModelLoss.weight_intercept_raw {doc}
Helper function to get coefficients, intercept and raw_prediction.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.

        Returns
        -------
        weights : ndarray of shape (n_features,) or (n_classes, n_features)
            Coefficients without intercept term.
        intercept : float or ndarray of shape (n_classes,)
            Intercept terms.
        raw_prediction : ndarray of shape (n_samples,) or \
            (n_samples, n_classes)
        

## LinearModelLoss.weight_intercept_raw#if:not self.base_loss.is_multiclass/else/assign:raw_prediction {lead}
weights has shape (n_classes, n_dof)

## LinearModelLoss.weight_intercept_raw#if:not self.base_loss.is_multiclass/else/assign:raw_prediction {trail}
ndarray, likely C-contiguous

## LinearModelLoss.l2_penalty {doc}
Compute L2 penalty term l2_reg_strength/2 *||w||_2^2.

## LinearModelLoss.loss {doc}
Compute the loss as sum over point-wise losses.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.
        y : contiguous array of shape (n_samples,)
            Observed, true target values.
        sample_weight : None or contiguous array of shape (n_samples,), default=None
            Sample weights.
        l2_reg_strength : float, default=0.0
            L2 regularization strength
        n_threads : int, default=1
            Number of OpenMP threads to use.
        raw_prediction : C-contiguous array of shape (n_samples,) or array of \
            shape (n_samples, n_classes)
            Raw prediction values (in link space). If provided, these are used. If
            None, then raw_prediction = X @ coef + intercept is calculated.

        Returns
        -------
        loss : float
            Sum of losses per sample plus penalty.
        

## LinearModelLoss.loss_gradient {doc}
Computes the sum of loss and gradient w.r.t. coef.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.
        y : contiguous array of shape (n_samples,)
            Observed, true target values.
        sample_weight : None or contiguous array of shape (n_samples,), default=None
            Sample weights.
        l2_reg_strength : float, default=0.0
            L2 regularization strength
        n_threads : int, default=1
            Number of OpenMP threads to use.
        raw_prediction : C-contiguous array of shape (n_samples,) or array of \
            shape (n_samples, n_classes)
            Raw prediction values (in link space). If provided, these are used. If
            None, then raw_prediction = X @ coef + intercept is calculated.

        Returns
        -------
        loss : float
            Sum of losses per sample plus penalty.

        gradient : ndarray of shape coef.shape
             The gradient of the loss.
        

## LinearModelLoss.loss_gradient#if:not self.base_loss.is_multiclass/else/assign:grad[:, :n_features] {lead}
grad_pointwise.shape = (n_samples, n_classes)

## LinearModelLoss.gradient {doc}
Computes the gradient w.r.t. coef.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.
        y : contiguous array of shape (n_samples,)
            Observed, true target values.
        sample_weight : None or contiguous array of shape (n_samples,), default=None
            Sample weights.
        l2_reg_strength : float, default=0.0
            L2 regularization strength
        n_threads : int, default=1
            Number of OpenMP threads to use.
        raw_prediction : C-contiguous array of shape (n_samples,) or array of \
            shape (n_samples, n_classes)
            Raw prediction values (in link space). If provided, these are used. If
            None, then raw_prediction = X @ coef + intercept is calculated.

        Returns
        -------
        gradient : ndarray of shape coef.shape
             The gradient of the loss.
        

## LinearModelLoss.gradient#if:not self.base_loss.is_multiclass/else/assign:grad[:, :n_features] {lead}
gradient.shape = (n_samples, n_classes)

## LinearModelLoss.gradient_hessian {doc}
Computes gradient and hessian w.r.t. coef.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.
        y : contiguous array of shape (n_samples,)
            Observed, true target values.
        sample_weight : None or contiguous array of shape (n_samples,), default=None
            Sample weights.
        l2_reg_strength : float, default=0.0
            L2 regularization strength
        n_threads : int, default=1
            Number of OpenMP threads to use.
        gradient_out : None or ndarray of shape coef.shape
            A location into which the gradient is stored. If None, a new array
            might be created.
        hessian_out : None or ndarray
            A location into which the hessian is stored. If None, a new array
            might be created.
        raw_prediction : C-contiguous array of shape (n_samples,) or array of \
            shape (n_samples, n_classes)
            Raw prediction values (in link space). If provided, these are used. If
            None, then raw_prediction = X @ coef + intercept is calculated.

        Returns
        -------
        gradient : ndarray of shape coef.shape
             The gradient of the loss.

        hessian : ndarray
            Hessian matrix.

        hessian_warning : bool
            True if pointwise hessian has more than half of its elements non-positive.
        

## LinearModelLoss.gradient_hessian#assign:hessian_warning {lead}
For non-canonical link functions and far away from the optimum, the pointwise
hessian can be negative. We take care that 75% ot the hessian entries are
positive.

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:gradient_out is None {lead}
gradient

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:hessian_out is None {lead}
hessian

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:hessian_warning/return {lead}
Exit early without computing the hessian.

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:sparse.issparse(X) {lead}
TODO: This "sandwich product", X' diag(W) X, is the main computational
bottleneck for solvers. A dedicated Cython routine might improve it
exploiting the symmetry (as opposed to, e.g., BLAS gemm).

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:sparse.issparse(X)/else/assign:WX {lead}
np.einsum may use less memory but the following, using BLAS matrix
multiplication (gemm), is by far faster.

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:l2_reg_strength > 0/assign:hess.reshape(-1)[ : (n_features * n_dof) : (n_dof + 1) ] {lead}
The L2 penalty enters the Hessian on the diagonal only. To add those
terms, we use a flattened view on the array.

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/if:self.fit_intercept~2/assign:Xh {lead}
With intercept included as added column to X, the hessian becomes
hess = (X, 1)' @ diag(h) @ (X, 1)
     = (X' @ diag(h) @ X, X' @ h)
       (           h @ X, sum(h))
The left upper part has already been filled, it remains to compute
the last row and the last column.

## LinearModelLoss.gradient_hessian#if:not self.base_loss.is_multiclass/else/raise:NotImplementedError {lead}
Here we may safely assume HalfMultinomialLoss aka categorical
cross-entropy.

## LinearModelLoss.gradient_hessian_product {doc}
Computes gradient and hessp (hessian product function) w.r.t. coef.

        Parameters
        ----------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Coefficients of a linear model.
            If shape (n_classes * n_dof,), the classes of one feature are contiguous,
            i.e. one reconstructs the 2d-array via
            coef.reshape((n_classes, -1), order="F").
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.
        y : contiguous array of shape (n_samples,)
            Observed, true target values.
        sample_weight : None or contiguous array of shape (n_samples,), default=None
            Sample weights.
        l2_reg_strength : float, default=0.0
            L2 regularization strength
        n_threads : int, default=1
            Number of OpenMP threads to use.

        Returns
        -------
        gradient : ndarray of shape coef.shape
             The gradient of the loss.

        hessp : callable
            Function that takes in a vector input of shape of gradient and
            and returns matrix-vector product with hessian.
        

## LinearModelLoss.gradient_hessian_product#if:not self.base_loss.is_multiclass/assign:hessian_sum {lead}
Precompute as much as possible: hX, hX_sum and hessian_sum

## LinearModelLoss.gradient_hessian_product#if:not self.base_loss.is_multiclass/if:self.fit_intercept~2/assign:hX_sum~1 {lead}
Calculate the double derivative with respect to intercept.
Note: In case hX is sparse, hX.sum is a matrix object.

## LinearModelLoss.gradient_hessian_product#if:not self.base_loss.is_multiclass/if:self.fit_intercept~2/assign:hX_sum~2 {lead}
prevent squeezing to zero-dim array if n_features == 1

## LinearModelLoss.gradient_hessian_product.hessp~1 {lead}
With intercept included and l2_reg_strength = 0, hessp returns
res = (X, 1)' @ diag(h) @ (X, 1) @ s
    = (X, 1)' @ (hX @ s[:n_features], sum(h) * s[-1])
res[:n_features] = X' @ hX @ s[:n_features] + sum(h) * s[-1]
res[-1] = 1' @ hX @ s[:n_features] + sum(h) * s[-1]

## LinearModelLoss.gradient_hessian_product#if:not self.base_loss.is_multiclass/else/assign:grad_pointwise, proba {lead}
Here we may safely assume HalfMultinomialLoss aka categorical
cross-entropy.
HalfMultinomialLoss computes only the diagonal part of the hessian, i.e.
diagonal in the classes. Here, we want the matrix-vector product of the
full hessian. Therefore, we call gradient_proba.

## LinearModelLoss.gradient_hessian_product.hessp~2 {lead}
Full hessian-vector product, i.e. not only the diagonal part of the
hessian. Derivation with some index battle for input vector s:
  - sample index i
  - feature indices j, m
  - class indices k, l
  - 1_{k=l} is one if k=l else 0
  - p_i_k is the (predicted) probability that sample i belongs to class k
    for all i: sum_k p_i_k = 1
  - s_l_m is input vector for class l and feature m
  - X' = X transposed

Note: Hessian with dropping most indices is just:
      X' @ p_k (1(k=l) - p_l) @ X

result_{k j} = sum_{i, l, m} Hessian_{i, k j, m l} * s_l_m
  = sum_{i, l, m} (X')_{ji} * p_i_k * (1_{k=l} - p_i_l)
                  * X_{im} s_l_m
  = sum_{i, m} (X')_{ji} * p_i_k
               * (X_{im} * s_k_m - sum_l p_i_l * X_{im} * s_l_m)


## LinearModelLoss.gradient_hessian_product.hessp~2#assign:s/arg:(n_classes, -1)/item:n_classes {trail}
shape = (n_classes, n_dof)

## LinearModelLoss.gradient_hessian_product.hessp~2#if:self.fit_intercept~1/assign:s/item:: {trail}
shape = (n_classes, n_features)

## LinearModelLoss.gradient_hessian_product.hessp~2#assign:tmp~1 {trail}
X_{im} * s_k_m

## LinearModelLoss.gradient_hessian_product.hessp~2#assign:tmp~2/arg:axis {trail}
- sum_l ..

## LinearModelLoss.gradient_hessian_product.hessp~2#assign:tmp~3 {trail}
* p_i_k

## LinearModelLoss.gradient_hessian_product.hessp~2#assign:hess_prod {lead}
hess_prod = empty_like(grad), but we ravel grad below and this
function is run after that.
