---
style: plain
---

## <module> {doc}

Basic methods common to all matrices to be used
when creating more advanced matrices (e.g., matrices over rings,
etc.).


## ShapeError {doc}
Wrong matrix shape

## MatrixRequired {doc}
All subclasses of matrix objects must implement the
    required matrix properties listed here.

## MatrixRequired._new {doc}
`_new` must, at minimum, be callable as
        `_new(rows, cols, mat) where mat is a flat list of the
        elements of the matrix.

## MatrixRequired.__getitem__ {doc}
Implementations of __getitem__ should accept ints, in which
        case the matrix is indexed as a flat list, tuples (i,j) in which
        case the (i,j) entry is returned, slices, or mixed tuples (a,b)
        where a and b are any combintion of slices and integers.

## MatrixRequired.__len__ {doc}
The total number of entries in the matrix.

## MatrixShaping {doc}
Provides basic matrix shaping and extracting of submatrices

## MatrixShaping._eval_vec.entry#assign:j {lead}
we want to read off the columns first

## MatrixShaping.col_del {doc}
Delete the specified column.

## MatrixShaping.col_insert#if:not self {lead}
Allows you to build a matrix even if it is null matrix

## MatrixShaping.col_join#if:self.rows == 0 and self.cols != other.cols {lead}
A null matrix can always be stacked (see  #10770)

## MatrixShaping.extract#if:rowsList and all(isinstance(i, bool) for i in rowsList) {lead}
ensure rowsList and colsList are lists of integers

## MatrixShaping.extract#assign:rowsList {lead}
ensure everything is in range

## MatrixShaping.row_del {doc}
Delete the specified row.

## MatrixShaping.row_insert#if:not self {lead}
Allows you to build a matrix even if it is null matrix

## MatrixShaping.row_join#if:self.cols == 0 and self.rows != other.rows {lead}
A null matrix can always be stacked (see  #10770)

## MatrixSpecial {doc}
Construction of special matrices

## MatrixSpecial._eval_diag {doc}
diag_dict is a defaultdict containing
        all the entries of the diagonal matrix.

## MatrixSpecial.diag#assign:strict/arg:'strict' {trail}
lists -> Matrices

## MatrixSpecial.diag#assign:unpack/arg:'unpack' {trail}
unpack single sequence

## MatrixSpecial.diag#assign:diag_entries {lead}
fill a default dict with the diagonal entries

## MatrixSpecial.diag#assign:rmax {trail}
keep track of the biggest index seen

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/if:strict/assign:_ {lead}
if malformed, Matrix will raise an error

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/if:strict/else/assign:m~2 {trail}
to skip process below

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/elif:hasattr(m, 'shape') {trail}
a Matrix

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/elif:hasattr(m, 'shape')/assign:r, c {lead}
convert to list of lists

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/else {trail}
in this case, we're a single value

## MatrixSpecial.diag#for:m in args/for:i in range(len(m)) {lead}
process list of lists

## MatrixSpecial.eye {doc}
Returns an identity matrix.

        Args
        ====

        rows : rows of the matrix
        cols : cols of the matrix (if None, cols=rows)

        kwargs
        ======
        cls : class of the returned matrix
        

## MatrixSpecial.ones {doc}
Returns a matrix of ones.

        Args
        ====

        rows : rows of the matrix
        cols : cols of the matrix (if None, cols=rows)

        kwargs
        ======
        cls : class of the returned matrix
        

## MatrixSpecial.zeros {doc}
Returns a matrix of zeros.

        Args
        ====

        rows : rows of the matrix
        cols : cols of the matrix (if None, cols=rows)

        kwargs
        ======
        cls : class of the returned matrix
        

## MatrixProperties {doc}
Provides basic properties of a matrix.

## MatrixProperties._eval_is_matrix_hermitian {lead}
_eval_is_hermitian is called by some general sympy
routines and has a different *args signature.  Make
sure the names don't clash by adding `_matrix_` in name.

## MatrixProperties.is_anti_symmetric#assign:simpfunc {lead}
accept custom simplification

## MatrixProperties.values {doc}
Return non-zero values of self.

## MatrixOperations {doc}
Provides basic matrix shape and elementwise
    operations.  Should not be instantiated directly.

## MatrixOperations._eval_permute_cols#assign:mapping {lead}
apply the permutation to a list

## MatrixOperations._eval_permute_rows#assign:mapping {lead}
apply the permutation to a list

## MatrixOperations.adjoint {doc}
Conjugate transpose or Hermitian conjugation.

## MatrixOperations.as_real_imag {doc}
Returns a tuple containing the (real, imaginary) part of matrix.

## MatrixOperations.evalf {doc}
Apply evalf() to each element of self.

## MatrixOperations.permute#if:direction == 'forwards' {lead}
allow british variants and `columns`

## MatrixOperations.permute#assign:max_index {lead}
ensure all swaps are in range

## MatrixOperations.permute#try {lead}
see if we are a list of pairs

## MatrixOperations.permute#try/if:direction == 'backward' {lead}
we are a list of swaps, so `direction` matters

## MatrixOperations.permute#try/assign:mapping {lead}
since Permutation doesn't let us have non-disjoint cycles,
we'll construct the explicit mapping ourselves XXX Bug #12479

## MatrixOperations.permute_cols {doc}
Alias for `self.permute(swaps, orientation='cols', direction=direction)`

        See Also
        ========

        permute
        

## MatrixOperations.permute_rows {doc}
Alias for `self.permute(swaps, orientation='rows', direction=direction)`

        See Also
        ========

        permute
        

## MatrixOperations.subs {trail}
should mirror core.basic.subs

## MatrixOperations.xreplace {trail}
should mirror core.basic.xreplace

## MatrixArithmetic {doc}
Provides basic matrix arithmetic operations.
    Should not be instantiated directly.

## MatrixArithmetic._eval_matrix_mul.entry#try/except:TypeError/assign:ret {lead}
Block matrices don't work with `sum` or `Add` (ISSUE #11599)
They don't work with `sum` because `sum` tries to add `0`
initially, and for a matrix, that is a mix of a scalar and
a matrix, which raises a TypeError. Fall back to a
block-matrix-safe way to multiply if the `sum` fails.

## MatrixArithmetic.__abs__ {lead}
python arithmetic functions

## MatrixArithmetic.__abs__ {doc}
Returns a new matrix with entry-wise absolute values.

## MatrixArithmetic.__add__ {doc}
Return self + other, raising ShapeError if shapes don't match.

## MatrixArithmetic.__add__#if:hasattr(other, 'shape') {lead}
matrix-like objects can have shapes.  This is
our first sanity check.

## MatrixArithmetic.__add__#if:getattr(other, 'is_Matrix', False) {lead}
honest sympy matrices defer to their class's routine

## MatrixArithmetic.__add__#if:getattr(other, 'is_Matrix', False)/assign:a, b {lead}
call the highest-priority class's _eval_add

## MatrixArithmetic.__add__#if:getattr(other, 'is_MatrixLike', False) {lead}
Matrix-like objects can be passed to CommonMatrix routines directly.

## MatrixArithmetic.__mul__#if:hasattr(other, 'shape') and len(other.shape) == 2 {lead}
matrix-like objects can have shapes.  This is
our first sanity check.

## MatrixArithmetic.__mul__#if:getattr(other, 'is_Matrix', False) {lead}
honest sympy matrices defer to their class's routine

## MatrixArithmetic.__mul__#if:getattr(other, 'is_MatrixLike', False) {lead}
Matrix-like objects can be passed to CommonMatrix routines directly.

## MatrixArithmetic.__mul__#if:not isinstance(other, Iterable) {lead}
if 'other' is not iterable then scalar multiplication.

## MatrixArithmetic.__pow__#if:num.is_Number and num % 1 == 0/if:num < 0/elif:a.rows == 2 and num > 100000 and jordan_pow is not None {lead}
When certain conditions are met,
Jordan block algorithm is faster than
computation by recursion.

## MatrixArithmetic.__rmul__#if:hasattr(other, 'shape') and len(other.shape) == 2 {lead}
matrix-like objects can have shapes.  This is
our first sanity check.

## MatrixArithmetic.__rmul__#if:getattr(other, 'is_Matrix', False) {lead}
honest sympy matrices defer to their class's routine

## MatrixArithmetic.__rmul__#if:getattr(other, 'is_MatrixLike', False) {lead}
Matrix-like objects can be passed to CommonMatrix routines directly.

## MatrixArithmetic.__rmul__#if:not isinstance(other, Iterable) {lead}
if 'other' is not iterable then scalar multiplication.

## MatrixCommon {doc}
All common matrix operations including basic arithmetic, shaping,
    and special matrices like `zeros`, and `eye`.

## _MinimalMatrix {doc}
Class providing the minimum functionality
    for a matrix-like object and implementing every method
    required for a `MatrixRequired`.  This class does not have everything
    needed to become a full-fledged SymPy object, but it will satisfy the
    requirements of anything inheriting from `MatrixRequired`.  If you wish
    to make a specialized matrix type, make sure to implement these
    methods and properties with the exception of `__init__` and `__repr__`
    which are included for convenience.

## _MinimalMatrix.__init__#if:isfunction(mat)/assign:mat {lead}
if we passed in a function, use that to populate the indices

## _MinimalMatrix.__init__#try/if:cols is None and mat is None {lead}
if we passed in a list of lists, flatten it and set the size

## _MinimalMatrix.__getitem__._normalize_slices {doc}
Ensure that row_slice and col_slice don't have
            `None` in their arguments.  Any integers are converted
            to slices of length 1

## _MinimalMatrix.__getitem__._coord_to_index {doc}
Return the index in _mat corresponding
            to the (i,j) position in the matrix. 

## _MinimalMatrix.__getitem__#if:isinstance(key, tuple)/if:isinstance(i, slice) or isinstance(j, slice)/assign:i, j {lead}
if the coordinates are not slices, make them so
and expand the slices so they don't contain `None`

## _MinimalMatrix.__getitem__#if:isinstance(key, tuple)/assign:key {lead}
if the key is a tuple of ints, change
it to an array index

## _MatrixWrapper {doc}
Wrapper class providing the minimum functionality
    for a matrix-like object: .rows, .cols, .shape, indexability,
    and iterability.  CommonMatrix math operations should work
    on matrix-like objects.  For example, wrapping a numpy
    matrix in a MatrixWrapper allows it to be passed to CommonMatrix.
    

## _MatrixWrapper.__getattr__ {doc}
Most attribute access is passed straight through
        to the stored matrix

## _matrixify {doc}
If `mat` is a Matrix or is matrix-like,
    return a Matrix or MatrixWrapper object.  Otherwise
    `mat` is passed through without modification.

## a2idx {doc}
Return integer after making positive and validating against n.
