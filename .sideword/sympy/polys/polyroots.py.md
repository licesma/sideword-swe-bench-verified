---
style: plain
---

## <module> {doc}
Algorithms for computing symbolic roots of polynomials. 

## roots_linear {doc}
Returns a list of roots of a linear polynomial.

## roots_quadratic {doc}
Returns a list of roots of a quadratic polynomial. If the domain is ZZ
    then the roots will be sorted with negatives coming before positives.
    The ordering will be the same for any numerical coefficients as long as
    the assumptions tested are correct, otherwise the ordering will not be
    sorted (but will be canonical).
    

## roots_quadratic._sqrt#assign:co {lead}
remove squares from square root since both will be represented
in the results; a similar thing is happening in roots() but
must be duplicated here because not all quadratics are binomials

## roots_cubic {doc}
Returns a list of roots of a cubic polynomial.

    References
    ==========
    [1] https://en.wikipedia.org/wiki/Cubic_function, General formula for roots,
    (accessed November 17, 2014).
    

## roots_cubic#assign:_, a, b, c {lead}
a*x**3 + b*x**2 + c*x + d -> x**3 + a*x**2 + b*x + c

## roots_cubic#assign:p {lead}
x**3 + a*x**2 + b*x + c -> u**3 + p*u + q

## roots_cubic#if:u1 is None/assign:b, c, d/item:a {trail}
a, b, c, d = S.One, a, b, c

## roots_cubic#if:u1 is None/assign:D0 {trail}
b**2 - 3*a*c

## roots_cubic#if:u1 is None/assign:D1 {trail}
2*b**3 - 9*a*b*c + 27*a**2*d

## roots_cubic#if:u1 is None/return {trail}
-(b + uk*C + D0/C/uk)/3/a

## _roots_quartic_euler#assign:x {lead}
solve the resolvent equation

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:sols {lead}
Descartes-Euler method, see [7]

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:p~1 {lead}
Ferrari method, see [1, 2]

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:p~2 {lead}
whether a Piecewise is returned or not
depends on knowing p, so try to put
in a simple form

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:y1 {lead}
p == 0 case

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:root {lead}
if p != 0 then u below is not 0

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:r {trail}
or -q/2 - root

## roots_quartic#if:not d/else/if:g.is_zero/else/assign:u {trail}
primary root of solve(x**3 - r, x)

## roots_quartic#if:not d/else/if:g.is_zero/else/return {lead}
sort it out once they know the values of the coefficients

## roots_binomial {doc}
Returns a list of roots of a binomial polynomial. If the domain is ZZ
    then the roots will be sorted with negatives coming before positives.
    The ordering will be the same for any numerical coefficients as long as
    the assumptions tested are correct, otherwise the ordering will not be
    sorted (but will be canonical).
    

## roots_binomial#assign:neg {lead}
define some parameters that will allow us to order the roots.
If the domain is ZZ this is guaranteed to return roots sorted
with reals before non-real roots and non-real sorted according
to real part and imaginary part, e.g. -1, 1, -1 + I, 2 - I

## roots_binomial#assign:ks {lead}
get the indices in the right order so the computed
roots will be sorted when the domain is ZZ

## roots_binomial#assign:roots, d {lead}
compute the roots

## roots_cyclotomic {doc}
Compute roots of cyclotomic polynomials. 

## roots_cyclotomic#if:not factor/assign:h {lead}
get the indices in the right order so the computed
roots will be sorted

## roots_quintic {doc}

    Calculate exact roots of a solvable quintic
    

## roots_quintic#if:coeff_4 {lead}
Eqn must be of the form x^5 + px^3 + qx^2 + rx + s

## roots_quintic#if:not f.is_irreducible {lead}
Eqn standardized. Algo for solving starts here

## roots_quintic#if:f20.is_irreducible {lead}
Check if f20 has linear factors over domain Z

## roots_quintic#for:_factor in f20.factor_list()[1] {lead}
Now, we know that f is solvable

## roots_quintic#assign:zeta1, zeta2, zeta3, zeta4 {lead}
zeta = a fifth root of unity

## roots_quintic#if:not comp(test, 0, tol) {lead}
Comparing floats

## roots_quintic#assign:R1~1 {lead}
Now we have correct order of l's

## roots_quintic#assign:R1~2 {lead}
Simplifying improves performance a lot for exact expressions

## roots_quintic#import:sympy.solvers.solvers {lead}
Solve imported here. Causing problems if imported as 'solve'
and hence the changed name

## roots_quintic#assign:u, v {lead}
Now we have various Res values. Each will be a list of five
values. We have to pick one r value from those five for each Res

## roots_quintic#assign:r4_n {lead}
Evaluated numbers suffixed with _n
We will use evaluated numbers for calculation. Much faster.

## roots_quintic#for:i in range(5)~3/for:j in range(5)/assign:r3temp_n {lead}
Again storing away the exact number and using
evaluated numbers in computations

## roots_quintic#for:i in range(5)~3/else/return {trail}
fall back to normal solve

## roots_quintic#assign:x1 {lead}
Now, we have r's so we can get roots

## roots_quintic#assign:saw {lead}
Now check if solutions are distinct

## roots_quintic#for:r in result/if:r in saw/return {lead}
Roots were identical. Abort, return []
and fall back to usual solve

## _integer_basis#if:len(monoms) == 1 {lead}
Special case for two-term polynominals

## preprocess_roots {doc}
Try to get rid of symbolic coefficients from ``poly``. 

## preprocess_roots#if:poly.get_domain().is_Poly and all(c.is_term for c in poly.rep.coeffs()) {lead}
TODO: This is fragile. Figure out how to make this independent of construct_domain().

## roots#if:isinstance(f, list)/else/try/else/if:f.length() == 2 and n > 2/assign:con, dep {lead}
check for foo**n in constant if dep is c*gen**m

## roots._try_decompose {doc}
Find roots using functional decomposition. 

## roots._try_heuristics {doc}
Find roots using formulas and some tricks. 

## roots#assign:dumgens {lead}
Convert the generators to symbols

## roots#if:f.get_domain().is_QQ_I {lead}
Use EX instead of ZZ_I or QQ_I

## roots#call:result.update {lead}
adding zero roots after non-trivial roots have been translated
