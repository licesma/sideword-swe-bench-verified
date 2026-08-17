---
style: plain
---

## _doktocsr {doc}
Converts a sparse matrix to Compressed Sparse Row (CSR) format.

    Parameters
    ==========

    A : contains non-zero elements sorted by key (row, column)
    JA : JA[i] is the column corresponding to A[i]
    IA : IA[i] contains the index in A for the first non-zero element
        of row[i]. Thus IA[i+1] - IA[i] gives number of non-zero
        elements row[i]. The length of IA is always 1 more than the
        number of rows in the matrix.
    

## _doktocsr#for:i, r in enumerate(row)/call:IA.extend/arg:[i]*(r - row[i - 1]) {trail}
if i = 0 nothing is extended

## _csrtodok {doc}
Converts a CSR representation to DOK representation
