---
style: plain
---

## RepMatrix {doc}
Matrix implementation based on DomainMatrix as an internal representation.

    The RepMatrix class is a superclass for Matrix, ImmutableMatrix,
    SparseMatrix and ImmutableSparseMatrix which are the main usable matrix
    classes in SymPy. Most methods on this class are simply forwarded to
    DomainMatrix.
    

## RepMatrix._rep {lead}

MatrixBase is the common superclass for all of the usable explicit matrix
classes in SymPy. The idea is that MatrixBase is an abstract class though
and that subclasses will implement the lower-level methods.

RepMatrix is a subclass of MatrixBase that uses DomainMatrix as an
internal representation and delegates lower-level methods to
DomainMatrix. All of SymPy's standard explicit matrix classes subclass
RepMatrix and so use DomainMatrix internally.

A RepMatrix uses an internal DomainMatrix with the domain set to ZZ, QQ
or EXRAW. The EXRAW domain is equivalent to the previous implementation
of Matrix that used Expr for the elements. The ZZ and QQ domains are used
when applicable just because they are compatible with the previous
implementation but are much more efficient. Other domains such as QQ[x]
are not used because they differ from Expr in some way (e.g. automatic
expansion of powers and products).


## RepMatrix.__eq__#if:not isinstance(other, RepMatrix) {lead}
Skip sympify for mutable matrices...

## RepMatrix._unify_element_sympy#if:domain != EXRAW/if:element.is_Integer {lead}
The domain can only be ZZ, QQ or EXRAW

## RepMatrix._unify_element_sympy#if:domain != EXRAW/if:new_domain != domain {lead}
XXX: This converts the domain for all elements in the matrix
which can be slow. This happens e.g. if __setitem__ changes one
element to something that does not fit in the domain

## RepMatrix._eval_has#assign:zhas {lead}
if the matrix has any zeros, see if S.Zero
has the pattern.  If _smat is full length,
the matrix has no zeros.

## MutableRepMatrix {doc}
Mutable matrix based on DomainMatrix as the internal representation

## MutableRepMatrix.is_zero {lead}

MutableRepMatrix is a subclass of RepMatrix that adds/overrides methods
to make the instances mutable. MutableRepMatrix is a superclass for both
MutableDenseMatrix and MutableSparseMatrix.


## MutableRepMatrix._new#if:copy is False/if:len(args) != 3 {lead}
The input was rows, cols, [list].
It should be used directly without creating a copy.

## MutableRepMatrix._new#if:copy is False/else/assign:flat_list/arg:flat_list {trail}
create a shallow copy

## _getitem_RepMatrix#if:isinstance(key, tuple)/else/assign:rows, cols {lead}
Index/slice like a flattened list

## _getitem_RepMatrix#if:isinstance(key, tuple)/else/if:not rows * cols {lead}
Raise the appropriate exception:
