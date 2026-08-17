---
style: plain
---

## _sympifyit.deco {lead}
This version of _sympifyit sympifies MutableMatrix objects

## MatrixExpr._iterable {lead}
Should not be considered iterable by the
sympy.core.compatibility.iterable function. Subclass that actually are
iterable (i.e., explicit matrices) should set this to True.

## MatrixExpr.shape#decorator:property {lead}
The following is adapted from the core Expr object

## MatrixExpr.__rtruediv__#raises:NotImplementedError {post}
return MatMul(other, Pow(self, S.NegativeOne))

## MatrixExpr._eval_power {doc}

        Override this in sub-classes to implement simplification of powers.  The cases where the exponent
        is -1, 0, 1 are already covered in MatPow.doit(), so implementations can exclude these cases.
        

## MatrixExpr._eval_derivative#if:self.has(x) {lead}
`x` is a scalar:

## MatrixExpr._eval_derivative#if:self.has(x)/return {lead}
See if there are other methods using it:

## MatrixExpr._check_dim {doc}
Helper function to check invalid matrix dimensions

## MatrixExpr.as_coeff_Mul {doc}
Efficiently extract the coefficient of a product. 

## MatrixExpr.T {doc}
Matrix transposition

## MatrixExpr.__getitem__#if:isinstance(key, tuple) and len(key) == 2/elif:isinstance(key, (SYMPY_INTS, Integer))/assign:rows, cols {lead}
row-wise decomposition of matrix

## MatrixExpr.__getitem__#if:isinstance(key, tuple) and len(key) == 2/elif:isinstance(key, (SYMPY_INTS, Integer))/if:not isinstance(cols, Integer) {lead}
allow single indexing if number of columns is known

## MatrixExpr.from_index_summation.remove_matelement#assign:rule {lead}
Make sure that all Mul are transformed to MatMul and that they
are flattened:

## MatrixExpr.from_index_summation.recurse_expr#if:expr.is_Mul/while:counter2 < len(link_ind)/while:True/assign:link_ind[d] {lead}
Mark as visited, there will be no `None` anymore:

## get_postprocessor._postprocessor#assign:mat_class {lead}
To avoid circular imports, we can't have MatMul/MatAdd on the top level

## get_postprocessor._postprocessor#if:nonmatrices/if:cls == Mul/for:i in range(len(matrices))/if:not matrices[i].is_MatrixExpr/assign:matrices[i] {lead}
If one of the matrices explicit, absorb the scalar into it
(doit will combine all explicit matrices into one, so it
doesn't matter which)

## get_postprocessor._postprocessor#if:nonmatrices/if:cls == Mul/else/return {lead}
Maintain the ability to create Add(scalar, matrix) without
raising an exception. That way different algorithms can
replace matrix expressions with non-commutative symbols to
manipulate them like non-commutative scalars.

## _matrix_derivative.contract_one_dims#if:len(parts) == 1/else/if:len(parts) == 2/else {trail}
len(parts) > 2

## MatrixSymbol._eval_derivative#return {lead}
x is a scalar:

## _LeftRightArgs {doc}

    Helper class to compute matrix derivatives.

    The logic: when an expression is derived by a matrix `X_{mn}`, two lines of
    matrix multiplications are created: the one contracted to `m` (first line),
    and the one contracted to `n` (second line).

    Transposition flips the side by which new matrices are connected to the
    lines.

    The trace connects the end of the two lines.
    

## _LeftRightArgs.matrix_form#if:_get_shape(self.first)[1] != _get_shape(self.second)[1]/if:_get_shape(self.second) == (1, 1) {lead}
Remove one-dimensional identity matrices:
(this is needed by `a.diff(a)` where `a` is a vector)

## _LeftRightArgs.rank {doc}

        Number of dimensions different from trivial (warning: not related to
        matrix rank).
        
