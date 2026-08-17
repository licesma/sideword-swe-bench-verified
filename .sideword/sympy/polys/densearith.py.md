---
style: plain
---

## <module> {doc}
Arithmetics for dense recursive polynomials in ``K[x]`` or ``K[X]``. 

## dup_mul#if:n < 100/else/assign:n2 {lead}
Use Karatsuba's algorithm (divide and conquer), see e.g.:
Joris van der Hoeven, Relax But Don't Be Too Lazy,
J. Symbolic Computation, 11 (2002), section 3.1.1.

## dup_ff_div#while:True/if:dr < dg/elif:dr == _dr and not K.is_Exact/assign:r {lead}
remove leading term created by rounding error
