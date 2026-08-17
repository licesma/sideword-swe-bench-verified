---
style: numpy
---

## <module> {doc}
Functions for generating interesting polynomials, e.g. for benchmarking. 

## swinnerton_dyer_poly {doc}
Generates n-th Swinnerton-Dyer polynomial in `x`.

    Parameters
    ----------
    n : int
        `n` decides the order of polynomial
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## cyclotomic_poly {doc}
Generates cyclotomic polynomial of order `n` in `x`.

    Parameters
    ----------
    n : int
        `n` decides the order of polynomial
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## symmetric_poly {doc}
Generates symmetric polynomial of order `n`.

    Returns a Poly object when ``polys=True``, otherwise
    (default) returns an expression.
    

## symmetric_poly#assign:gens {lead}
TODO: use an explicit keyword argument when Python 2 support is dropped

## random_poly {doc}
Generates a polynomial of degree ``n`` with coefficients in
    ``[inf, sup]``.

    Parameters
    ----------
    x
        `x` is the independent term of polynomial
    n : int
        `n` decides the order of polynomial
    inf
        Lower limit of range in which coefficients lie
    sup
        Upper limit of range in which coefficients lie
    domain : optional
         Decides what ring the coefficients are supposed
         to belong. Default is set to Integers.
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## interpolating_poly {doc}
Construct Lagrange interpolating polynomial for ``n``
    data points. If a sequence of values are given for ``X`` and ``Y``
    then the first ``n`` values will be used.
    

## fateman_poly_F_1 {doc}
Fateman's GCD benchmark: trivial GCD 

## dmp_fateman_poly_F_1 {doc}
Fateman's GCD benchmark: trivial GCD 

## fateman_poly_F_2 {doc}
Fateman's GCD benchmark: linearly dense quartic inputs 

## dmp_fateman_poly_F_2 {doc}
Fateman's GCD benchmark: linearly dense quartic inputs 

## fateman_poly_F_3 {doc}
Fateman's GCD benchmark: sparse inputs (deg f ~ vars f) 

## dmp_fateman_poly_F_3 {doc}
Fateman's GCD benchmark: sparse inputs (deg f ~ vars f) 

## <module>#import:sympy.polys.rings {lead}
A few useful polynomials from Wang's paper ('78).
