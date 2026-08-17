---
style: plain
---

## <module> {doc}
Utilities to deal with sympy.Matrix, numpy and scipy.sparse.

## np {lead}
Conditionally define the base classes for numpy and scipy.sparse arrays
for use in isinstance tests.

## <module>#if:not scipy/else/if:hasattr(sparse, 'base') {lead}
Try to find spmatrix.

## <module>#if:not scipy/else/if:hasattr(sparse, 'base')/assign:scipy_sparse_matrix {lead}
Newer versions have it under scipy.sparse.base.

## <module>#if:not scipy/else/if:hasattr(sparse, 'base')/elif:hasattr(sparse, 'sparse')/assign:scipy_sparse_matrix {lead}
Older versions have it under scipy.sparse.sparse.

## sympy_to_numpy {doc}
Convert a sympy Matrix/complex number to a numpy matrix or scalar.

## sympy_to_scipy_sparse {doc}
Convert a sympy Matrix/complex number to a numpy matrix or scalar.

## scipy_sparse_to_sympy {doc}
Convert a scipy.sparse matrix to a sympy matrix.

## numpy_to_sympy {doc}
Convert a numpy matrix to a sympy matrix.

## to_sympy {doc}
Convert a numpy/scipy.sparse matrix to a sympy matrix.

## to_numpy {doc}
Convert a sympy/scipy.sparse matrix to a numpy matrix.

## to_scipy_sparse {doc}
Convert a sympy/numpy matrix to a scipy.sparse matrix.

## flatten_scalar {doc}
Flatten a 1x1 matrix to a scalar, return larger matrices unchanged.

## matrix_dagger {doc}
Return the dagger of a sympy/numpy/scipy.sparse matrix.

## _sympy_tensor_product {lead}
TODO: Move this into sympy.matricies.

## _sympy_tensor_product#if:not all(isinstance(m, Matrix) for m in matrices) {lead}
Make sure we have a sequence of Matrices

## _sympy_tensor_product#assign:matrix_expansion {lead}
Pull out the first element in the product.

## _sympy_tensor_product#for:mat in reversed(matrices[:-1]) {lead}
Do the tensor product working from right to left.

## _sympy_tensor_product#for:mat in reversed(matrices[:-1])/for:i in range(rows) {lead}
Go through each row appending tensor product to.
running matrix_expansion.

## _sympy_tensor_product#for:mat in reversed(matrices[:-1])/for:i in range(rows)/for:j in range(cols - 1) {lead}
Go through each column joining each item

## _sympy_tensor_product#for:mat in reversed(matrices[:-1])/for:i in range(rows)/if:i == 0 {lead}
If this is the first element, make it the start of the
new row.

## _numpy_tensor_product {doc}
numpy version of tensor product of multiple arguments.

## _scipy_sparse_tensor_product {doc}
scipy.sparse version of tensor product of multiple arguments.

## _scipy_sparse_tensor_product#return {lead}
The final matrices will just be multiplied, so csr is a good final
sparse format.

## matrix_tensor_product {doc}
Compute the matrix tensor product of sympy/numpy/scipy.sparse matrices.

## _numpy_eye {doc}
numpy version of complex eye.

## _scipy_sparse_eye {doc}
scipy.sparse version of complex eye.

## matrix_eye {doc}
Get the version of eye and tensor_product for a given format.

## _numpy_zeros {doc}
numpy verson of zeros.

## _scipy_sparse_zeros {doc}
scipy.sparse verson of zeros.

## matrix_zeros {doc}
"Get a zeros matrix for a given format.

## _numpy_matrix_to_zero {doc}
Convert a numpy zero matrix to the zero scalar.

## _scipy_sparse_matrix_to_zero {doc}
Convert a scipy.sparse zero matrix to the zero scalar.

## matrix_to_zero {doc}
Convert a zero matrix to the scalar zero.
