---
style: plain
---

## gamma {lead}
\##############################################################################
\########################### COMPLETE GAMMA FUNCTION ##########################
\##############################################################################

## lowergamma {lead}
\##############################################################################
\################# LOWER and UPPER INCOMPLETE GAMMA FUNCTIONS #################
\##############################################################################

## lowergamma.eval#import:sympy {lead}
For lack of a better place, we use this one to extract branching
information. The following can be
found in the literature (c/f references given above), albeit scattered:
1) For fixed x != 0, lowergamma(s, x) is an entire function of s
2) For fixed positive integers s, lowergamma(s, x) is an entire
   function of x.
3) For fixed non-positive integers s,
   lowergamma(s, exp(I*2*pi*n)*x) =
             2*pi*I*n*(-1)**(-s)/factorial(-s) + lowergamma(s, x)
   (this follows from lowergamma(s, x).diff(x) = x**(s-1)*exp(-x)).
4) For fixed non-integral s,
   lowergamma(s, x) = x**s*gamma(s)*lowergamma_unbranched(s, x),
   where lowergamma_unbranched(s, x) is an entire function (in fact
   of both s and x), i.e.
   lowergamma(s, exp(2*I*pi*n)*x) = exp(2*pi*I*n*a)*lowergamma(a, x)

## lowergamma.eval#if:a.is_Number {lead}
Special values.

## lowergamma.eval#if:a.is_Number/if:a is S.One {lead}
TODO this should be non-recursive

## uppergamma.eval#if:z.is_Number/if:z is S.NaN/elif:z is S.Zero/return {lead}
TODO: Holds only for Re(a) > 0:

## uppergamma.eval#assign:nx, n {lead}
We extract branching information here. C/f lowergamma.

## uppergamma.eval#if:a.is_Number {lead}
Special values.

## uppergamma.eval#if:a.is_Number/if:a is S.One {lead}
TODO this should be non-recursive

## polygamma {lead}
\##############################################################################
\##################### POLYGAMMA and LOGGAMMA FUNCTIONS #######################
\##############################################################################

## polygamma._eval_aseries#if:N == 0/assign:r {lead}
digamma function series
Abramowitz & Stegun, p. 259, 6.3.18

## polygamma._eval_aseries#if:N == 0/else/assign:fac {lead}
proper polygamma function
Abramowitz & Stegun, p. 260, 6.4.10
We return terms to order higher than O(x**n) on purpose
-- otherwise we would not be able to return any terms for
   quite a long time!

## polygamma.eval#if:n == 0/if:z is S.NaN/elif:z.is_Rational/assign:lookup {lead}
TODO actually *any* n/m can be done, but that is messy

## polygamma.eval#if:n == 0 {post}
TODO n == 1 also can do some rational z

## loggamma.eval#if:z.is_integer/elif:z.is_rational/if:p.is_positive and q == 2 {lead}
Half-integral values:

## loggamma._eval_expand_func#if:z.is_Rational/assign:n {lead}
General rational arguments (u + p/q)
Split z as n + p/q with p < q

## loggamma._eval_aseries#return {lead}
It is very inefficient to first add the order and then do the nseries

## digamma {doc}

    The digamma function is the first derivative of the loggamma function i.e,

    .. math::
        \psi(x) := \frac{\mathrm{d}}{\mathrm{d} z} \log\Gamma(z)
                = \frac{\Gamma'(z)}{\Gamma(z) }

    In this case, ``digamma(z) = polygamma(0, z)``.

    See Also
    ========

    gamma: Gamma function.
    lowergamma: Lower incomplete gamma function.
    uppergamma: Upper incomplete gamma function.
    polygamma: Polygamma function.
    loggamma: Log Gamma function.
    trigamma: Trigamma function.
    sympy.functions.special.beta_functions.beta: Euler Beta function.

    References
    ==========

    .. [1] http://en.wikipedia.org/wiki/Digamma_function
    .. [2] http://mathworld.wolfram.com/DigammaFunction.html
    .. [3] http://functions.wolfram.com/GammaBetaErf/PolyGamma2/
    

## trigamma {doc}

    The trigamma function is the second derivative of the loggamma function i.e,

    .. math::
        \psi^{(1)}(z) := \frac{\mathrm{d}^{2}}{\mathrm{d} z^{2}} \log\Gamma(z).

    In this case, ``trigamma(z) = polygamma(1, z)``.

    See Also
    ========

    gamma: Gamma function.
    lowergamma: Lower incomplete gamma function.
    uppergamma: Upper incomplete gamma function.
    polygamma: Polygamma function.
    loggamma: Log Gamma function.
    digamma: Digamma function.
    sympy.functions.special.beta_functions.beta: Euler Beta function.

    References
    ==========

    .. [1] http://en.wikipedia.org/wiki/Trigamma_function
    .. [2] http://mathworld.wolfram.com/TrigammaFunction.html
    .. [3] http://functions.wolfram.com/GammaBetaErf/PolyGamma2/
    
