---
style: plain
---

## _sympifyit.deco {lead}
This version of _sympifyit sympifies MutableMatrix objects

## MatrixExpr._iterable {lead}
Should not be considered iterable by the
sympy.core.compatibility.iterable function. Subclass that actually are
iterable (i.e., explicit matrices) should set this to True.

## MatrixExpr.__neg__ {lead}
The following is adapted from the core Expr object

## MatrixExpr.__rdiv__#raises:NotImplementedError {post}
return MatMul(other, Pow(self, S.NegativeOne))

## MatrixExpr.as_coeff_Mul {doc}
Efficiently extract the coefficient of a product. 

## MatrixExpr.__getitem__#if:isinstance(key, tuple) and len(key) == 2/elif:isinstance(key, (SYMPY_INTS, Integer))/assign:rows, cols {lead}
row-wise decomposition of matrix

## MatrixExpr.__getitem__#if:isinstance(key, tuple) and len(key) == 2/elif:isinstance(key, (SYMPY_INTS, Integer))/if:not isinstance(cols, Integer) {lead}
allow single indexing if number of columns is known

## MatrixSymbol._eval_subs#assign:shape {lead}
only do substitutions in shape
