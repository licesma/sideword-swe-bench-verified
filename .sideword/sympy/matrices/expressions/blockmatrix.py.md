---
style: plain
---

## BlockMatrix.__new__#if:not isMat(rows)/if:rows and isMat(rows[0])/assign:rows/item:rows {trail}
rows is not list of lists or []

## BlockMatrix.__new__#if:not isMat(rows)/assign:blocky {lead}
regularity check
same number of matrices in each row

## BlockMatrix.__new__#if:not isMat(rows)/if:ok/for:r in rows {lead}
same number of rows for each matrix in a row

## BlockMatrix.__new__#if:not isMat(rows)/if:ok/if:ok/for:c in range(len(rows[0])) {lead}
same number of cols for each matrix in each col

## BlockMatrix.__new__#if:not isMat(rows)/if:not ok/assign:ok {lead}
same total cols in each row

## BlockMatrix._eval_transpose#assign:matrices {lead}
Flip all the individual matrices

## BlockMatrix._eval_transpose#assign:M~1 {lead}
Make a copy

## BlockMatrix._eval_transpose#assign:M~2 {lead}
Transpose the block structure

## BlockMatrix._eval_adjoint#assign:matrices {lead}
Adjoint all the individual matrices

## BlockMatrix._eval_adjoint#assign:M~1 {lead}
Make a copy

## BlockMatrix._eval_adjoint#assign:M~2 {lead}
Transpose the block structure

## BlockMatrix.schur#if:self.blockshape == (2, 2)/try/return {lead}
For matrices where no sub-matrix is square

## BlockMatrix._entry#assign:orig_i, orig_j {lead}
Find row entry

## BlockMatrix._entry#for:row_block, numrows in enumerate(self.rowblocksizes)/if:cmp == True/elif:row_block < self.blockshape[0] - 1/return {lead}
Can't tell which block and it's not the last one, return unevaluated

## BlockDiagMatrix._all_square_blocks {doc}
Returns true if all blocks are square

## BlockDiagMatrix._eval_determinant#return {lead}
At least one block is non-square.  Since the entire matrix must be square we know there must
be at least two blocks in this matrix, in which case the entire matrix is necessarily rank-deficient

## BlockDiagMatrix._eval_inverse#raise:NonInvertibleMatrixError {lead}
See comment in _eval_determinant()

## bc_dist {doc}
 Turn  a*[X, Y] into [a*X, a*Y] 

## blockinverse_2x2#if:isinstance(expr.arg, BlockMatrix) and expr.arg.blockshape == (2, 2)/assign:[[A, B], [C, D]] {lead}
See: Inverses of 2x2 Block Matrices, Tzon-Tzer Lu and Sheng-Hua Shiou

## _choose_2x2_inversion_formula {doc}

    Assuming [[A, B], [C, D]] would form a valid square block matrix, find
    which of the classical 2x2 block matrix inversion formulas would be
    best suited.

    Returns 'A', 'B', 'C', 'D' to represent the algorithm involving inversion
    of the given argument or None if the matrix cannot be inverted using
    any of those formulas.
    

## _choose_2x2_inversion_formula#assign:A_inv {lead}
Try to find a known invertible matrix.  Note that the Schur complement
is currently not being considered for this

## _choose_2x2_inversion_formula#if:A_inv != False {lead}
Otherwise try to find a matrix that isn't known to be non-invertible

## deblock {doc}
 Flatten a BlockMatrix of BlockMatrices 

## deblock#assign:bb/arg:wrap {trail}
everything is a block

## reblock_2x2 {doc}

    Reblock a BlockMatrix so that it has 2x2 blocks of block matrices.  If
    possible in such a way that the matrix continues to be invertible using the
    classical 2x2 block inversion formulas.
    

## reblock_2x2#assign:BM {trail}
for brevity's sake

## reblock_2x2#for:i in range(1, rowblocks)/for:j in range(1, colblocks)/assign:A {lead}
try to split rows at i and cols at j

## reblock_2x2#return {lead}
else: nothing worked, just split upper left corner
