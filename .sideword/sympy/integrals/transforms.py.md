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

    This class is mostly used internally; if integrals cannot be computed
    objects representing unevaluated transforms are usually returned.

    The hint ``needeval=True`` can be used to disable returning transform
    objects, and instead raise this exception if an integral cannot be
    computed.
    

## IntegralTransform {doc}

    Base class for integral transforms.

    This class represents unevaluated transforms.

    To implement a concrete transform, derive from this class and implement
    the _compute_transform(f, x, s, **hints) and _as_integral(f, x, s)
    functions. If the transform cannot be computed, raise IntegralTransformError.

    Also set cls._name.

    Implement self._collapse_extra if your function returns more than just a
    number and possibly a convergence condition.
    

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

        This general function handles linearity, but apart from that leaves
        pretty much everything to _compute_transform.

        Standard hints are the following:

        - ``simplify``: whether or not to simplify the result
        - ``noconds``: if True, don't return convergence conditions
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
    

## _rewrite_sin#import:sympy {lead}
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
    

## _rewrite_gamma#import:sympy {post}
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

## _rewrite_gamma#while:args/if:not fact.has(s)/elif:fact.is_Pow or isinstance(fact, exp_) {lead}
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
    

## _simplifyconds {lead}
\#########################################################################
Laplace Transform
\#########################################################################

## _simplifyconds.bigger {doc}
 Return True only if |ex1| > |ex2|, False only if |ex1| < |ex2|.
            Else return None. 

## _simplifyconds.replie {doc}
 simplify x < y 

## _laplace_transform {doc}
 The backend function for Laplace transforms. 

## _laplace_transform.process_conds {doc}
 Turn ``conds`` into a strip and auxiliary conditions. 

## LaplaceTransform {doc}

    Class representing unevaluated Laplace transforms.

    For usage of this class, see the :class:`IntegralTransform` docstring.

    For how to compute Laplace transforms, see the :func:`laplace_transform`
    docstring.
    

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
    

## _fourier_transform#decorator:_noconds_ {lead}
\#########################################################################
Fourier Transform
\#########################################################################

## _fourier_transform {doc}

    Compute a general Fourier-type transform
        F(k) = a int_-oo^oo exp(b*I*x*k) f(x) dx.

    For suitable choice of a and b, this reduces to the standard Fourier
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
    

## <module>#import:sympy {lead}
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
    
