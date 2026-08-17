---
style: plain
---

## <module> {doc}

This example illustrates the Gibbs phenomenon.

It also calculates the Wilbraham-Gibbs constant by two approaches:

1) calculating the fourier series of the step function and determining the
first maximum.
2) evaluating the integral for si(pi).

See:
 * https://en.wikipedia.org/wiki/Gibbs_phenomena


## l2_inner_product {doc}

    Calculates the L2 inner product (a, b) over the domain lim.
    

## l2_projection {doc}

    L2 projects the function f on the basis over the domain lim.
    

## series {doc}

    Normalizes the series.
    

## msolve {doc}

    Finds the first root of f(x) to the left of 0.

    The x0 and dx below are tailored to get the correct result for our
    particular function --- the general solver often overshoots the first
    solution.
    

## main#assign:L[0] {lead}
next 2 lines equivalent to L = l2_gram_schmidt(L, (x, -pi, pi)), but faster:
