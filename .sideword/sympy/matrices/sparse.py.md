---
style: plain
---

## SparseMatrix.__new__#if:len(args) == 2 and args[0] is None {lead}
autosizing

## SparseMatrix.__new__.update#if:v {lead}
update self._smat and make sure there are
no collisions

## SparseMatrix.__new__#if:len(args) == 3/if:isinstance(args[2], Callable)/elif:isinstance(args[2], (dict, Dict))/for:key, v in args[2].items() {lead}
manual copy, copy.deepcopy() doesn't work

## SparseMatrix.__new__#if:len(args) == 3/if:self.rows is None {trail}
autosizing

## SparseMatrix.__new__#if:len(args) == 3/else/if:len(args) == 1 and isinstance(args[0], (list, tuple))/assign:v {lead}
list of values or lists

## SparseMatrix.__new__#if:len(args) == 3/else/if:len(args) == 1 and isinstance(args[0], (list, tuple))/else/assign:r, c, _list {lead}
handle full matrix forms with _handle_creation_inputs

## SparseMatrix.__getitem__#if:isinstance(key, tuple)/try/except:(TypeError, IndexError)/if:isinstance(i, slice)/assign:i {lead}
XXX remove list() when PY2 support is dropped

## SparseMatrix.__getitem__#if:isinstance(key, tuple)/try/except:(TypeError, IndexError)/if:isinstance(j, slice)/assign:j {lead}
XXX remove list() when PY2 support is dropped

## SparseMatrix.__getitem__#if:isinstance(key, slice) {lead}
check for single arg, like M[:] or M[3]

## SparseMatrix._cholesky_solve#param:self {post}
for speed reasons, this is not uncommented, but if you are
having difficulties, try uncommenting to make sure that the
input matrix is symmetric

## SparseMatrix._cholesky_solve#assign:L {lead}
assert self.is_symmetric()

## SparseMatrix._cholesky_sparse {doc}
Algorithm for numeric Cholesky factorization of a sparse matrix.

## SparseMatrix._diagonal_solve {doc}
Diagonal solve.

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

## SparseMatrix._eval_row_insert#for:key, val in self._smat.items() {lead}
make room for the new rows

## SparseMatrix._eval_row_insert#for:key, val in other._smat.items() {lead}
add other's keys

## SparseMatrix._LDL_solve#param:self {post}
for speed reasons, this is not uncommented, but if you are
having difficulties, try uncommenting to make sure that the
input matrix is symmetric

## SparseMatrix._LDL_solve#assign:L, D {lead}
assert self.is_symmetric()

## SparseMatrix._LDL_sparse {doc}
Algorithm for numeric LDL factization, exploiting sparse structure.
        

## SparseMatrix._LDL_sparse#for:i in range(len(Lrowstruc))/for:j in Lrowstruc[i]/if:i != j/else {trail}
i == j

## SparseMatrix._lower_triangular_solve {doc}
Fast algorithm for solving a lower-triangular system,
        exploiting the sparsity of the given matrix.
        

## SparseMatrix._mat {doc}
Return a list of matrix elements.  Some routines
        in DenseMatrix use `_mat` directly to speed up operations.

## SparseMatrix._upper_triangular_solve {doc}
Fast algorithm for solving an upper-triangular system,
        exploiting the sparsity of the given matrix.
        

## SparseMatrix.as_immutable {doc}
Returns an Immutable version of this Matrix.

## SparseMatrix.liupc#assign:R {lead~1}
Algorithm 2.4, p 17 of reference

## SparseMatrix.liupc#assign:R {lead~2}
get the indices of the elements that are non-zero on or below diag

## SparseMatrix.liupc#assign:inf/arg:R {trail}
nothing will be this large

## SparseMatrix.nnz {doc}
Returns the number of non-zero elements in Matrix.

## SparseMatrix.row_structure_symbolic_cholesky#assign:inf/arg:R {trail}
this acts as infinity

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
