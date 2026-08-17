---
style: plain
---

## _doktocsr#for:i, r in enumerate(row)/call:IA.extend/arg:[i]*(r - row[i - 1]) {trail}
if i = 0 nothing is extended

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
