---
style: plain
---

## <module> {doc}


Module to define exceptions to be used in sympy.polys.matrices modules and
classes.

Ideally all exceptions raised in these modules would be defined and documented
here and not e.g. imported from matrices. Also ideally generic exceptions like
ValueError/TypeError would not be raised anywhere.



## DDMError {doc}
Base class for errors raised by DDM

## DDMBadInputError {doc}
list of lists is inconsistent with shape

## DDMDomainError {doc}
domains do not match

## DDMShapeError {doc}
shapes are inconsistent
