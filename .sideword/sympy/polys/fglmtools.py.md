---
style: plain
---

## <module> {doc}
Implementation of matrix FGLM Groebner basis conversion algorithm. 

## matrix_fglm {doc}

    Converts the reduced Groebner basis ``F`` of a zero-dimensional
    ideal w.r.t. ``O_from`` to a reduced Groebner basis
    w.r.t. ``O_to``.

    References
    ==========

    .. [1] J.C. Faugere, P. Gianni, D. Lazard, T. Mora (1994). Efficient
           Computation of Zero-dimensional Groebner Bases by Change of
           Ordering
    

## matrix_fglm#assign:S {lead}
V contains the normalforms (wrt O_from) of S

## matrix_fglm#assign:L {trail}
(i, j) corresponds to x_i * S[j]

## matrix_fglm#while:True/if:all(_lambda[i] == domain.zero for i in range(s, len(old_basis)))/assign:lt {lead}
there is a linear combination of v by V

## matrix_fglm#while:True/if:all(_lambda[i] == domain.zero for i in range(s, len(old_basis)))/else/assign:P {lead}
v is linearly independent from V

## _update {doc}

    Update ``P`` such that for the updated `P'` `P' v = e_{s}`.
    

## _representing_matrices {doc}

    Compute the matrices corresponding to the linear maps `m \mapsto
    x_i m` for all variables `x_i`.
    

## _basis {doc}

    Computes a list of monomials which are not divisible by the leading
    monomials wrt to ``O`` of ``G``. These monomials are a basis of
    `K[X_1, \ldots, X_n]/(G)`.
    
