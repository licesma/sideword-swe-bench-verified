---
style: plain
---

## <module> {doc}


Module for the DomainMatrix class.

A DomainMatrix represents a matrix with elements that are in a particular
Domain. Each DomainMatrix internally wraps a DDM which is used for the
lower-level operations. The idea is that the DomainMatrix class provides the
convenience routines for converting between Expr and the poly domains as well
as unifying matrices with different domains.



## DomainMatrix.__new__ {doc}

        Creates a :py:class:`~.DomainMatrix`.

        Parameters
        ==========

        rows : Represents elements of DomainMatrix as list of lists
        shape : Represents dimension of DomainMatrix
        domain : Represents :py:class:`~.Domain` of DomainMatrix

        Raises
        ======

        TypeError
            If any of rows, shape and domain are not provided

        

## DomainMatrix._unify_domain {doc}
Convert matrices to a common domain

## DomainMatrix._unify_fmt {doc}
Convert matrices to the same format.

        If all matrices have the same format, then return unmodified.
        Otherwise convert both to the preferred format given as *fmt* which
        should be 'dense' or 'sparse'.
        

## DomainMatrix.transpose {doc}
Matrix transpose of ``self``

## DomainMatrix.is_upper {doc}

        Says whether this matrix is upper-triangular. True can be returned
        even if the matrix is not square.
        

## DomainMatrix.is_lower {doc}

        Says whether this matrix is lower-triangular. True can be returned
        even if the matrix is not square.
        

## DomainMatrix.__mul__ {doc}
A * B

## DomainMatrix.__pow__ {doc}
A ** n

## DomainMatrix.__truediv__ {doc}
 Method for Scalar Divison

## DomainMatrix._solve#if:A.shape[0] != b.shape[0] {lead}
XXX: Not sure about this method or its signature. It is just created
because it is needed by the holonomic module.
