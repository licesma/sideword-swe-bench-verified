---
style: plain
---

## <module> {doc}
Implementation of the Kronecker product

## KroneckerProduct.structurally_equal#return {lead}
Inspired by BlockMatrix

## extract_commutative {lead}
rules

## matrix_kronecker_product#if:not all(isinstance(m, MatrixBase) for m in matrices) {lead}
Make sure we have a sequence of Matrices

## matrix_kronecker_product#assign:matrix_expansion {lead}
Pull out the first element in the product.

## matrix_kronecker_product#for:mat in reversed(matrices[:-1]) {lead}
Do the kronecker product working from right to left.

## matrix_kronecker_product#for:mat in reversed(matrices[:-1])/for:i in range(rows) {lead}
Go through each row appending kronecker product to.
running matrix_expansion.

## matrix_kronecker_product#for:mat in reversed(matrices[:-1])/for:i in range(rows)/for:j in range(cols - 1) {lead}
Go through each column joining each item

## matrix_kronecker_product#for:mat in reversed(matrices[:-1])/for:i in range(rows)/if:i == 0 {lead}
If this is the first element, make it the start of the
new row.

## explicit_kronecker_product#if:not all(isinstance(m, MatrixBase) for m in kron.args) {lead}
Make sure we have a sequence of Matrices

## kronecker_mat_mul#assign:factor, matrices {lead}
modified from block matrix code
