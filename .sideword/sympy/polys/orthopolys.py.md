---
style: plain
---

## <module> {doc}
Efficient functions for generating orthogonal polynomials. 

## dup_jacobi {doc}
Low-level implementation of Jacobi polynomials. 

## jacobi_poly {doc}
Generates Jacobi polynomial of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    a
        Lower limit of minimal domain for the list of
        coefficients.
    b
        Upper limit of minimal domain for the list of
        coefficients.
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## dup_gegenbauer {doc}
Low-level implementation of Gegenbauer polynomials. 

## gegenbauer_poly {doc}
Generates Gegenbauer polynomial of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    x : optional
    a
        Decides minimal domain for the list of
        coefficients.
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## dup_chebyshevt {doc}
Low-level implementation of Chebyshev polynomials of the 1st kind. 

## chebyshevt_poly {doc}
Generates Chebyshev polynomial of the first kind of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## dup_chebyshevu {doc}
Low-level implementation of Chebyshev polynomials of the 2nd kind. 

## chebyshevu_poly {doc}
Generates Chebyshev polynomial of the second kind of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## dup_hermite {doc}
Low-level implementation of Hermite polynomials. 

## hermite_poly {doc}
Generates Hermite polynomial of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## dup_legendre {doc}
Low-level implementation of Legendre polynomials. 

## legendre_poly {doc}
Generates Legendre polynomial of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    x : optional
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## dup_laguerre {doc}
Low-level implementation of Laguerre polynomials. 

## laguerre_poly {doc}
Generates Laguerre polynomial of degree `n` in `x`.

    Parameters
    ==========

    n : int
        `n` decides the degree of polynomial
    x : optional
    alpha
        Decides minimal domain for the list
        of coefficients.
    polys : bool, optional
        ``polys=True`` returns an expression, otherwise
        (default) returns an expression.
    

## laguerre_poly#if:alpha is not None/assign:K, alpha/arg:alpha {trail}
XXX: ground_field=True

## dup_spherical_bessel_fn {doc}
 Low-level implementation of fn(n, x) 

## dup_spherical_bessel_fn_minus {doc}
 Low-level implementation of fn(-n, x) 
