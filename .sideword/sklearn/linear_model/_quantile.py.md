---
style: numpy
---

## <module>#import:warnings {lead}
Authors: David Dale <dale.david@mail.ru>
         Christian Lorentzen <lorentzen.ch@gmail.com>
License: BSD 3 clause

## QuantileRegressor.fit {doc}
Fit the model according to the given training data.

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
            Returns self.
        

## QuantileRegressor.fit#if:self.fit_intercept~1/assign:n_params {post}
Note that centering y and X with _preprocess_data does not work
for quantile regression.

## QuantileRegressor.fit#assign:alpha {lead}
The objective is defined as 1/n * sum(pinball loss) + alpha * L1.
So we rescale the penalty term, which is equivalent.

## QuantileRegressor.fit#if:self.solver_options is None and solver == "interior-point" {lead}
make default solver more stable

## QuantileRegressor.fit#assign:indices {lead}
After rescaling alpha, the minimization problem is
    min sum(pinball loss) + alpha * L1
Use linear programming formulation of quantile regression
    min_x c x
          A_eq x = b_eq
               0 <= x
x = (s0, s, t0, t, u, v) = slack variables >= 0
intercept = s0 - t0
coef = s - t
c = (0, alpha * 1_p, 0, alpha * 1_p, quantile * 1_n, (1-quantile) * 1_n)
residual = y - X@coef - intercept = u - v
A_eq = (1_n, X, -1_n, -X, diag(1_n), -diag(1_n))
b_eq = y
p = n_features
n = n_samples
1_n = vector of length n with entries equal one
see https://stats.stackexchange.com/questions/384909/

Filtering out zero sample weights from the beginning makes life
easier for the linprog solver.

## QuantileRegressor.fit#assign:n_indices/arg:indices {trail}
use n_mask instead of n_samples

## QuantileRegressor.fit#if:self.fit_intercept~2/assign:c[0] {lead}
do not penalize the intercept

## QuantileRegressor.fit#if:solver in ["highs", "highs-ds", "highs-ipm"]/assign:eye {lead}
Note that highs methods always use a sparse CSC memory layout internally,
even for optimization problems parametrized using dense numpy arrays.
Therefore, we work with CSC matrices as early as possible to limit
unnecessary repeated memory copies.

## QuantileRegressor.fit#assign:params {lead}
positive slack - negative slack
solution is an array with (params_pos, params_neg, u, v)
