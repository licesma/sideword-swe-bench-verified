---
style: plain
---

## _row_reduce_list {doc}
Row reduce a flat list representation of a matrix and return a tuple
    (rref_matrix, pivot_cols, swaps) where ``rref_matrix`` is a flat list,
    ``pivot_cols`` are the pivot columns and ``swaps`` are any row swaps that
    were used in the process of row reduction.

    Parameters
    ==========

    mat : list
        list of matrix elements, must be ``rows`` * ``cols`` in length

    rows, cols : integer
        number of rows and columns in flat list representation

    one : SymPy object
        represents the value one, from ``Matrix.one``

    iszerofunc : determines if an entry can be used as a pivot

    simpfunc : used to simplify elements and test if they are
        zero if ``iszerofunc`` returns `None`

    normalize_last : indicates where all row reduction should
        happen in a fraction-free manner and then the rows are
        normalized (so that the pivots are 1), or whether
        rows should be normalized along the way (like the naive
        row reduction algorithm)

    normalize : whether pivot rows should be normalized so that
        the pivot value is 1

    zero_above : whether entries above the pivot should be zeroed.
        If ``zero_above=False``, an echelon matrix will be returned.
    

## _row_reduce_list.cross_cancel {doc}
Does the row op row[i] = a*row[i] - b*row[j]

## _row_reduce_list#while:piv_col < cols and piv_row < rows {lead}
use a fraction free method to zero above and below each pivot

## _row_reduce_list#while:piv_col < cols and piv_row < rows/for:(offset, val) in newly_determined {lead}
_find_reasonable_pivot may have simplified some things
in the process.  Let's not let them go to waste

## _row_reduce_list#while:piv_col < cols and piv_row < rows/if:normalize_last is False {lead}
if we aren't normalizing last, we normalize
before we zero the other rows

## _row_reduce_list#while:piv_col < cols and piv_row < rows/if:normalize_last is False/assign:pivot_val {lead}
after normalizing, the pivot value is 1

## _row_reduce_list#while:piv_col < cols and piv_row < rows/for:row in range(rows) {lead}
zero above and below the pivot

## _row_reduce_list#while:piv_col < cols and piv_row < rows/for:row in range(rows)/if:row == piv_row {lead}
don't zero our current row

## _row_reduce_list#while:piv_col < cols and piv_row < rows/for:row in range(rows)/if:zero_above is False and row < piv_row {lead}
don't zero above the pivot unless we're told.

## _row_reduce_list#while:piv_col < cols and piv_row < rows/for:row in range(rows)/assign:val {lead}
if we're already a zero, don't do anything

## _row_reduce_list#if:normalize_last is True and normalize is True {lead}
normalize each row

## _row_reduce {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _is_echelon {doc}
Returns `True` if the matrix is in echelon form. That is, all rows of
    zeros are at the bottom, and below each leading non-zero in a row are
    exclusively zeros.

## _rank {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _rank._permute_complexity_right {doc}
Permute columns with complicated elements as
        far right as they can go.  Since the ``sympy`` row reduction
        algorithms start on the left, having complexity right-shifted
        speeds things up.

        Returns a tuple (mat, perm) where perm is a permutation
        of the columns to perform to shift the complex columns right, and mat
        is the permuted matrix.

## _rank._permute_complexity_right.complexity#return {lead}
the complexity of a column will be judged by how many
element's zero-ness cannot be determined

## _rank#if:M.rows <= 0 or M.cols <= 0 {lead}
for small matrices, we compute the rank explicitly
if is_zero on elements doesn't answer the question
for small matrices, we fall back to the full routine.
