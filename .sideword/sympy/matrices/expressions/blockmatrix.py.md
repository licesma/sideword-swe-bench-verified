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

## BlockMatrix.__new__#if:not isMat(rows)/if:ok/for:c in range(len(rows[0])) {lead}
same number of cols for each matrix in each col

## BlockMatrix.__new__#if:not isMat(rows)/if:not ok/assign:ok {lead}
same total cols in each row

## BlockMatrix._eval_transpose#assign:matrices {lead}
Flip all the individual matrices

## BlockMatrix._eval_transpose#assign:M~1 {lead}
Make a copy

## BlockMatrix._eval_transpose#assign:M~2 {lead}
Transpose the block structure

## BlockMatrix._entry#for:row_block, numrows in enumerate(self.rowblocksizes) {lead}
Find row entry

## bc_dist {doc}
 Turn  a*[X, Y] into [a*X, a*Y] 

## blockinverse_2x2#if:isinstance(expr.arg, BlockMatrix) and expr.arg.blockshape == (2, 2)/assign:[[A, B], [C, D]] {lead}
Cite: The Matrix Cookbook Section 9.1.3

## deblock {doc}
 Flatten a BlockMatrix of BlockMatrices 

## deblock#assign:bb/arg:wrap {trail}
everything is a block

## reblock_2x2 {doc}
 Reblock a BlockMatrix so that it has 2x2 blocks of block matrices 

## reblock_2x2#assign:BM {trail}
for brevity's sake
