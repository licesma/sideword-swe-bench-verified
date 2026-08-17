---
style: plain
---

## <module> {doc}


Module to define exceptions to be used in sympy.polys.matrices modules and
classes.

Ideally all exceptions raised in these modules would be defined and documented
here and not e.g. imported from matrices. Also ideally generic exceptions like
ValueError/TypeError would not be raised anywhere.



## DMError {doc}
Base class for errors raised by DomainMatrix

## DMBadInputError {doc}
list of lists is inconsistent with shape

## DMDomainError {doc}
domains do not match

## DMNotAField {doc}
domain is not a field

## DMFormatError {doc}
mixed dense/sparse not supported

## DMNonInvertibleMatrixError {doc}
The matrix in not invertible

## DMRankError {doc}
matrix does not have expected rank

## DMShapeError {doc}
shapes are inconsistent

## DMNonSquareMatrixError {doc}
The matrix is not square
