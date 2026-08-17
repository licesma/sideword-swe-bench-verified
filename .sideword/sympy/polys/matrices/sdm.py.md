---
style: plain
---

## <module> {doc}


Module for the SDM class.



## SDM.extract#assign:rowmap {lead}
rows and cols can contain duplicates e.g. M[[1, 2, 2], [0, 1]]
Build a map from row/col in self to list of rows/cols in output

## SDM.extract#assign:rowset {lead}
Used to efficiently skip zero rows/cols

## SDM.__mul__ {doc}
A * B

## SDM.is_zero_matrix {doc}

        Says whether this matrix has all zero entries.
        

## SDM.is_upper {doc}

        Says whether this matrix is upper-triangular. True can be returned
        even if the matrix is not square.
        

## SDM.is_lower {doc}

        Says whether this matrix is lower-triangular. True can be returned
        even if the matrix is not square.
        

## sdm_matmul#if:K.is_EXRAW {lead}

Should be fast if A and B are very sparse.
Consider e.g. A = B = eye(1000).

The idea here is that we compute C = A*B in terms of the rows of C and
B since the dict of dicts representation naturally stores the matrix as
rows. The ith row of C (Ci) is equal to the sum of Aik * Bk where Bk is
the kth row of B. The algorithm below loops over each nonzero element
Aik of A and if the corresponding row Bj is nonzero then we do
   Ci += Aik * Bk.
To make this more efficient we don't need to loop over all elements Aik.
Instead for each row Ai we compute the intersection of the nonzero
columns in Ai with the nonzero rows in B. That gives the k such that
Aik and Bk are both nonzero. In Python the intersection of two sets
of int can be computed very efficiently.


## sdm_matmul_exraw#assign:zero {lead}

Like sdm_matmul above except that:

- Handles cases like 0*oo -> nan (sdm_matmul skips multipication by zero)
- Uses K.sum (Add(*items)) for efficient addition of Expr


## sdm_matmul_exraw#for:i, Ai in A.items()/for:k in Ai_knz & B_knz {lead}
Nonzero row/column pair

## sdm_matmul_exraw#for:i, Ai in A.items()/for:k in Ai_knz & B_knz/if:zero * Aik == zero/for:j, Bkj in B[k].items() {lead}
This is the main inner loop:

## sdm_matmul_exraw#for:i, Ai in A.items()/for:k in Ai_knz - B_knz {lead}
Zero row in B, check for infinities in A

## sdm_matmul_exraw#for:i, Ai in A.items()/assign:Ci {lead}
Add terms using K.sum (Add(*terms)) for efficiency

## sdm_matmul_exraw#for:k, Bk in B.items() {lead}
Find all infinities in B

## sdm_matmul_exraw#for:k, Bk in B.items()/for:j, Bkj in Bk.items()/if:zero * Bkj != zero/for:i in range(m)/if:Aik == zero {lead}
If Aik is not zero then this was handled above

## sdm_matmul_exraw#for:k, Bk in B.items()/for:j, Bkj in Bk.items()/if:zero * Bkj != zero/for:i in range(m)/if:Aik == zero/if:Cij != zero/else/raise:RuntimeError {lead}
Not sure how we could get here but let's raise an
exception just in case.

## sdm_irref#assign:Arows {lead~1}

Any zeros in the matrix are not stored at all so an element is zero if
its row dict has no index at that key. A row is entirely zero if its
row index is not in the outer dict. Since rref reorders the rows and
removes zero rows we can completely discard the row indices. The first
step then copies the row dicts into a list sorted by the index of the
first nonzero column in each row.

The algorithm then processes each row Ai one at a time. Previously seen
rows are used to cancel their pivot columns from Ai. Then a pivot from
Ai is chosen and is cancelled from all previously seen rows. At this
point Ai joins the previously seen rows. Once all rows are seen all
elimination has occurred and the rows are sorted by pivot column index.

The previously seen rows are stored in two separate groups. The reduced
group consists of all rows that have been reduced to a single nonzero
element (the pivot). There is no need to attempt any further reduction
with these. Rows that still have other nonzeros need to be considered
when Ai is cancelled from the previously seen rows.

A dict nonzerocolumns is used to map from a column index to a set of
previously seen rows that still have a nonzero element in that column.
This means that we can cancel the pivot from Ai into the previously seen
rows without needing to loop over each row that might have a zero in
that column.


## sdm_irref#assign:Arows {lead~2}
Row dicts sorted by index of first nonzero column
(Maybe sorting is not needed/useful.)

## sdm_irref#assign:pivot_row_map {lead}
Each processed row has an associated pivot column.
pivot_row_map maps from the pivot column index to the row dict.
This means that we can represent a set of rows purely as a set of their
pivot indices.

## sdm_irref#assign:reduced_pivots {lead}
Set of pivot indices for rows that are fully reduced to a single nonzero.

## sdm_irref#assign:nonreduced_pivots {lead}
Set of pivot indices for rows not fully reduced

## sdm_irref#assign:nonzero_columns~1 {lead}
Map from column index to a set of pivot indices representing the rows
that have a nonzero at that column.

## sdm_irref#while:Arows/assign:Ai~1 {lead}
Select pivot element and row

## sdm_irref#while:Arows/assign:Ai~2 {lead}
Nonzero columns from fully reduced pivot rows can be removed

## sdm_irref#while:Arows/for:j in nonreduced_pivots & set(Ai) {lead}
Others require full row cancellation

## sdm_irref#while:Arows/if:not Ai {lead}
We have now cancelled previously seen pivots from Ai.
If it is zero then discard it.

## sdm_irref#while:Arows/assign:j {lead}
Choose a pivot from Ai:

## sdm_irref#while:Arows/assign:Aijinv {lead}
Normalise the pivot row to make the pivot 1.

This approach is slow for some domains. Cross cancellation might be
better for e.g. QQ(x) with division delayed to the final steps.

## sdm_irref#while:Arows/for:k in nonzero_columns.pop(j, ()) {lead}
Use Aij to cancel column j from all previously seen rows

## sdm_irref#while:Arows/for:k in nonzero_columns.pop(j, ())/for:l in Ainz & Aknz/if:Akl/else/call:Ak.pop {lead}
Drop nonzero elements

## sdm_irref#assign:pivots {lead}
All done!

## sdm_nullspace_from_rref {doc}
Get nullspace from A which is in RREF

## sdm_particular_from_rref {doc}
Get a particular solution from A which is in RREF
