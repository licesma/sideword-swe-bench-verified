---
style: plain
---

## ddm_iadd {doc}
a += b

## ddm_isub {doc}
a -= b

## ddm_ineg {doc}
a  <--  -a

## ddm_imatmul {doc}
a += b @ c

## ddm_irref {doc}
a  <--  rref(a)

## ddm_irref#assign:m {lead}
a is (m x n)

## ddm_irref#for:j in range(n)/assign:aij {lead}
pivot

## ddm_irref#for:j in range(n)/if:not aij {lead}
zero-pivot

## ddm_irref#for:j in range(n)/if:not aij/for:ip in range(i+1, m)/if:aij {lead}
row-swap

## ddm_irref#for:j in range(n)/if:not aij/for:ip in range(i+1, m)/else/continue {lead}
next column

## ddm_irref#for:j in range(n)/assign:ai {lead}
normalise row

## ddm_irref#for:j in range(n)/for:l in range(j, n)/assign:ai[l] {trail}
ai[j] = one

## ddm_irref#for:j in range(n)/for:k, ak in enumerate(a) {lead}
eliminate above and below to the right

## ddm_irref#for:j in range(n)/for:k, ak in enumerate(a)/assign:ak[j] {trail}
ak[j] = zero

## ddm_irref#for:j in range(n)/call:pivots.append {lead}
next row

## ddm_irref#for:j in range(n)/if:i >= m {lead}
no more rows?

## ddm_idet {doc}
a  <--  echelon(a); return det

## ddm_idet#param:a {post}
Fraction-free Gaussian elimination
https://www.math.usm.edu/perry/Research/Thesis_DRL.pdf

## ddm_idet#assign:m {lead}
a is (m x n)

## ddm_idet#assign:uf {lead}
uf keeps track of the effect of row swaps and multiplies

## ddm_idet#for:j in range(n-1)/if:not a[j][j] {lead}
if zero on the diagonal need to swap

## ddm_idet#for:j in range(n-1)/if:not a[j][j]/for:l in range(j+1, n)/else/return {lead}
unable to swap: det = 0

## ddm_idet#for:j in range(n-1)/for:i in range(j+1, n)/if:a[i][j]/assign:uf {lead}
account for multiplying row i by b

## ddm_idet#assign:prod {lead}
triangular det is product of diagonal

## ddm_idet#if:not is_field {lead}
incorporate swaps and multiplies

## ddm_iinv#assign:m {lead}
a is (m x n)

## ddm_ilu_split {doc}
L, U  <--  LU(U)

## ddm_ilu {doc}
a  <--  LU(a)

## ddm_ilu#for:i in range(min(m, n))/if:not a[i][i]/for:ip in range(i+1, m)/else/continue {lead}
M = Matrix([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 2]])

## ddm_ilu_solve {doc}
x  <--  solve(L*U*x = swaps(b))

## ddm_ilu_solve#assign:y {lead}
solve Ly = b

## ddm_ilu_solve#for:k in range(o)~2 {lead}
Solve Ux = y
