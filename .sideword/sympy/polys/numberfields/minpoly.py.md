---
style: plain
---

## <module> {doc}
Minimal polynomials for algebraic numbers.

## _choose_factor {doc}

    Return a factor having root ``v``
    It is assumed that one of the factors has root ``v``.
    

## _choose_factor#while:prec1 <= prec/assign:fe {lead}
when dealing with non-Rational numbers we usually evaluate
with `subs` argument but we only need a ballpark evaluation

## _choose_factor#while:prec1 <= prec/for:n in subsets(range(bound), k=len(symbols), repetition=True) {lead}
assign integers [0, n) to symbols (if any)

## _choose_factor#while:prec1 <= prec/for:n in subsets(range(bound), k=len(symbols), repetition=True)/assign:candidates {lead}
evaluate the expression at these points

## _choose_factor#while:prec1 <= prec/for:n in subsets(range(bound), k=len(symbols), repetition=True)/if:any(i in _illegal for i, _ in candidates) {lead}
if we get invalid numbers (e.g. from division by zero)
we try again

## _choose_factor#while:prec1 <= prec/for:n in subsets(range(bound), k=len(symbols), repetition=True)/assign:can {lead}
find the smallest two -- if they differ significantly
then we assume we have found the factor that becomes
0 when v is substituted into it

## _choose_factor#while:prec1 <= prec/for:n in subsets(range(bound), k=len(symbols), repetition=True)/if:b > a * 10**6 {trail}
XXX what to use?

## _separate_sq#assign:a {lead}
p = c1*sqrt(q1) + ... + cn*sqrt(qn) -> a = [(c1, q1), .., (cn, qn)]

## _separate_sq#if:a[-1][1] is S.One/return {lead}
there are no surds

## _minimal_polynomial_sq#assign:p~2 {lead}
eliminate the square roots

## _minimal_polynomial_sq#if:n == 1 {lead}
_separate_sq eliminates field extensions in a minimal way, so that
if n = 1 then `p = constant*(minimal_polynomial(p))`
if n > 1 it contains the minimal polynomial as a factor.

## _minimal_polynomial_sq#assign:factors {lead}
by construction `p` has root `pn`
the minimal polynomial is the factor vanishing in x = pn

## _minpoly_op_algebraic_element#if:op is Add/if:dom == QQ {lead}
mp1a = mp1.subs({x: x - y})

## _minpoly_op_algebraic_element#if:op is Mul and deg1 == 1 or deg2 == 1/return {lead}
if deg1 = 1, then mp1 = x - a; mp1a = x - y - a;
r = mp2(x - a), so that `r` is irreducible

## _invertx {doc}

    Returns ``expand_mul(x**degree(p, x)*p.subs(x, 1/x))``
    

## _muly {doc}

    Returns ``_mexpand(y**deg*p.subs({x:x / y}))``
    

## _minpoly_add {doc}

    returns ``minpoly(Add(*a), dom, x)``
    

## _minpoly_mul {doc}

    returns ``minpoly(Mul(*a), dom, x)``
    

## _minpoly_sin {doc}

    Returns the minimal polynomial of ``sin(ex)``
    see http://mathworld.wolfram.com/TrigonometryAngles.html
    

## _minpoly_sin#if:a is pi/if:c.is_rational/if:q.is_prime/assign:a {lead}
for a = pi*p/q with q odd prime, using chebyshevt
write sin(q*a) = mp(sin(a))*sin(a);
the roots of mp(x) are sin(pi*p/q) for p = 1,..., q - 1

## _minpoly_sin#if:a is pi/if:c.is_rational/if:n % 2 == 1/assign:a~1 {lead}
for a = pi*p/q with q odd, use
sin(q*a) = 0 to see that the minimal polynomial must be
a factor of dup_chebyshevt(n, ZZ)

## _minpoly_cos {doc}

    Returns the minimal polynomial of ``cos(ex)``
    see http://mathworld.wolfram.com/TrigonometryAngles.html
    

## _minpoly_cos#if:a is pi/if:c.is_rational/assign:n {lead}
for a = pi*p/q, cos(q*a) =T_q(cos(a)) = (-1)**p

## _minpoly_tan {doc}

    Returns the minimal polynomial of ``tan(ex)``
    see https://github.com/sympy/sympy/issues/21430
    

## _minpoly_exp {doc}

    Returns the minimal polynomial of ``exp(ex)``
    

## _minpoly_exp#if:a == I*pi/if:c.is_rational/assign:factors {lead}
x**(2*q) = product(factors)

## _minpoly_rootof {doc}

    Returns the minimal polynomial of a ``CRootOf`` object.
    

## _minpoly_compose#if:dom.is_QQ and _is_sum_surds(ex)/assign:ex {lead}
eliminate the square roots

## _minpoly_compose#if:ex.is_Add/elif:ex.is_Mul/if:r[True] and dom == QQ/assign:mp2 {lead}
use the fact that in SymPy canonicalization products of integers
raised to rational powers are organized in relatively prime
bases, and that in ``base**(n/d)`` a perfect power is
simplified with the root
Powers of -1 have to be treated separately to preserve sign.

## minimal_polynomial#if:ex.is_number/assign:ex {lead}
not sure if it's always needed but try it for numbers (issue 8354)

## _minpoly_groebner.bottom_up_scan {doc}

        Transform a given algebraic expression *ex* into a multivariate
        polynomial, by introducing fresh variables with defining equations.

        Explanation
        ===========

        The critical elements of the algebraic expression *ex* are root
        extractions, instances of :py:class:`~.AlgebraicNumber`, and negative
        powers.

        When we encounter a root extraction or an :py:class:`~.AlgebraicNumber`
        we replace this expression with a fresh variable ``a_i``, and record
        the defining polynomial for ``a_i``. For example, if ``a_0**(1/3)``
        occurs, we will replace it with ``a_1``, and record the new defining
        polynomial ``a_1**3 - a_0``.

        When we encounter a negative power we transform it into a positive
        power by algebraically inverting the base. This means computing the
        minimal polynomial in ``x`` for the base, inverting ``x`` modulo this
        poly (which generates a new polynomial) and then substituting the
        original base expression for ``x`` in this last polynomial.

        We return the transformed expression, and we record the defining
        equations for new symbols using the ``update_mapping()`` function.

        

## _minpoly_groebner.simpler_inverse {doc}

        Returns True if it is more likely that the minimal polynomial
        algorithm works better with the inverse
        

## _minpoly_groebner#if:ex.is_AlgebraicNumber/else/if:res is None/assign:result {lead}
by construction G[-1] has root `ex`

## minpoly {doc}
This is a synonym for :py:func:`~.minimal_polynomial`.
