---
style: plain
---

## MatPow._entry#if:isinstance(A, MatPow)/if:A.exp.is_Integer and A.exp.is_positive {lead}
We still have a MatPow, make an explicit MatMul out of it.

## MatPow._entry#if:isinstance(A, MatPow)/if:A.exp.is_Integer and A.exp.is_positive/else/import:sympy.matrices.expressions.matexpr {lead}
Leave the expression unevaluated:

## MatPow.doit#while:isinstance(base, MatPow) {lead}
combine all powers, e.g. (A ** 2) ** 3 -> A ** 6

## MatPow.doit#if:isinstance(base, MatrixBase)/return {lead}
Delegate

## MatPow.doit#if:exp == S.One {lead}
Handle simple cases so that _eval_power() in MatrixExpr sub-classes can ignore them
