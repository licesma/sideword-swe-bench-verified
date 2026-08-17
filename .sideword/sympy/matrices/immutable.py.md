---
style: plain
---

## ImmutableDenseMatrix._iterable {lead}
MatrixExpr is set as NotIterable, but we want explicit matrices to be
iterable

## ImmutableDenseMatrix._new#if:kwargs.get('copy', True) is False/else/assign:flat_list/arg:flat_list {trail}
create a shallow copy

## ImmutableDenseMatrix._mat#return {lead}
self.args[2] is a Tuple.  Access to the elements
of a tuple are significantly faster than Tuple,
so return the internal tuple.

## ImmutableDenseMatrix._eval_Eq {doc}
Helper method for Equality with matrices.

        Relational automatically converts matrices to ImmutableDenseMatrix
        instances, so this method only applies here.  Returns True if the
        matrices are definitively the same, False if they are definitively
        different, and None if undetermined (e.g. if they contain Symbols).
        Returning None triggers default handling of Equalities.

        

## ImmutableDenseMatrix._eval_extract#assign:mat {lead}
self._mat is a Tuple.  It is slightly faster to index a
tuple over a Tuple, so grab the internal tuple directly

## <module>#assign:ImmutableDenseMatrix.is_zero {lead}
This is included after the class definition as a workaround for issue 7213.
See https://github.com/sympy/sympy/issues/7213
the object is non-zero
See https://github.com/sympy/sympy/issues/7213

## ImmutableMatrix {lead}
make sure ImmutableDenseMatrix is aliased as ImmutableMatrix
