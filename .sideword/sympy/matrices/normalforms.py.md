---
style: plain
---

## <module> {doc}
Functions returning normal forms of matrices

## invariant_factors {doc}

    Return the tuple of abelian invariants for a matrix `m`
    (as in the Smith-Normal form)

    References
    ==========

    [1] https://en.wikipedia.org/wiki/Smith_normal_form#Algorithm
    [2] http://sierra.nmsu.edu/morandi/notes/SmithNormalForm.pdf

    

## invariant_factors.add_rows#for:k in range(m.cols) {lead}
replace m[i, :] by a*m[i, :] + b*m[j, :]
and m[j, :] by c*m[i, :] + d*m[j, :]

## invariant_factors.add_columns#for:k in range(m.rows) {lead}
replace m[:, i] by a*m[:, i] + b*m[:, j]
and m[:, j] by c*m[:, i] + d*m[:, j]

## invariant_factors.clear_column#if:m[0,0] == 0 {lead}
make m[1:, 0] zero by row and column operations

## invariant_factors.clear_row#if:m[0] == 0 {lead}
make m[0, 1:] zero by row and column operations

## invariant_factors#assign:ind {lead}
permute the rows and columns until m[0,0] is non-zero if possible

## invariant_factors#while:any([m[0,i] != 0 for i in range(1,m.cols)]) or any([m[i,0] != 0 for i in range(1,m.rows)]) {lead}
make the first row and column except m[0,0] zero

## invariant_factors#if:m[0,0]/for:i in range(len(result)-1) {lead}
in case m[0] doesn't divide the invariants of the rest of the matrix
