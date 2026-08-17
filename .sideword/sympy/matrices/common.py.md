---
style: plain
---

## <module> {doc}

Basic methods common to all matrices to be used
when creating more advanced matrices (e.g., matrices over rings,
etc.).


## ShapeError {doc}
Wrong matrix shape

## NonInvertibleMatrixError {doc}
The matrix in not invertible (division by multidimensional zero error).

## NonPositiveDefiniteMatrixError {doc}
The matrix is not a positive-definite matrix.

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
        where a and b are any combination of slices and integers.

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

## MatrixSpecial.diag#assign:diag_entries {lead}
fill a default dict with the diagonal entries

## MatrixSpecial.diag#assign:rmax {trail}
keep track of the biggest index seen

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/if:strict/assign:_ {lead}
if malformed, Matrix will raise an error

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/if:strict/else/assign:m {trail}
to skip process below

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/elif:hasattr(m, 'shape') {trail}
a Matrix

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/elif:hasattr(m, 'shape')/assign:r, c {lead}
convert to list of lists

## MatrixSpecial.diag#for:m in args/if:isinstance(m, list)/else {trail}
in this case, we're a single value

## MatrixSpecial.diag#for:m in args/for:i, mi in enumerate(m) {lead}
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
_eval_is_hermitian is called by some general SymPy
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

## MatrixOperations.as_real_imag#return {lead}
XXX: Ignoring deep and hints...

## MatrixOperations.evalf {doc}
Apply evalf() to each element of self.

## MatrixOperations.permute#if:direction == 'forwards' {lead}
allow british variants and `columns`

## MatrixOperations.permute#assign:max_index {lead}
ensure all swaps are in range

## MatrixOperations.permute_cols {doc}
Alias for
        ``self.permute(swaps, orientation='cols', direction=direction)``

        See Also
        ========

        permute
        

## MatrixOperations.permute_rows {doc}
Alias for
        ``self.permute(swaps, orientation='rows', direction=direction)``

        See Also
        ========

        permute
        

## MatrixOperations.subs {trail}
should mirror core.basic.subs

## MatrixOperations.T {doc}
Matrix transposition

## MatrixOperations.C {doc}
By-element conjugation

## MatrixOperations.n {doc}
Apply evalf() to each element of self.

## MatrixOperations.xreplace {trail}
should mirror core.basic.xreplace

## MatrixOperations._eval_simplify#return {lead}
XXX: We can't use self.simplify here as mutable subclasses will
override simplify and have it return None

## MatrixArithmetic {doc}
Provides basic matrix arithmetic operations.
    Should not be instantiated directly.

## MatrixArithmetic._eval_matrix_mul.entry#try/except:(TypeError, SympifyError)/return {lead}
Some matrices don't work with `sum` or `Add`
They don't work with `sum` because `sum` tries to add `0`
Fall back to a safe way to multiply if the `Add` fails.

## MatrixArithmetic.__abs__ {lead}
Python arithmetic functions

## MatrixArithmetic.__abs__ {doc}
Returns a new matrix with entry-wise absolute values.

## MatrixArithmetic.__add__ {doc}
Return self + other, raising ShapeError if shapes do not match.

## MatrixArithmetic.__add__#if:isinstance(other, NDimArray) {trail}
Matrix and array addition is currently not implemented

## MatrixArithmetic.__add__#if:hasattr(other, 'shape') {lead}
matrix-like objects can have shapes.  This is
our first sanity check.

## MatrixArithmetic.__add__#if:getattr(other, 'is_Matrix', False) {lead}
honest SymPy matrices defer to their class's routine

## MatrixArithmetic.__add__#if:getattr(other, 'is_Matrix', False)/assign:a, b {lead}
call the highest-priority class's _eval_add

## MatrixArithmetic.__add__#if:getattr(other, 'is_MatrixLike', False) {lead}
Matrix-like objects can be passed to CommonMatrix routines directly.

## MatrixArithmetic.multiply {doc}
Same as __mul__() but with optional simplification.

        Parameters
        ==========

        dotprodsimp : bool, optional
            Specifies whether intermediate term algebraic simplification is used
            during matrix multiplications to control expression blowup and thus
            speed up calculation. Default is off.
        

## MatrixArithmetic.multiply#if:hasattr(other, 'shape') and len(other.shape) == 2 and (getattr(other, 'is_Matrix', True) or getattr(other, 'is_MatrixLike', True)) {lead}
matrix-like objects can have shapes.  This is
our first sanity check. Double check other is not explicitly not a Matrix.

## MatrixArithmetic.multiply#if:getattr(other, 'is_Matrix', False) {lead}
honest SymPy matrices defer to their class's routine

## MatrixArithmetic.multiply#if:getattr(other, 'is_MatrixLike', False) {lead}
Matrix-like objects can be passed to CommonMatrix routines directly.

## MatrixArithmetic.multiply#if:not isinstance(other, Iterable) {lead}
if 'other' is not iterable then scalar multiplication.

## MatrixArithmetic.__pow__ {doc}
Return self**exp a scalar or symbol.

## MatrixArithmetic.pow {doc}
Return self**exp a scalar or symbol.

        Parameters
        ==========

        method : multiply, mulsimp, jordan, cayley
            If multiply then it returns exponentiation using recursion.
            If jordan then Jordan form exponentiation will be used.
            If cayley then the exponentiation is done using Cayley-Hamilton
            theorem.
            If mulsimp then the exponentiation is done using recursion
            with dotprodsimp. This specifies whether intermediate term
            algebraic simplification is used during naive matrix power to
            control expression blowup and thus speed up calculation.
            If None, then it heuristically decides which method to use.

        

## MatrixArithmetic.pow#if:method == 'jordan' {lead}
When certain conditions are met,
Jordan block algorithm is faster than
computation by recursion.

## MatrixArithmetic.pow#if:method == 'jordan'/elif:method is None and exp.is_Number and exp % 1 == 0/if:a.rows == 2 and exp > 100000 {lead}
Decide heuristically which method to apply

## MatrixArithmetic.pow#if:jordan_pow/try/except:NonInvertibleMatrixError/if:exp.is_integer is False or exp.is_nonnegative is False {lead}
Raised by jordan_pow on zero determinant matrix unless exp is
definitely known to be a non-negative integer.
Here we raise if n is definitely not a non-negative integer
but otherwise we can leave this as an unevaluated MatPow.

## MatrixArithmetic.rmultiply {doc}
Same as __rmul__() but with optional simplification.

        Parameters
        ==========

        dotprodsimp : bool, optional
            Specifies whether intermediate term algebraic simplification is used
            during matrix multiplications to control expression blowup and thus
            speed up calculation. Default is off.
        

## MatrixArithmetic.rmultiply#if:hasattr(other, 'shape') and len(other.shape) == 2 and (getattr(other, 'is_Matrix', True) or getattr(other, 'is_MatrixLike', True)) {lead}
matrix-like objects can have shapes.  This is
our first sanity check. Double check other is not explicitly not a Matrix.

## MatrixArithmetic.rmultiply#if:getattr(other, 'is_Matrix', False) {lead}
honest SymPy matrices defer to their class's routine

## MatrixArithmetic.rmultiply#if:getattr(other, 'is_MatrixLike', False) {lead}
Matrix-like objects can be passed to CommonMatrix routines directly.

## MatrixArithmetic.rmultiply#if:not isinstance(other, Iterable) {lead}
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
Ensure that row_slice and col_slice do not have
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

## _CastableMatrix {trail}
this is needed here ONLY FOR TESTS.

## _MatrixWrapper {doc}
Wrapper class providing the minimum functionality for a matrix-like
    object: .rows, .cols, .shape, indexability, and iterability. CommonMatrix
    math operations should work on matrix-like objects. This one is intended for
    matrix-like objects which use the same indexing format as SymPy with respect
    to returning matrix elements instead of rows for non-tuple indexes.
    

## _MatrixWrapper.is_Matrix {trail}
needs to be here because of __getattr__

## _MatrixWrapper.__iter__ {trail}
supports numpy.matrix and numpy.array

## _matrixify {doc}
If `mat` is a Matrix or is matrix-like,
    return a Matrix or MatrixWrapper object.  Otherwise
    `mat` is passed through without modification.

## _matrixify#if:hasattr(mat, 'shape') {trail}
numpy, scipy.sparse

## _matrixify#if:hasattr(mat, 'shape')/elif:hasattr(mat, 'rows') and hasattr(mat, 'cols') {trail}
mpmath

## a2idx {doc}
Return integer after making positive and validating against n.
