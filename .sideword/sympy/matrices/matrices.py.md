---
style: plain
---

## MatrixDeterminant {doc}
Provides basic matrix determinant operations. Should not be instantiated
    directly. See ``determinant.py`` for their implementations.

## MatrixDeterminant._eval_determinant {trail}
for expressions.determinant.Determinant

## MatrixReductions {doc}
Provides basic matrix row/column operations. Should not be instantiated
    directly. See ``reductions.py`` for some of their implementations.

## MatrixReductions._normalize_op_args {doc}
Validate the arguments for a row/column operation.  ``error_str``
        can be one of "row" or "col" depending on the arguments being parsed.

## MatrixReductions._normalize_op_args#assign:self_cols {lead}
define self_col according to error_str

## MatrixReductions._normalize_op_args#if:op == "n->kn" {lead}
normalize and validate the arguments

## MatrixReductions._normalize_op_args#if:op == "n->kn"/elif:op == "n<->m"/assign:cols {lead}
we need two cols to swap. It does not matter
how they were specified, so gather them together and
remove `None`

## MatrixReductions._normalize_op_args#if:op == "n->kn"/elif:op == "n<->m"/if:len(cols) > 2/assign:cols {lead}
maybe the user left `k` by mistake?

## MatrixReductions.elementary_col_op {doc}
Performs the elementary column operation `op`.

        `op` may be one of

            * ``"n->kn"`` (column n goes to k*n)
            * ``"n<->m"`` (swap column n and column m)
            * ``"n->n+km"`` (column n goes to column n + k*column m)

        Parameters
        ==========

        op : string; the elementary row operation
        col : the column to apply the column operation
        k : the multiple to apply in the column operation
        col1 : one column of a column swap
        col2 : second column of a column swap or column "m" in the column operation
               "n->n+km"
        

## MatrixReductions.elementary_col_op#if:op == "n->kn" {lead}
now that we've validated, we're all good to dispatch

## MatrixReductions.elementary_row_op {doc}
Performs the elementary row operation `op`.

        `op` may be one of

            * ``"n->kn"`` (row n goes to k*n)
            * ``"n<->m"`` (swap row n and row m)
            * ``"n->n+km"`` (row n goes to row n + k*row m)

        Parameters
        ==========

        op : string; the elementary row operation
        row : the row to apply the row operation
        k : the multiple to apply in the row operation
        row1 : one row of a row swap
        row2 : second row of a row swap or row "m" in the row operation
               "n->n+km"
        

## MatrixReductions.elementary_row_op#if:op == "n->kn" {lead}
now that we've validated, we're all good to dispatch

## MatrixSubspaces {doc}
Provides methods relating to the fundamental subspaces of a matrix.
    Should not be instantiated directly. See ``subspaces.py`` for their
    implementations.

## MatrixSubspaces.orthogonalize {lead}
This is a classmethod but is converted to such later in order to allow
assignment of __doc__ since that does not work for already wrapped
classmethods in Python 3.6.

## MatrixEigen {doc}
Provides basic matrix eigenvalue/vector operations.
    Should not be instantiated directly. See ``eigen.py`` for their
    implementations.

## MatrixCalculus {doc}
Provides calculus-related matrix operations.

## MatrixCalculus.diff#import:sympy.tensor.array.array_derivatives {lead}
XXX this should be handled here rather than in Derivative

## MatrixCalculus.jacobian#if:self.shape[0] == 1 {lead}
Both X and ``self`` can be a row or a column matrix, so we need to make
sure all valid combinations work, but everything else fails:

## MatrixCalculus.jacobian#return {lead}
m is the number of functions and n is the number of variables
computing the Jacobian is now easy:

## MatrixDeprecated {lead}
https://github.com/sympy/sympy/pull/12854

## MatrixDeprecated {doc}
A class to house deprecated matrix methods.

## MatrixDeprecated._legacy_array_dot {doc}
Compatibility function for deprecated behavior of ``matrix.dot(vector)``
        

## MatrixDeprecated.berkowitz_det {doc}
Computes determinant using Berkowitz method.

        See Also
        ========

        det
        berkowitz
        

## MatrixDeprecated.berkowitz_eigenvals {doc}
Computes eigenvalues of a Matrix using Berkowitz method.

        See Also
        ========

        berkowitz
        

## MatrixDeprecated.berkowitz_minors {doc}
Computes principal minors using Berkowitz method.

        See Also
        ========

        berkowitz
        

## MatrixDeprecated.det_LU_decomposition {doc}
Compute matrix determinant using LU decomposition


        Note that this method fails if the LU decomposition itself
        fails. In particular, if the matrix has no inverse this method
        will fail.

        TODO: Implement algorithm for sparse matrices (SFF),
        http://www.eecis.udel.edu/~saunders/papers/sffge/it5.ps.

        See Also
        ========


        det
        det_bareiss
        berkowitz_det
        

## MatrixDeprecated.permuteBkwd {doc}
Permute the rows of the matrix with the given permutation in reverse.

## MatrixDeprecated.permuteFwd {doc}
Permute the rows of the matrix with the given permutation.

## num_mat_mul {doc}

    Return MatrixKind. The element kind is selected by recursive dispatching.
    Do not need to dispatch in reversed order because KindDispatcher
    searches for this automatically.
    

## num_mat_mul#if:not isinstance(k2, MatrixKind) {lead}
Deal with Mul._kind_dispatcher's commutativity
XXX: this function is called with either k1 or k2 as MatrixKind because
the Mul kind dispatcher is commutative. Maybe it shouldn't be. Need to
swap the args here because NumberKind does not have an element_kind
attribute.

## mat_mat_mul {doc}

    Return MatrixKind. The element kind is selected by recursive dispatching.
    

## MatrixBase {doc}
Base class for matrix objects.

## MatrixBase.__array_priority__ {lead}
Added just for numpy compatibility

## MatrixBase.__len__ {doc}
Return the number of elements of ``self``.

        Implemented mainly so bool(Matrix()) == False.
        

## MatrixBase._matrix_pow_by_jordan_blocks#assign:jordan_cells~2 {lead}
Make sure jordan_cells matrices are mutable:

## MatrixBase._format_str#if:S.Zero in self.shape {lead}
Handle zero dimensions:

## MatrixBase.irregular#assign:b {lead}
make sure we are working with explicit matrices

## MatrixBase._handle_ndarray#assign:arr {lead}
NumPy array or matrix or some other object that implements
__array__. So let's first use this method to get a
numpy.array() and then make a Python list out of it.

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix) {lead}
Matrix(SparseMatrix(...))

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:isinstance(args[0], MatrixBase) {lead}
Matrix(Matrix(...))

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:isinstance(args[0], Basic) and args[0].is_Matrix {lead}
Matrix(MatrixSymbol('X', 2, 2))

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:hasattr(args[0], "__array__") {lead}
Matrix(numpy.ones((2, 2)))

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:is_sequence(args[0]) and not isinstance(args[0], DeferredVector) {lead}
Matrix([1, 2, 3]) or Matrix([[1, 2], [3, 4]])

## MatrixBase._handle_creation_inputs.make_explicit {doc}
make Block and Symbol explicit

## MatrixBase._handle_creation_inputs.make_explicit_row#if:isinstance(row, (list, tuple)) {lead}
Could be list or could be list of lists

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:is_sequence(args[0]) and not isinstance(args[0], DeferredVector)/if:dat in ([], [[]])/elif:not any(raw(i) or ismat(i) for i in dat)/assign:flat_list {lead}
a column as a list of values

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:is_sequence(args[0]) and not isinstance(args[0], DeferredVector)/if:dat in ([], [[]])/elif:evaluate and all(ismat(i) for i in dat)/assign:ncol {lead}
a column as a list of matrices

## MatrixBase._handle_creation_inputs#if:len(args) == 1/if:isinstance(args[0], SparseMatrix)/elif:is_sequence(args[0]) and not isinstance(args[0], DeferredVector)/if:dat in ([], [[]])/else/assign:flat_list {lead}
list of lists; each sublist is a logical row
which might consist of many rows if the values in
the row are matrices

## MatrixBase._handle_creation_inputs#if:len(args) == 1/elif:len(args) == 3/if:len(args) == 3 and isinstance(args[2], Callable) {lead}
Matrix(2, 2, lambda i, j: i+j)

## MatrixBase._handle_creation_inputs#if:len(args) == 1/elif:len(args) == 3/if:len(args) == 3 and isinstance(args[2], Callable)/elif:len(args) == 3 and is_sequence(args[2]) {lead}
Matrix(2, 2, [1, 2, 3, 4])

## MatrixBase._handle_creation_inputs#if:len(args) == 1/elif:len(args) == 0 {lead}
Matrix()

## MatrixBase._handle_creation_inputs#if:len(args) == 1/elif:len(args) == 0/assign:rows {lead}
Empty Matrix

## MatrixBase.add {doc}
Return self + b 

## MatrixBase.cross {doc}

        Return the cross product of ``self`` and ``b`` relaxing the condition
        of compatible dimensions: if each has 3 elements, a matrix of the
        same type and shape as ``self`` will be returned. If ``b`` has the same
        shape as ``self`` then common identities for the cross product (like
        `a \times b = - b \times a`) will hold.

        Parameters
        ==========
            b : 3x1 or 1x3 Matrix

        See Also
        ========

        dot
        multiply
        multiply_elementwise
        

## MatrixBase.D#if:self.rows != 4/raise:AttributeError {lead}
In Python 3.2, properties can only return an AttributeError
so we can't raise a ShapeError -- see commit which added the
first line of this inline comment. Also, there is no need
for a message since MatrixBase will raise the AttributeError

## MatrixBase.dot#if:conjugate_convention is not None and hermitian is None {lead~1}
Now ``mat`` is a row vector and ``b`` is a column vector.

## MatrixBase.dot#if:conjugate_convention is not None and hermitian is None {lead~2}
If it so happens that only conjugate_convention is passed
then automatically set hermitian to True. If only hermitian
is true but no conjugate_convention is not passed then
automatically set it to ``"maths"``

## MatrixBase.dual {doc}
Returns the dual of a matrix, which is:

        ``(1/2)*levicivita(i, j, k, l)*M(k, l)`` summed over indices `k` and `l`

        Since the levicivita method is anti_symmetric for any pairwise
        exchange of indices, the dual of a symmetric matrix is the zero
        matrix. Strictly speaking the dual defined here assumes that the
        'matrix' `M` is a contravariant anti_symmetric second rank tensor,
        so that the dual is a covariant second rank tensor.

        

## MatrixBase.exp#assign:ret {lead}
n = self.rows

## MatrixBase.key2bounds {doc}
Converts a key with potentially mixed types of keys (integer and slice)
        into a tuple of ranges and raises an error if any index is out of ``self``'s
        range.

        See Also
        ========

        key2ij
        

## MatrixBase.key2bounds#import:sympy.matrices.common/item:a2idx {trail}
Remove this line after deprecation of a2idx from matrices.py

## MatrixBase.key2ij {doc}
Converts key into canonical form, converting integers or indexable
        items into valid integers for ``self``'s range or returning slices
        unchanged.

        See Also
        ========

        key2bounds
        

## MatrixBase.key2ij#import:sympy.matrices.common/item:a2idx {trail}
Remove this line after deprecation of a2idx from matrices.py

## MatrixBase.normalized {doc}
Return the normalized version of ``self``.

        Parameters
        ==========

        iszerofunc : Function, optional
            A function to determine whether ``self`` is a zero vector.
            The default ``_iszero`` tests to see if each element is
            exactly zero.

        Returns
        =======

        Matrix
            Normalized vector form of ``self``.
            It has the same length as a unit vector. However, a zero vector
            will be returned for a vector with norm 0.

        Raises
        ======

        ShapeError
            If the matrix is not in a vector form.

        See Also
        ========

        norm
        

## MatrixBase.norm#assign:vals {lead}
Row or Column Vector Norms

## MatrixBase.norm#if:S.One in self.shape/if:ord in (2, None) {trail}
Common case sqrt(<x, x>)

## MatrixBase.norm#if:S.One in self.shape/if:ord in (2, None)/elif:ord == 1 {trail}
sum(abs(x))

## MatrixBase.norm#if:S.One in self.shape/if:ord in (2, None)/elif:ord is S.Infinity {trail}
max(abs(x))

## MatrixBase.norm#if:S.One in self.shape/if:ord in (2, None)/elif:ord is S.NegativeInfinity {trail}
min(abs(x))

## MatrixBase.norm#if:S.One in self.shape/try {lead}
Otherwise generalize the 2-norm, Sum(x_i**ord)**(1/ord)
Note that while useful this is not mathematically a norm

## MatrixBase.norm#if:S.One in self.shape/else {lead}
Matrix Norms

## MatrixBase.norm#if:S.One in self.shape/else/if:ord == 1 {trail}
Maximum column sum

## MatrixBase.norm#if:S.One in self.shape/else/if:ord == 1/elif:ord == 2 {trail}
Spectral Norm

## MatrixBase.norm#if:S.One in self.shape/else/if:ord == 1/elif:ord == 2/return {lead}
Maximum singular value

## MatrixBase.norm#if:S.One in self.shape/else/if:ord == 1/elif:ord == -2/return {lead}
Minimum singular value

## MatrixBase.norm#if:S.One in self.shape/else/if:ord == 1/elif:ord is S.Infinity {trail}
Infinity Norm - Maximum row sum

## MatrixBase.norm#if:S.One in self.shape/else/if:ord == 1/elif:ord is None or isinstance(ord, str) and ord.lower() in ['f', 'fro', 'frobenius', 'vector']/return {lead}
Reshape as vector and send back to norm function

## MatrixBase.table#if:S.Zero in self.shape {lead}
Handle zero dimensions:

## MatrixBase.table#assign:res {lead}
Build table of string representations of the elements

## MatrixBase.table#assign:maxlen {lead}
Track per-column max lengths for pretty alignment

## MatrixBase.table#assign:align {lead}
Patch strings together
