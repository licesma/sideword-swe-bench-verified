---
style: plain
---

## SparseMatrix._handle_creation_inputs#if:len(args) == 2 and args[0] is None {lead}
autosizing

## SparseMatrix._handle_creation_inputs.update#if:v {lead}
update self._smat and make sure there are
no collisions

## SparseMatrix._handle_creation_inputs#if:len(args) == 3/if:isinstance(args[2], Callable)/elif:isinstance(args[2], (dict, Dict))/for:(r, c), v in args[2].items() {lead}
manual copy, copy.deepcopy() doesn't work

## SparseMatrix._handle_creation_inputs#if:len(args) == 3/if:rows is None {trail}
autosizing

## SparseMatrix._handle_creation_inputs#if:len(args) == 3/elif:len(args) == 1 and isinstance(args[0], (list, tuple))/assign:v {lead}
list of values or lists

## SparseMatrix._handle_creation_inputs#if:len(args) == 3/else/assign:rows, cols, mat {lead}
handle full matrix forms with _handle_creation_inputs

## SparseMatrix.__getitem__#if:isinstance(key, slice) {lead}
check for single arg, like M[:] or M[3]

## SparseMatrix._eval_add {doc}
If `other` is a SparseMatrix, add efficiently. Otherwise,
        do standard addition.

## SparseMatrix._eval_col_insert#for:key, val in self._smat.items() {lead}
make room for the new rows

## SparseMatrix._eval_col_insert#for:key, val in other._smat.items() {lead}
add other's keys

## SparseMatrix._eval_extract#if:len(urow)*len(ucol) < len(self._smat)/for:i, r in enumerate(urow) {lead}
there are fewer elements requested than there are elements in the matrix

## SparseMatrix._eval_extract#if:len(urow)*len(ucol) < len(self._smat)/else/for:rk, ck in self._smat {lead}
most of the request will be zeros so check all of self's entries,
keeping only the ones that are desired

## SparseMatrix._eval_extract#if:len(rowsList) != len(urow) {lead}
rv is nominally correct but there might be rows/cols
which require duplication

## SparseMatrix._eval_has#assign:zhas {lead}
if the matrix has any zeros, see if S.Zero
has the pattern.  If _smat is full length,
the matrix has no zeros.

## SparseMatrix._eval_matrix_mul {doc}
Fast multiplication exploiting the sparsity of the matrix.

## SparseMatrix._eval_matrix_mul#assign:row_lookup {lead}
if we made it here, we're both sparse matrices
create quick lookups for rows and cols

## SparseMatrix._eval_matrix_mul#for:row in row_lookup.keys()/for:col in col_lookup.keys()/assign:indices {lead}
find the common indices of non-zero entries.
these are the only things that need to be multiplied.

## SparseMatrix._eval_matrix_mul#for:row in row_lookup.keys()/for:col in col_lookup.keys()/if:indices/try/except:(TypeError, SympifyError)/assign:smat[row, col] {lead}
Some matrices don't work with `sum` or `Add`
They don't work with `sum` because `sum` tries to add `0`
Fall back to a safe way to multiply if the `Add` fails.

## SparseMatrix._eval_row_insert#for:key, val in self._smat.items() {lead}
make room for the new rows

## SparseMatrix._eval_row_insert#for:key, val in other._smat.items() {lead}
add other's keys

## SparseMatrix._mat {doc}
Return a list of matrix elements.  Some routines
        in DenseMatrix use `_mat` directly to speed up operations.

## SparseMatrix.as_immutable {doc}
Returns an Immutable version of this Matrix.

## SparseMatrix.nnz {doc}
Returns the number of non-zero elements in Matrix.

## SparseMatrix.scalar_multiply {doc}
Scalar element-wise multiplication

## SparseMatrix.solve {doc}
Return solution to self*soln = rhs using given inversion method.

        For a list of possible inversion methods, see the .inv() docstring.
        

## MutableSparseMatrix.col_join#if:self.rows == 0 and self.cols != other.cols {lead}
A null matrix can always be stacked (see  #10770)

## MutableSparseMatrix.copyin_matrix#assign:rlo, rhi, clo, chi {lead}
include this here because it's not part of BaseMatrix

## MutableSparseMatrix.row_join#if:self.cols == 0 and self.rows != other.rows {lead}
A null matrix can always be stacked (see  #10770)
