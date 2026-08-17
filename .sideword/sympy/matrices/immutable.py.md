---
style: plain
---

## ImmutableRepMatrix {doc}
Immutable matrix based on RepMatrix

    Uses DomainMAtrix as the internal representation.
    

## ImmutableRepMatrix.__new__ {lead}

This is a subclass of RepMatrix that adds/overrides some methods to make
the instances Basic and immutable. ImmutableRepMatrix is a superclass for
both ImmutableDenseMatrix and ImmutableSparseMatrix.


## ImmutableDenseMatrix._iterable {lead}
MatrixExpr is set as NotIterable, but we want explicit matrices to be
iterable

## ImmutableDenseMatrix._new#if:kwargs.get('copy', True) is False/else/assign:flat_list/arg:flat_list {trail}
create a shallow copy

## ImmutableMatrix {lead}
make sure ImmutableDenseMatrix is aliased as ImmutableMatrix

## _eval_is_eq {doc}
Helper method for Equality with matrices.sympy.

    Relational automatically converts matrices to ImmutableDenseMatrix
    instances, so this method only applies here.  Returns True if the
    matrices are definitively the same, False if they are definitively
    different, and None if undetermined (e.g. if they contain Symbols).
    Returning None triggers default handling of Equalities.

    
