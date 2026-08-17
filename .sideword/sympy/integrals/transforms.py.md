---
style: plain
---

## <module> {doc}
 Integral Transforms 

## IntegralTransformError {lead}
\#########################################################################
Helpers / Utilities
\#########################################################################

## IntegralTransformError {doc}

    Exception raised in relation to problems computing transforms.

    Explanation
    ===========

    This class is mostly used internally; if integrals cannot be computed
    objects representing unevaluated transforms are usually returned.

    The hint ``needeval=True`` can be used to disable returning transform
    objects, and instead raise this exception if an integral cannot be
    computed.
    

## IntegralTransform.function {doc}
 The function to be transformed. 

## IntegralTransform.function_variable {doc}
 The dependent variable of the function to be transformed. 

## IntegralTransform.transform_variable {doc}
 The independent transform variable. 

## IntegralTransform.free_symbols {doc}

        This method returns the symbols that will exist when the transform
        is evaluated.
        

## IntegralTransform.doit {doc}

        Try to evaluate the transform in closed form.

        Explanation
        ===========

        This general function handles linearity, but apart from that leaves
        pretty much everything to _compute_transform.

        Standard hints are the following:

        - ``simplify``: whether or not to simplify the result
        - ``noconds``: if True, do not return convergence conditions
        - ``needeval``: if True, raise IntegralTransformError instead of
                        returning IntegralTransform objects

        The default values of these hints depend on the concrete transform,
        usually the default is
        ``(simplify, noconds, needeval) = (True, False, False)``.
        

## IntegralTransform.doit#if:fn.is_Add/for:x in res/if:len(x) == 2/call:extra.append {lead}
only a condition

## IntegralTransform.doit#if:fn.is_Add/for:x in res/if:len(x) == 2/elif:len(x) > 2/assign:extra {lead}
some region parameters and a condition (Mellin, Laplace)

## IntegralTransform.doit#assign:coeff, rest {lead~1}
TODO handle derivatives etc

## IntegralTransform.doit#assign:coeff, rest {lead~2}
pull out constant coefficients

## _noconds_ {doc}

    This is a decorator generator for dropping convergence conditions.

    Explanation
    ===========

    Suppose you define a function ``transform(*args)`` which returns a tuple of
    the form ``(result, cond1, cond2, ...)``.

    Decorating it ``@_noconds_(default)`` will add a new keyword argument
    ``noconds`` to it. If ``noconds=True``, the return value will be altered to
    be only ``result``, whereas if ``noconds=False`` the return value will not
    be altered.

    The default value of the ``noconds`` keyword will be ``default`` (i.e. the
    argument of this function).
    

## _default_integrator {lead}
\#########################################################################
Mellin Transform
\#########################################################################

## _mellin_transform {doc}
 Backend function to compute Mellin transforms. 

## _mellin_transform#assign:s {lead}
We use a fresh dummy, because assumptions on s might drop conditions on
convergence of the integral.

## _mellin_transform#if:not F.is_Piecewise {trail}
XXX can this work if integration gives continuous result now?

## _mellin_transform.process_conds {doc}

        Turn ``cond`` into a strip (a, b), and auxiliary conditions.
        

## MellinTransform {doc}

    Class representing unevaluated Mellin transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute Mellin transforms, see the :func:`mellin_transform`
    docstring.
    

## _rewrite_sin#assign:m, n {lead}
(This is a separate function because it is moderately complicated,
 and I want to doctest it.)
We want to use pi/sin(pi*x) = gamma(x)*gamma(1-x).
But there is one comlication: the gamma functions determine the
inegration contour in the definition of the G-function. Usually
it would not matter if this is slightly shifted, unless this way
we create an undefined function!
So we try to write this in such a way that the gammas are
eminently on the right side of the strip.

## _rewrite_sin#assign:r/arg:-m*a - n.as_real_imag()[0] {trail}
Don't use re(n), does not expand

## MellinTransformStripError {doc}

    Exception raised by _rewrite_gamma. Mainly for internal use.
    

## _rewrite_gamma#assign:a_, b_ {lead}
Our strategy will be as follows:
1) Guess a constant c such that the inversion integral should be
   performed wrt s'=c*s (instead of plain s). Write s for s'.
2) Process all factors, rewrite them independently as gamma functions in
   argument s, or exponentials of s.
3) Try to transform all gamma functions s.t. they have argument
   a+s or a-s.
4) Check that the resulting G function parameters are valid.
5) Combine all the exponentials.

## _rewrite_gamma.left {doc}

        Decide whether pole at c lies to the left of the fundamental strip.
        

## _rewrite_gamma.left#assign:c {lead}
heuristically, this is the best chance for us to solve the inequalities

## _rewrite_gamma.left#if:a_.free_symbols or b_.free_symbols or c.free_symbols/return {trail}
XXX

## _rewrite_gamma.left#if:a_.free_symbols or b_.free_symbols or c.free_symbols/return {post}
raise IntegralTransformError('Inverse Mellin', f,
                    'Could not determine position of singularity %s'
                    ' relative to fundamental strip' % c)

## _rewrite_gamma#assign:s_multipliers~1 {lead}
1)

## _rewrite_gamma#assign:numer, denom {lead}
2)

## _rewrite_gamma#assign:numer_gammas {lead}
*_gammas will contain pairs (a, c) representing Gamma(a*s + c)

## _rewrite_gamma#assign:exponentials {lead}
exponentials will contain bases for exponentials of s

## _rewrite_gamma.linear_arg {doc}
 Test if arg is of form a*s+b, raise exception if not. 

## _rewrite_gamma#while:args/if:not fact.has(s) {lead}
constants

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:fact.is_Pow or isinstance(fact, exp) {lead}
exponentials

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:fact.is_polynomial(s) {lead}
linear factors

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:fact.is_polynomial(s)/if:p.degree() != 1/assign:coeff {lead}
We completely factor the poly. For this we need the roots.
Now roots() only works in some cases (low degree), and CRootOf
only works without parameters. So try both...

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:fact.is_polynomial(s)/if:left(c, is_numer) {lead}
Now need to convert s - c

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:isinstance(fact, sin)/assign:a {lead}
We try to re-write all trigs as gammas. This is not in
general the best strategy, since sometimes this is impossible,
but rewriting as exponentials would work. However trig functions
in inverse mellin transforms usually all come from simplifying
gamma terms, so this should work.

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:isinstance(fact, sin)/if:is_numer/assign:gamma1, gamma2, fac_ {lead}
No problem with the poles.

## _rewrite_gamma#assign:an, ap, bm, bq {lead}
3)

## _rewrite_gamma#for:gammas, plus, minus, is_numer in [(numer_gammas, an, bm, True), (denom_gammas, bq, ap, False)]/while:gammas/if:a != -1 and a != +1/assign:p {lead}
We use the gamma function multiplication theorem.

## _rewrite_gamma#assign:arg {lead~1}
4)
TODO

## _rewrite_gamma#assign:arg {lead~2}
5)

## _rewrite_gamma#call:an.sort {lead}
for testability, sort the arguments

## _inverse_mellin_transform {doc}
 A helper for the real inverse_mellin_transform function, this one here
        assumes x to be real and positive. 

## _inverse_mellin_transform#assign:F {lead}
Actually, we won't try integration at all. Instead we use the definition
of the Meijer G function as a fairly general inverse mellin transform.

## _inverse_mellin_transform#for:g in [factor(F), expand_mul(F), expand(F)]/if:g.is_Add/assign:ress~1 {lead}
do all terms separately

## _inverse_mellin_transform#for:g in [factor(F), expand_mul(F), expand(F)]/if:as_meijerg/else/if:h.is_Piecewise and len(h.args) == 3/assign:h {lead}
XXX we break modularity here!

## _inverse_mellin_transform#for:g in [factor(F), expand_mul(F), expand(F)]/assign:cond~1 {lead}
We must ensure that the integral along the line we want converges,
and return that value.
See [L], 5.2

## _inverse_mellin_transform#for:g in [factor(F), expand_mul(F), expand(F)]/assign:cond~2 {lead}
Note: we allow ">=" here, this corresponds to convergence if we let
limits go to oo symmetrically. ">" corresponds to absolute convergence.

## InverseMellinTransform {doc}

    Class representing unevaluated inverse Mellin transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute inverse Mellin transforms, see the
    :func:`inverse_mellin_transform` docstring.
    

## InverseMellinTransform._compute_transform#call:hints.pop {lead}
IntegralTransform's doit will cause this hint to exist, but
InverseMellinTransform should ignore it

## _simplifyconds {lead}
\#########################################################################
Laplace Transform
\#########################################################################

## _simplifyconds.bigger {doc}
 Return True only if |ex1| > |ex2|, False only if |ex1| < |ex2|.
            Else return None. 

## _simplifyconds.replie {doc}
 simplify x < y 

## expand_dirac_delta {doc}

    Expand an expression involving DiractDelta to get it as a linear
    combination of DiracDelta functions.
    

## _laplace_transform {doc}
 The backend function for Laplace transforms.

    This backend assumes that the frontend has already split sums
    such that `f` is to an addition anymore.
    

## _laplace_transform.process_conds {doc}
 Turn ``conds`` into a strip and auxiliary conditions. 

## _laplace_transform#assign:a, aux {trail}
XXX is [0] always the right one?

## _laplace_deep_collect {doc}

    This is an internal helper function that traverses through the epression
    tree of `f(t)` and collects arguments. The purpose of it is that
    anything like `f(w*t-1*t-c)` will be written as `f((w-1)*t-c)` such that
    it can match `f(a*t+b)`.
    

## _laplace_build_rules {doc}

    This is an internal helper function that returns the table of Laplace
    transfrom rules in terms of the time variable `t` and the frequency
    variable `s`.  It is used by `_laplace_apply_rules`.
    

## _laplace_build_rules#assign:laplace_transform_rules/item:(a, a/s, S.true, S.Zero, dco) {lead}
( time domain,
  laplace domain,
  condition, convergence plane, preparation function )

Catch constant (would otherwise be treated by 2.12)

## _laplace_build_rules#assign:laplace_transform_rules/item:(DiracDelta(a*t-b), exp(-s*b/a)/Abs(a), Or(And(a>0, b>=0), And(a<0, b<=0)), S.Zero, dco) {lead}
DiracDelta rules

## _laplace_build_rules#assign:laplace_transform_rules/item:(1, 1/s, S.true, S.Zero, dco) {lead}
Rules from http://eqworld.ipmnet.ru/en/auxiliary/inttrans/
2.1

## _laplace_build_rules#assign:laplace_transform_rules/item:(Heaviside(a*t-b), exp(-s*b/a)/s, And(a>0, b>0), S.Zero, dco) {lead}
2.2 expressed in terms of Heaviside

## _laplace_build_rules#assign:laplace_transform_rules/item:(t, 1/s**2, S.true, S.Zero, dco) {lead}
2.3

## _laplace_build_rules#assign:laplace_transform_rules/item:(1/(a*t+b), -exp(-b/a*s)*Ei(-b/a*s)/a, a>0, S.Zero, dco) {lead}
2.4

## _laplace_build_rules#assign:laplace_transform_rules/item:(1/sqrt(a*t+b), sqrt(a*pi/s)*exp(b/a*s)*erfc(sqrt(b/a*s))/a, a>0, S.Zero, dco) {lead}
2.5 and 2.6 are covered by 2.11
2.7

## _laplace_build_rules#assign:laplace_transform_rules/item:(sqrt(t)/(t+b), sqrt(pi/s)-pi*sqrt(b)*exp(b*s)*erfc(sqrt(b*s)), S.true, S.Zero, dco) {lead}
2.8

## _laplace_build_rules#assign:laplace_transform_rules/item:((a*t+b)**(-S(3)/2), 2*b**(-S(1)/2)-2*(pi*s/a)**(S(1)/2)*exp(b/a*s)*erfc(sqrt(b/a*s))/a, a>0, S.Zero, dco) {lead}
2.9

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**(S(1)/2)*(t+a)**(-1), (pi/s)**(S(1)/2)-pi*a**(S(1)/2)*exp(a*s)*erfc(sqrt(a*s)), S.true, S.Zero, dco) {lead}
2.10

## _laplace_build_rules#assign:laplace_transform_rules/item:(1/(a*sqrt(t) + t**(3/2)), pi*a**(S(1)/2)*exp(a*s)*erfc(sqrt(a*s)), S.true, S.Zero, dco) {lead}
2.11

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n, gamma(n+1)/s**(n+1), n>-1, S.Zero, dco) {lead}
2.12

## _laplace_build_rules#assign:laplace_transform_rules/item:((a*t+b)**n, lowergamma(n+1, b/a*s)*exp(-b/a*s)/s**(n+1)/a, And(n>-1, a>0), S.Zero, dco) {lead}
2.13

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n/(t+a), a**n*gamma(n+1)*lowergamma(-n,a*s), n>-1, S.Zero, dco) {lead}
2.14

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(a*t-tau), exp(-tau)/(s-a), S.true, a, dco) {lead}
3.1

## _laplace_build_rules#assign:laplace_transform_rules/item:(t*exp(a*t-tau), exp(-tau)/(s-a)**2, S.true, a, dco) {lead}
3.2

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n*exp(a*t), gamma(n+1)/(s-a)**(n+1), n>-1, a, dco) {lead}
3.3

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-a*t**2), sqrt(pi/4/a)*exp(s**2/4/a)*erfc(s/sqrt(4*a)), a>0, S.Zero, dco) {lead}
3.4 and 3.5 cannot be covered here because they are
    sums and only the individual sum terms will get here.
3.6

## _laplace_build_rules#assign:laplace_transform_rules/item:(t*exp(-a*t**2), 1/(2*a)-2/sqrt(pi)/(4*a)**(S(3)/2)*s*erfc(s/sqrt(4*a)), S.true, S.Zero, dco) {lead}
3.7

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-a/t), 2*sqrt(a/s)*besselk(1, 2*sqrt(a*s)), a>=0, S.Zero, dco) {lead}
3.8

## _laplace_build_rules#assign:laplace_transform_rules/item:(sqrt(t)*exp(-a/t), S(1)/2*sqrt(pi/s**3)*(1+2*sqrt(a*s))*exp(-2*sqrt(a*s)), a>=0, S.Zero, dco) {lead}
3.9

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-a/t)/sqrt(t), sqrt(pi/s)*exp(-2*sqrt(a*s)), a>=0, S.Zero, dco) {lead}
3.10

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-a/t)/(t*sqrt(t)), sqrt(pi/a)*exp(-2*sqrt(a*s)), a>0, S.Zero, dco) {lead}
3.11

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n*exp(-a/t), 2*(a/s)**((n+1)/2)*besselk(n+1, 2*sqrt(a*s)), a>0, S.Zero, dco) {lead}
3.12

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-2*sqrt(a*t)), s**(-1)-sqrt(pi*a)*s**(-S(3)/2)*exp(a/s)*erfc(sqrt(a/s)), S.true, S.Zero, dco) {lead}
3.13

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-2*sqrt(a*t))/sqrt(t), (pi/s)**(S(1)/2)*exp(a/s)*erfc(sqrt(a/s)), S.true, S.Zero, dco) {lead}
3.14

## _laplace_build_rules#assign:laplace_transform_rules/item:(sinh(a*t), a/(s**2-a**2), S.true, Abs(a), dco) {lead}
4.1

## _laplace_build_rules#assign:laplace_transform_rules/item:(sinh(a*t)**2, 2*a**2/(s**3-4*a**2*s**2), S.true, Abs(2*a), dco) {lead}
4.2

## _laplace_build_rules#assign:laplace_transform_rules/item:(sinh(a*t)/t, log((s+a)/(s-a))/2, S.true, a, dco) {lead}
4.3

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n*sinh(a*t), gamma(n+1)/2*((s-a)**(-n-1)-(s+a)**(-n-1)), n>-2, Abs(a), dco) {lead}
4.4

## _laplace_build_rules#assign:laplace_transform_rules/item:(sinh(2*sqrt(a*t)), sqrt(pi*a)/s/sqrt(s)*exp(a/s), S.true, S.Zero, dco) {lead}
4.5

## _laplace_build_rules#assign:laplace_transform_rules/item:(sqrt(t)*sinh(2*sqrt(a*t)), pi**(S(1)/2)*s**(-S(5)/2)*(s/2+a)*exp(a/s)*erf(sqrt(a/s))-a**(S(1)/2)*s**(-2), S.true, S.Zero, dco) {lead}
4.6

## _laplace_build_rules#assign:laplace_transform_rules/item:(sinh(2*sqrt(a*t))/sqrt(t), pi**(S(1)/2)*s**(-S(1)/2)*exp(a/s)*erf(sqrt(a/s)), S.true, S.Zero, dco) {lead}
4.7

## _laplace_build_rules#assign:laplace_transform_rules/item:(sinh(sqrt(a*t))**2/sqrt(t), pi**(S(1)/2)/2*s**(-S(1)/2)*(exp(a/s)-1), S.true, S.Zero, dco) {lead}
4.8

## _laplace_build_rules#assign:laplace_transform_rules/item:(cosh(a*t), s/(s**2-a**2), S.true, Abs(a), dco) {lead}
4.9

## _laplace_build_rules#assign:laplace_transform_rules/item:(cosh(a*t)**2, (s**2-2*a**2)/(s**3-4*a**2*s**2), S.true, Abs(2*a), dco) {lead}
4.10

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n*cosh(a*t), gamma(n+1)/2*((s-a)**(-n-1)+(s+a)**(-n-1)), n>-1, Abs(a), dco) {lead}
4.11

## _laplace_build_rules#assign:laplace_transform_rules/item:(cosh(2*sqrt(a*t)), 1/s+sqrt(pi*a)/s/sqrt(s)*exp(a/s)*erf(sqrt(a/s)), S.true, S.Zero, dco) {lead}
4.12

## _laplace_build_rules#assign:laplace_transform_rules/item:(sqrt(t)*cosh(2*sqrt(a*t)), pi**(S(1)/2)*s**(-S(5)/2)*(s/2+a)*exp(a/s), S.true, S.Zero, dco) {lead}
4.13

## _laplace_build_rules#assign:laplace_transform_rules/item:(cosh(2*sqrt(a*t))/sqrt(t), pi**(S(1)/2)*s**(-S(1)/2)*exp(a/s), S.true, S.Zero, dco) {lead}
4.14

## _laplace_build_rules#assign:laplace_transform_rules/item:(cosh(sqrt(a*t))**2/sqrt(t), pi**(S(1)/2)/2*s**(-S(1)/2)*(exp(a/s)+1), S.true, S.Zero, dco) {lead}
4.15

## _laplace_build_rules#assign:laplace_transform_rules/item:(log(a*t), -log(s/a+S.EulerGamma)/s, a>0, S.Zero, dco) {lead}
5.1

## _laplace_build_rules#assign:laplace_transform_rules/item:(log(1+a*t), -exp(s/a)/s*Ei(-s/a), S.true, S.Zero, dco) {lead}
5.2

## _laplace_build_rules#assign:laplace_transform_rules/item:(log(a*t+b), (log(b)-exp(s/b/a)/s*a*Ei(-s/b))/s*a, a>0, S.Zero, dco) {lead}
5.3

## _laplace_build_rules#assign:laplace_transform_rules/item:(log(t)/sqrt(t), -sqrt(pi/s)*(log(4*s)+S.EulerGamma), S.true, S.Zero, dco) {lead}
5.4 is covered by 5.7
5.5

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**n*log(t), gamma(n+1)*s**(-n-1)*(digamma(n+1)-log(s)), n>-1, S.Zero, dco) {lead}
5.6 is covered by 5.7
5.7

## _laplace_build_rules#assign:laplace_transform_rules/item:(log(a*t)**2, ((log(s/a)+S.EulerGamma)**2+pi**2/6)/s, a>0, S.Zero, dco) {lead}
5.8

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(-a*t)*log(t), -(log(s+a)+S.EulerGamma)/(s+a), S.true, -a, dco) {lead}
5.9

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(omega*t), omega/(s**2+omega**2), S.true, S.Zero, dco) {lead}
6.1

## _laplace_build_rules#assign:laplace_transform_rules/item:(Abs(sin(omega*t)), omega/(s**2+omega**2)*coth(pi*s/2/omega), omega>0, S.Zero, dco) {lead}
6.2

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(omega*t)/t, atan(omega/s), S.true, S.Zero, dco) {lead}
6.3 and 6.4 are covered by 1.8
6.5 is covered by 1.8 together with 2.5
6.6

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(omega*t)**2/t, log(1+4*omega**2/s**2)/4, S.true, S.Zero, dco) {lead}
6.7

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(omega*t)**2/t**2, omega*atan(2*omega/s)-s*log(1+4*omega**2/s**2)/4, S.true, S.Zero, dco) {lead}
6.8

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(2*sqrt(a*t)), sqrt(pi*a)/s/sqrt(s)*exp(-a/s), a>0, S.Zero, dco) {lead}
6.9

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(2*sqrt(a*t))/t, pi*erf(sqrt(a/s)), a>0, S.Zero, dco) {lead}
6.10

## _laplace_build_rules#assign:laplace_transform_rules/item:(cos(omega*t), s/(s**2+omega**2), S.true, S.Zero, dco) {lead}
6.11

## _laplace_build_rules#assign:laplace_transform_rules/item:(cos(omega*t)**2, (s**2+2*omega**2)/(s**2+4*omega**2)/s, S.true, S.Zero, dco) {lead}
6.12

## _laplace_build_rules#assign:laplace_transform_rules/item:(sqrt(t)*cos(2*sqrt(a*t)), sqrt(pi)/2*s**(-S(5)/2)*(s-2*a)*exp(-a/s), a>0, S.Zero, dco) {lead}
6.13 is covered by 1.9 together with 2.5
6.14 and 6.15 cannot be done with this method, the respective sum
      parts do not converge. Solve elsewhere if really needed.
6.16

## _laplace_build_rules#assign:laplace_transform_rules/item:(cos(2*sqrt(a*t))/sqrt(t), sqrt(pi/s)*exp(-a/s), a>0, S.Zero, dco) {lead}
6.17

## _laplace_build_rules#assign:laplace_transform_rules/item:(sin(a*t)*sin(b*t), 2*a*b*s/(s**2+(a+b)**2)/(s**2+(a-b)**2), S.true, S.Zero, dco) {lead}
6.18

## _laplace_build_rules#assign:laplace_transform_rules/item:(cos(a*t)*sin(b*t), b*(s**2-a**2+b**2)/(s**2+(a+b)**2)/(s**2+(a-b)**2), S.true, S.Zero, dco) {lead}
6.19

## _laplace_build_rules#assign:laplace_transform_rules/item:(cos(a*t)*cos(b*t), s*(s**2+a**2+b**2)/(s**2+(a+b)**2)/(s**2+(a-b)**2), S.true, S.Zero, dco) {lead}
6.20

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(b*t)*sin(a*t), a/((s-b)**2+a**2), S.true, b, dco) {lead}
6.21

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(b*t)*cos(a*t), (s-b)/((s-b)**2+a**2), S.true, b, dco) {lead}
6.22

## _laplace_build_rules#assign:laplace_transform_rules/item:(erf(a*t), exp(s**2/(2*a)**2)*erfc(s/(2*a))/s, a>0, S.Zero, dco) {lead}
7.1

## _laplace_build_rules#assign:laplace_transform_rules/item:(erf(sqrt(a*t)), sqrt(a)/sqrt(s+a)/s, a>0, S.Zero, dco) {lead}
7.2

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(a*t)*erf(sqrt(a*t)), sqrt(a)/sqrt(s)/(s-a), a>0, a, dco) {lead}
7.3

## _laplace_build_rules#assign:laplace_transform_rules/item:(erf(sqrt(a/t)/2), (1-exp(-sqrt(a*s)))/s, a>0, S.Zero, dco) {lead}
7.4

## _laplace_build_rules#assign:laplace_transform_rules/item:(erfc(sqrt(a*t)), (sqrt(s+a)-sqrt(a))/sqrt(s+a)/s, a>0, S.Zero, dco) {lead}
7.5

## _laplace_build_rules#assign:laplace_transform_rules/item:(exp(a*t)*erfc(sqrt(a*t)), 1/(s+sqrt(a*s)), a>0, S.Zero, dco) {lead}
7.6

## _laplace_build_rules#assign:laplace_transform_rules/item:(erfc(sqrt(a/t)/2), exp(-sqrt(a*s))/s, a>0, S.Zero, dco) {lead}
7.7

## _laplace_build_rules#assign:laplace_transform_rules/item:(besselj(n, a*t), a**n/(sqrt(s**2+a**2)*(s+sqrt(s**2+a**2))**n), And(a>0, n>-1), S.Zero, dco) {lead}
8.1, 8.2

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**b*besselj(n, a*t), 2**n/sqrt(pi)*gamma(n+S.Half)*a**n*(s**2+a**2)**(-n-S.Half), And(And(a>0, n>-S.Half), Eq(b, n)), S.Zero, dco) {lead}
8.3, 8.4

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**b*besselj(n, a*t), 2**(n+1)/sqrt(pi)*gamma(n+S(3)/2)*a**n*s*(s**2+a**2)**(-n-S(3)/2), And(And(a>0, n>-1), Eq(b, n+1)), S.Zero, dco) {lead}
8.5

## _laplace_build_rules#assign:laplace_transform_rules/item:(besselj(0, 2*sqrt(a*t)), exp(-a/s)/s, a>0, S.Zero, dco) {lead}
8.6

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**(b)*besselj(n, 2*sqrt(a*t)), a**(n/2)*s**(-n-1)*exp(-a/s), And(And(a>0, n>-1), Eq(b, n*S.Half)), S.Zero, dco) {lead}
8.7, 8.8

## _laplace_build_rules#assign:laplace_transform_rules/item:(besselj(0, a*sqrt(t**2+b*t)), exp(b*s-b*sqrt(s**2+a**2))/sqrt(s**2+a**2), b>0, S.Zero, dco) {lead}
8.9

## _laplace_build_rules#assign:laplace_transform_rules/item:(besseli(n, a*t), a**n/(sqrt(s**2-a**2)*(s+sqrt(s**2-a**2))**n), And(a>0, n>-1), Abs(a), dco) {lead}
8.10, 8.11

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**b*besseli(n, a*t), 2**n/sqrt(pi)*gamma(n+S.Half)*a**n*(s**2-a**2)**(-n-S.Half), And(And(a>0, n>-S.Half), Eq(b, n)), Abs(a), dco) {lead}
8.12

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**b*besseli(n, a*t), 2**(n+1)/sqrt(pi)*gamma(n+S(3)/2)*a**n*s*(s**2-a**2)**(-n-S(3)/2), And(And(a>0, n>-1), Eq(b, n+1)), Abs(a), dco) {lead}
8.13

## _laplace_build_rules#assign:laplace_transform_rules/item:(t**(b)*besseli(n, 2*sqrt(a*t)), a**(n/2)*s**(-n-1)*exp(a/s), And(And(a>0, n>-1), Eq(b, n*S.Half)), S.Zero, dco) {lead}
8.15, 8.16

## _laplace_build_rules#assign:laplace_transform_rules/item:(bessely(0, a*t), -2/pi*asinh(s/a)/sqrt(s**2+a**2), a>0, S.Zero, dco) {lead}
8.17

## _laplace_build_rules#assign:laplace_transform_rules/item:(besselk(0, a*t), (log(s+sqrt(s**2-a**2)))/(sqrt(s**2-a**2)), a>0, Abs(a), dco) {lead}
8.18

## _laplace_cr {doc}

    Internal helper function that will return `(f, a, c)` unless `**hints`
    contains `noconds=True`, in which case it will only return `f`.
    

## _laplace_rule_timescale {doc}

    This internal helper function tries to apply the time-scaling rule of the
    Laplace transform and returns `None` if it cannot do it.

    Time-scaling means the following: if $F(s)$ is the Laplace transform of,
    $f(t)$, then, for any $a>0$, the Laplace transform of $f(at)$ will be
    $\frac1a F(\frac{s}{a})$. This scaling will also affect the transform's
    convergence plane.
    

## _laplace_rule_heaviside {doc}

    This internal helper function tries to transform a product containing the
    `Heaviside` function and returns `None` if it cannot do it.
    

## _laplace_rule_exp {doc}

    This internal helper function tries to transform a product containing the
    `exp` function and returns `None` if it cannot do it.
    

## _laplace_rule_trig {doc}

    This internal helper function tries to transform a product containing a
    trigonometric function (`sin`, `cos`, `sinh`, `cosh`, ) and returns
    `None` if it cannot do it.
    

## _laplace_rule_trig#assign:trigrules {lead}
All of the rules have a very similar form: trig(y)*z is matched, and then
two copies of the Laplace transform of z are shifted in the s Domain
and added with a weight; see rules 1.6 to 1.9 in
http://eqworld.ipmnet.ru/en/auxiliary/inttrans/laplace1.pdf
The parameters in the tuples are (fm, nu, s1, s2, sd):
  fm: Function to match
  nu: Number of the rule, for debug purposes
  s1: weight of the sum, 'I' for sin and '1' for all others
  s2: sign of the second copy of the Laplace transform of z
  sd: shift direction; shift along real or imaginary axis if `1` or `I`

## _laplace_rule_trig#for:trigrule in trigrules/if:ma1/if:ma2/try/if:sd==1 {lead}
The convergence plane changes only if the shift has been
done along the real axis:

## _laplace_rule_diff {doc}

    This internal helper function tries to transform an expression containing
    a derivative of an undefined function and returns `None` if it cannot
    do it.
    

## _laplace_apply_rules {doc}

    Helper function for the class LaplaceTransform.

    This function does a Laplace transform based on rules and, after
    applying the rules, hands the rest over to `_laplace_transform`, which
    will attempt to integrate.

    If it is called with `doit=False`, then it will instead return
    `LaplaceTransform` objects.
    

## LaplaceTransform {doc}

    Class representing unevaluated Laplace transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute Laplace transforms, see the :func:`laplace_transform`
    docstring.
    

## laplace_transform#if:isinstance(f, MatrixBase) and hasattr(f, 'applyfunc')/if:conds and legacy_matrix/with:ignore_warnings(SymPyDeprecationWarning) {lead}
Temporarily disable the deprecation warning for non-Expr objects
in Matrix

## _inverse_laplace_transform {doc}
 The backend function for inverse Laplace transforms. 

## _inverse_laplace_transform#import:sympy.integrals.meijerint/item:meijerint_inversion {post}
There are two strategies we can try:
1) Use inverse mellin transforms - related by a simple change of variables.
2) Use the inversion integral.

## _inverse_laplace_transform.pw_simp {doc}
 Simplify a piecewise expression from hyperexpand. 

## _inverse_laplace_transform.pw_simp#if:len(args) != 3 {lead}
XXX we break modularity here!

## _inverse_laplace_transform#if:f.is_Piecewise/return {lead}
many of the functions called below can't work with piecewise
(b/c it has a bool in args)

## _inverse_laplace_transform#return {lead}
TODO it would be nice to fix cosh and sinh ... simplify messes these
     exponentials up

## InverseLaplaceTransform {doc}

    Class representing unevaluated inverse Laplace transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute inverse Laplace transforms, see the
    :func:`inverse_laplace_transform` docstring.
    

## _fast_inverse_laplace {doc}
Fast inverse Laplace transform of rational function including RootSum

## _fourier_transform#decorator:_noconds_ {lead}
\#########################################################################
Fourier Transform
\#########################################################################

## _fourier_transform {doc}

    Compute a general Fourier-type transform

    .. math::

        F(k) = a \int_{-\infty}^{\infty} e^{bixk} f(x)\, dx.

    For suitable choice of *a* and *b*, this reduces to the standard Fourier
    and inverse Fourier transforms.
    

## FourierTypeTransform {doc}
 Base class for Fourier transforms.

## FourierTransform {doc}

    Class representing unevaluated Fourier transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute Fourier transforms, see the :func:`fourier_transform`
    docstring.
    

## InverseFourierTransform {doc}

    Class representing unevaluated inverse Fourier transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute inverse Fourier transforms, see the
    :func:`inverse_fourier_transform` docstring.
    

## _sine_cosine_transform#decorator:_noconds_ {lead}
\#########################################################################
Fourier Sine and Cosine Transform
\#########################################################################

## _sine_cosine_transform {doc}

    Compute a general sine or cosine-type transform
        F(k) = a int_0^oo b*sin(x*k) f(x) dx.
        F(k) = a int_0^oo b*cos(x*k) f(x) dx.

    For suitable choice of a and b, this reduces to the standard sine/cosine
    and inverse sine/cosine transforms.
    

## SineCosineTypeTransform {doc}

    Base class for sine and cosine transforms.
    Specify cls._kern.
    

## SineTransform {doc}

    Class representing unevaluated sine transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute sine transforms, see the :func:`sine_transform`
    docstring.
    

## InverseSineTransform {doc}

    Class representing unevaluated inverse sine transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute inverse sine transforms, see the
    :func:`inverse_sine_transform` docstring.
    

## CosineTransform {doc}

    Class representing unevaluated cosine transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute cosine transforms, see the :func:`cosine_transform`
    docstring.
    

## InverseCosineTransform {doc}

    Class representing unevaluated inverse cosine transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute inverse cosine transforms, see the
    :func:`inverse_cosine_transform` docstring.
    

## _hankel_transform#decorator:_noconds_ {lead}
\#########################################################################
Hankel Transform
\#########################################################################

## _hankel_transform {doc}

    Compute a general Hankel transform

    .. math:: F_\nu(k) = \int_{0}^\infty f(r) J_\nu(k r) r \mathrm{d} r.
    

## HankelTypeTransform {doc}

    Base class for Hankel transforms.
    

## HankelTransform {doc}

    Class representing unevaluated Hankel transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute Hankel transforms, see the :func:`hankel_transform`
    docstring.
    

## InverseHankelTransform {doc}

    Class representing unevaluated inverse Hankel transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute inverse Hankel transforms, see the
    :func:`inverse_hankel_transform` docstring.
    
