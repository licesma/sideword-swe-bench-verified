---
style: plain
---

## ArrayDerivative._dispatch_eval_derivative_n_times#param:cls {post}
Evaluate the derivative `n` times.  If
`_eval_derivative_n_times` is not overridden by the current
object, the default in `Basic` will call a loop over
`_eval_derivative`:

## ArrayDerivative._dispatch_eval_derivative_n_times#if:expr.is_scalar {lead}
TODO: this could be done with multiple-dispatching:

## ArrayDerivative._dispatch_eval_derivative_n_times#if:expr.is_scalar/if:isinstance(v, MatrixCommon)/elif:v.is_scalar/return {lead}
scalar by scalar has a special

## ArrayDerivative._dispatch_eval_derivative_n_times#if:expr.is_scalar/else/if:isinstance(expr, MatrixCommon) or isinstance(expr, MatrixCommon) {lead}
Both `expr` and `v` are some array/matrix type:

## ArrayDerivative._dispatch_eval_derivative_n_times#if:expr.is_scalar/else/if:isinstance(expr, MatrixCommon) or isinstance(expr, MatrixCommon)/elif:isinstance(expr, MatrixExpr) or isinstance(v, MatrixExpr)/return {lead}
if one expression is a symbolic matrix expression while the other isn't, don't evaluate:
