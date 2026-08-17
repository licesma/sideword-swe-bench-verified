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

## banded#try/assign:_ {lead}
fails with ValueError if any keys are not ints

## banded.rc#assign:r {lead}
return row,col coord of diagonal start

## banded#for:d, v in args[-1].items() {lead}
first handle objects with size

## banded#for:d, v in args[-1].items()/if:isinstance(v, (list, tuple)) {lead}
note: only list and tuple are recognized since this
will allow other Basic objects like Tuple
into the matrix if so desired

## banded#assign:s/arg:None {trail}
to expand matrices

## banded#if:rows is not None and rows < s.rows {lead}
check for dim errors here

## banded.update#if:v {lead}
update smat and make sure there are
no collisions
