---
style: plain
---

## <module> {doc}
 Linear Solver for Holonomic Functions

## NewMatrix {doc}

    Supports elements which can't be Sympified.
    See docstrings in sympy/matrices/matrices.py
    

## NewMatrix.row_join#if:not self {lead}
Allows you to build a matrix even if it is null matrix

## NewMatrix.col_join#if:not self {lead}
Allows you to build a matrix even if it is null matrix

## NewMatrix.gauss_jordan_solve#assign:A, pivots {lead}
solve by reduced row echelon form

## NewMatrix.gauss_jordan_solve#assign:permutation {lead}
Bring to block form

## NewMatrix.gauss_jordan_solve#if:not v[rank:, 0].is_zero_matrix {lead}
check for existence of solutions
rank of aug Matrix should be equal to rank of coefficient matrix

## NewMatrix.gauss_jordan_solve#assign:free_var_index {lead}
Get index of free symbols (free parameters)

## NewMatrix.gauss_jordan_solve#assign:free_var_index {trail}
non-pivots columns are free variables

## NewMatrix.gauss_jordan_solve#assign:tau {lead}
Free parameters

## NewMatrix.gauss_jordan_solve#assign:V {lead}
Full parametric solution

## NewMatrix.gauss_jordan_solve#assign:sol {lead}
Undo permutation
