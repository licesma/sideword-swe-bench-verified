---
style: plain
---

## MatPow._entry#if:isinstance(A, MatPow)/if:not A.base.is_square {lead}
We still have a MatPow, make an explicit MatMul out of it.

## MatPow._entry#if:isinstance(A, MatPow)/if:not A.base.is_square/else {lead}
elif A.exp.is_Integer and self.exp.is_negative:
Note: possible future improvement: in principle we can take
positive powers of the inverse, but carefully avoid recursion,
perhaps by adding `_entry` to Inverse (as it is our subclass).
T = A.base.as_explicit().inverse()
A = MatMul(*[T for k in range(-A.exp)])

## MatPow._entry#if:isinstance(A, MatPow)/if:not A.base.is_square/else/import:sympy.matrices.expressions.matexpr {lead}
Leave the expression unevaluated:

## MatPow.doit#while:isinstance(base, MatPow) {lead}
combine all powers, e.g. (A**2)**3 = A**6

## MatPow.doit#if:exp.is_zero and base.is_square/elif:exp is S(-1) and base.is_square {lead}
Note: just evaluate cases we know, return unevaluated on others.
E.g., MatrixSymbol('x', n, m) to power 0 is not an error.
