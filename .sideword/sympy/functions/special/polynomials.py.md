---
style: plain
---

## <module> {doc}

This module mainly implements special orthogonal polynomials.

See also functions.combinatorial.numbers which contains some
combinatorial polynomials.



## OrthogonalPolynomial {doc}
Base class for orthogonal polynomials.
    

## jacobi {lead}
----------------------------------------------------------------------------
Jacobi polynomials


## jacobi.eval#if:a == b {lead}
Simplify to other polynomials
P^{a, a}_n(x)

## jacobi.eval#if:a == b/elif:b == -a/return {lead}
P^{a, -a}_n(x)

## jacobi.eval#if:not n.is_Number/if:x.could_extract_minus_sign() {lead}
Symbolic result P^{a,b}_n(x)
P^{a,b}_n(-x)  --->  (-1)**n * P^{b,a}_n(-x)

## jacobi.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## jacobi.eval#if:not n.is_Number/if:x == S.One/elif:x is S.Infinity/if:n.is_positive/if:(a + b + 2*n).is_integer {lead}
Make sure a+b+2*n \notin Z

## jacobi.eval#if:not n.is_Number/else/return {lead}
n is a given fixed integer, evaluate into polynomial

## jacobi.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## jacobi.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, a, b, x {lead}
Diff wrt a

## jacobi.fdiff#if:argindex == 1/elif:argindex == 3/assign:n, a, b, x {lead}
Diff wrt b

## jacobi.fdiff#if:argindex == 1/elif:argindex == 4/assign:n, a, b, x {lead}
Diff wrt x

## jacobi._eval_rewrite_as_polynomial#if:n.is_negative or n.is_integer is False {lead}
Make sure n \in N

## gegenbauer {lead}
----------------------------------------------------------------------------
Gegenbauer polynomials


## gegenbauer.eval#if:n.is_negative {lead}
For negative n the polynomials vanish
See http://functions.wolfram.com/Polynomials/GegenbauerC3/03/01/03/0012/

## gegenbauer.eval#if:a == S.Half {lead}
Some special values for fixed a

## gegenbauer.eval#if:not n.is_Number/if:x == S.NegativeOne {lead}
Handle this before the general sign extraction rule

## gegenbauer.eval#if:not n.is_Number/if:x.could_extract_minus_sign() {lead}
Symbolic result C^a_n(x)
C^a_n(-x)  --->  (-1)**n * C^a_n(x)

## gegenbauer.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## gegenbauer.eval#if:not n.is_Number/else/return {lead}
n is a given fixed integer, evaluate into polynomial

## gegenbauer.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## gegenbauer.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, a, x {lead}
Diff wrt a

## gegenbauer.fdiff#if:argindex == 1/elif:argindex == 3/assign:n, a, x {lead}
Diff wrt x

## chebyshevt {lead}
----------------------------------------------------------------------------
Chebyshev polynomials of first and second kind


## chebyshevt.eval#if:not n.is_Number/if:x.could_extract_minus_sign() {lead}
Symbolic result T_n(x)
T_n(-x)  --->  (-1)**n * T_n(x)

## chebyshevt.eval#if:not n.is_Number/if:n.could_extract_minus_sign() {lead}
T_{-n}(x)  --->  T_n(x)

## chebyshevt.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## chebyshevt.eval#if:not n.is_Number/else/if:n.is_negative {lead}
n is a given fixed integer, evaluate into polynomial

## chebyshevt.eval#if:not n.is_Number/else/if:n.is_negative/return {lead}
T_{-n}(x) == T_n(x)

## chebyshevt.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## chebyshevt.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, x {lead}
Diff wrt x

## chebyshevu.eval#if:not n.is_Number/if:x.could_extract_minus_sign() {lead}
Symbolic result U_n(x)
U_n(-x)  --->  (-1)**n * U_n(x)

## chebyshevu.eval#if:not n.is_Number/if:n.could_extract_minus_sign() {lead}
U_{-n}(x)  --->  -U_{n-2}(x)

## chebyshevu.eval#if:not n.is_Number/if:n.could_extract_minus_sign()/if:n == S.NegativeOne/return {lead}
n can not be -1 here

## chebyshevu.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## chebyshevu.eval#if:not n.is_Number/else/if:n.is_negative {lead}
n is a given fixed integer, evaluate into polynomial

## chebyshevu.eval#if:not n.is_Number/else/if:n.is_negative/if:n == S.NegativeOne {lead}
U_{-n}(x)  --->  -U_{n-2}(x)

## chebyshevu.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## chebyshevu.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, x {lead}
Diff wrt x

## legendre {lead}
----------------------------------------------------------------------------
Legendre polynomials and Associated Legendre polynomials


## legendre.eval#if:not n.is_Number/if:x.could_extract_minus_sign() {lead}
Symbolic result L_n(x)
L_n(-x)  --->  (-1)**n * L_n(x)

## legendre.eval#if:not n.is_Number/if:n.could_extract_minus_sign() and not(-n - 1).could_extract_minus_sign() {lead}
L_{-n}(x)  --->  L_{n-1}(x)

## legendre.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## legendre.eval#if:not n.is_Number/else/if:n.is_negative {lead}
n is a given fixed integer, evaluate into polynomial;
L_{-n}(x)  --->  L_{n-1}(x)

## legendre.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## legendre.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, x {lead}
Diff wrt x
Find better formula, this is unsuitable for x = +/-1
http://www.autodiff.org/ad16/Oral/Buecker_Legendre.pdf says
at x = 1:
   n*(n + 1)/2            , m = 0
   oo                     , m = 1
   -(n-1)*n*(n+1)*(n+2)/4 , m = 2
   0                      , m = 3, 4, ..., n

at x = -1
   (-1)**(n+1)*n*(n + 1)/2       , m = 0
   (-1)**n*oo                    , m = 1
   (-1)**n*(n-1)*n*(n+1)*(n+2)/4 , m = 2
   0                             , m = 3, 4, ..., n

## assoc_legendre.eval#if:m.could_extract_minus_sign()/return {lead}
P^{-m}_n  --->  F * P^m_n

## assoc_legendre.eval#if:m == 0/return {lead}
P^0_n  --->  L_n

## assoc_legendre.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## assoc_legendre.fdiff#if:argindex == 1/elif:argindex == 2/raise:ArgumentIndexError {lead}
Diff wrt m

## assoc_legendre.fdiff#if:argindex == 1/elif:argindex == 3/assign:n, m, x {lead}
Diff wrt x
Find better formula, this is unsuitable for x = 1

## hermite {lead}
----------------------------------------------------------------------------
Hermite polynomials


## hermite.eval#if:not n.is_Number/if:x.could_extract_minus_sign() {lead}
Symbolic result H_n(x)
H_n(-x)  --->  (-1)**n * H_n(x)

## hermite.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## hermite.eval#if:not n.is_Number/else/if:n.is_negative {lead}
n is a given fixed integer, evaluate into polynomial

## hermite.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## hermite.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, x {lead}
Diff wrt x

## laguerre {lead}
----------------------------------------------------------------------------
Laguerre polynomials


## laguerre.eval#if:not n.is_Number/if:n.could_extract_minus_sign() and not(-n - 1).could_extract_minus_sign() {lead}
Symbolic result L_n(x)
L_{n}(-x)  --->  exp(-x) * L_{-n-1}(x)
L_{-n}(x)  --->  exp(x) * L_{n-1}(-x)

## laguerre.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## laguerre.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## laguerre.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, x {lead}
Diff wrt x

## laguerre._eval_rewrite_as_polynomial#if:n.is_negative {lead}
Make sure n \in N_0

## assoc_laguerre.eval#if:alpha.is_zero {lead}
L_{n}^{0}(x)  --->  L_{n}(x)

## assoc_laguerre.eval#if:not n.is_Number/if:x.is_zero {lead}
We can evaluate for some special values of x

## assoc_laguerre.eval#if:not n.is_Number/else/if:n.is_negative {lead}
n is a given fixed integer, evaluate into polynomial

## assoc_laguerre.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## assoc_laguerre.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, alpha, x {lead}
Diff wrt alpha

## assoc_laguerre.fdiff#if:argindex == 1/elif:argindex == 3/assign:n, alpha, x {lead}
Diff wrt x

## assoc_laguerre._eval_rewrite_as_polynomial#if:n.is_negative or n.is_integer is False {lead}
Make sure n \in N_0
