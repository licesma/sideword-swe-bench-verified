---
style: plain
---

## ElementwiseApplyFunction.func#param:self {post}
This strange construction is required by the assumptions:
(.func needs to be a class)

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/assign:iscolumn {lead}
Vector:

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/for:i in lr {lead}
TODO: check which axis is not 1

## ElementwiseApplyFunction._eval_derivative_matrix_lines.mul {lead}
TODO: check if pointers point to two different lines:

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr {lead}
Matrix case:

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr/assign:i.first_pointer {lead~1}
TODO: replace the expressions above with the following:
subexpr = ExprBuilder(

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr/assign:subexpr2 {post}
get_recognize([(1, 2, 8), (5, 6, 9)]),
[ptr1, newptr1, ptr2, newptr2, ewdiff]

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr/assign:i.first_pointer {lead~2}
)
... = recognize_matrix_expression(subexpr.build()).doit()

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr/assign:i._second_pointer_index {post}
TODO: check if pointers point to two different lines:

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr/assign:l {lead}
Unify lines:

## ElementwiseApplyFunction._eval_derivative_matrix_lines#if:1 in x.shape/else/for:i in lr/assign:i._lines {lead}
TODO: check nested fucntions, e.g. log(sin(...)), the second function should be a scalar one.
