---
style: plain
---

## ImmutableDenseMatrix._iterable {lead}
MatrixExpr is set as NotIterable, but we want explicit matrices to be
iterable

## ImmutableDenseMatrix._new#if:kwargs.get('copy', True) is False/else/assign:flat_list/arg:flat_list {trail}
create a shallow copy

## ImmutableDenseMatrix._eval_extract#assign:mat {lead}
self._mat is a Tuple.  It is slightly faster to index a
tuple over a Tuple, so grab the internal tuple directly

## ImmutableMatrix {lead}
make sure ImmutableDenseMatrix is aliased as ImmutableMatrix

## _eval_is_eq {doc}
Helper method for Equality with matrices.sympy.

    Relational automatically converts matrices to ImmutableDenseMatrix
    instances, so this method only applies here.  Returns True if the
    matrices are definitively the same, False if they are definitively
    different, and None if undetermined (e.g. if they contain Symbols).
    Returning None triggers default handling of Equalities.

    
