---
style: plain
---

## ElementwiseApplyFunction.__new__#if:expr.shape == (1, 1)/assign:ret {lead}
Check if the function returns a matrix, in that case, just apply
the function instead of creating an ElementwiseApplyFunc object:

## ElementwiseApplyFunction.doit#if:isinstance(function, Lambda) and function.is_identity/return {lead}
This is a Lambda containing the identity function.

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/assign:iscolumn {lead}
Vector:

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr {lead}
Matrix case:
