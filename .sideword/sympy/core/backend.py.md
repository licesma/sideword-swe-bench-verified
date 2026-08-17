---
style: plain
---

## _simplify_matrix {lead}

XXX: Handling of immutable and mutable matrices in SymEngine is inconsistent
with SymPy's matrix classes in at least SymEngine version 0.7.0. Until that
is fixed the function below is needed for consistent behaviour when
attempting to simplify a matrix.

Expected behaviour of a SymPy mutable/immutable matrix .simplify() method:

  Matrix.simplify() : works in place, returns None
  ImmutableMatrix.simplify() : returns a simplified copy

In SymEngine both mutable and immutable matrices simplify in place and return
None. This is inconsistent with the matrix being "immutable" and also the
returned None leads to problems in the mechanics module.

The simplify function should not be used because simplify(M) sympifies the
matrix M and the SymEngine matrices all sympify to SymPy matrices. If we want
to work with SymEngine matrices then we need to use their .simplify() method
but that method does not work correctly with immutable matrices.

The _simplify_matrix function can be removed when the SymEngine bug is fixed.
Since this should be a temporary problem we do not make this function part of
the public API.

  SymEngine issue: https://github.com/symengine/symengine.py/issues/363


## _simplify_matrix {doc}
Return a simplified copy of the matrix M

## _simplify_matrix#assign:Mnew {trail}
makes a copy if mutable
