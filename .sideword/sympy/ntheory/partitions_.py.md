---
style: plain
---

## _a {doc}
 Compute the inner sum in HRR formula [1]_

    References
    ==========

    .. [1] http://msp.org/pjm/1956/6-1/pjm-v6-n1-p18-p.pdf

    

## _a#assign:k2 {trail}
k2 = p^e

## _a#if:k1 == 1/if:p == 2 {lead}
k  = p^e

## _d {doc}

    Compute the sinh term in the outer sum of the HRR formula.
    The constants sqrt(2/3*pi) and sqrt(8) must be precomputed.
    

## npartitions#assign:pbits {lead}
Estimate number of bits in p(n). This formula could be tidied

## npartitions#if:M > 10**5/raise:ValueError {trail}
Corresponds to n > 1.7e11

## npartitions#for:q in range(1, M)/assign:p {lead}
On average, the terms decrease rapidly in magnitude.
Dynamically reducing the precision greatly improves
performance.
