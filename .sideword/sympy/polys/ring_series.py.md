---
style: plain
---

## <module> {doc}
Power series evaluation and manipulation using sparse Polynomials

Implementing a new function
---------------------------

There are a few things to be kept in mind when adding a new function here::

    - The implementation should work on all possible input domains/rings.
      Special cases include the ``EX`` ring and a constant term in the series
      to be expanded. There can be two types of constant terms in the series:

        + A constant value or symbol.
        + A term of a multivariate series not involving the generator, with
          respect to which the series is to expanded.

      Strictly speaking, a generator of a ring should not be considered a
      constant. However, for series expansion both the cases need similar
      treatment (as the user does not care about inner details), i.e, use an
      addition formula to separate the constant part and the variable part (see
      rs_sin for reference).

    - All the algorithms used here are primarily designed to work for Taylor
      series (number of iterations in the algo equals the required order).
      Hence, it becomes tricky to get the series of the right order if a
      Puiseux series is input. Use rs_puiseux? in your function if your
      algorithm is not designed to handle fractional powers.

Extending rs_series
-------------------

To make a function work with rs_series you need to do two things::

    - Many sure it works with a constant term (as explained above).
    - If the series contains constant terms, you might need to extend its ring.
      You do so by adding the new terms to the rings as generators.
      ``PolyRing.compose`` and ``PolyRing.add_gens`` are two functions that do
      so and need to be called every time you expand a series containing a
      constant term.

Look at rs_sin and rs_series for further reference.



## _giant_steps {doc}
Return a list of precision steps for the Newton's method

## rs_puiseux2 {doc}

    Return the puiseux series for `f(p, q, x, prec)`.

    To be used when function ``f`` is implemented only for regular series.
    

## _get_constant_term {doc}
Return constant term in p with respect to x

    Note that it is not simply `p[R.zero_monom]` as there might be multiple
    generators in the ring R. We want the `x`-free term which can contain other
    generators.
    

## _series_inversion1#if:prec == int(prec) {lead}
giant_steps does not seem to work with PythonRational numbers with 1 as
denominator. This makes sure such a number is converted to integer.

## _series_inversion1#if:c != one/assign:p1 {lead}
TODO add check that it is a unit

## _coefficient_t {doc}
Coefficient of `x_i**j` in p, where ``t`` = (i, j)

## rs_series_from_list#expr:""" See Also ======== sympy.polys.rings.PolyRing.compose """ {lead}
TODO: Add this when it is documented in Sphinx

## rs_series_from_list#assign:pj {lead}
optimize using rs_square

## rs_fun#if:zm in p {lead}
separate the constant term of the series
compute the univariate series f(_x, .., 'x', sum(nv))

## mul_xin {doc}

    Return `p*x_i**n`.

    `x\_i` is the ith variable in ``p``.
    

## _nth_root1 {doc}

    Univariate series expansion of the nth root of ``p``.

    The Newton method is used.
    

## rs_nth_root#if:_has_constant_term(p - 1, x)/if:R.domain is EX/else/try {trail}
RealElement doesn't support

## rs_nth_root#if:_has_constant_term(p - 1, x)/if:R.domain is EX/else/try/assign:const/arg:c**Rational(1, n) {trail}
exponentiation with mpq object

## rs_nth_root#if:_has_constant_term(p - 1, x)/if:R.domain is EX/else/try/except:ValueError {trail}
as exponent

## _exp1 {doc}
Helper function for `rs\_exp`. 

## rs_exp#if:c/return {lead}
Makes use of SymPy functions to evaluate the values of the cos/sin
of the constant term.

## _atan {doc}

    Expansion using formula.

    Faster on very small and univariate series.
    

## rs_atan#assign:dp {lead}
Instead of using a closed form formula, we differentiate atan(p) to get
`1/(1+p**2) * dp`, whose series expansion is much easier to calculate.
Finally we integrate to get back atan

## rs_asin#if:x in R.gens/if:len(p) > 20 {lead}
get a good value

## _tan1 {doc}

    Helper function of :func:`rs_tan`.

    Return the series expansion of tan of a univariate series using Newton's
    method. It takes advantage of the fact that series expansion of atan is
    easier than that of tan.

    Consider `f(x) = y - \arctan(x)`
    Let r be a root of f(x) found using Newton's method.
    Then `f(r) = 0`
    Or `y = \arctan(x)` where `x = \tan(y)` as required.
    

## rs_tan#if:c/assign:t2 {lead}
Makes use of SymPy functions to evaluate the values of the cos/sin
of the constant term.

## rs_cot#if:rs_is_puiseux(p, x) {lead}
It can not handle series like `p = x + x*y` where the coefficient of the
linear term in the series variable is symbolic.

## rs_sin#if:c/return {lead}
Makes use of SymPy cos, sin functions to evaluate the values of the
cos/sin of the constant term.

## rs_sin#if:len(p) > 20 and R.ngens == 1 {lead}
Series is calculated in terms of tan as its evaluation is fast.

## rs_cos#if:c/assign:p_cos {lead}
Makes use of SymPy cos, sin functions to evaluate the values of the
cos/sin of the constant term.

## rs_cos#if:len(p) > 20 and R.ngens == 1 {lead}
Series is calculated in terms of tan as its evaluation is fast.

## rs_cos_sin {doc}

    Return the tuple ``(rs_cos(p, x, prec)`, `rs_sin(p, x, prec))``.

    Is faster than calling rs_cos and rs_sin separately
    

## _atanh {doc}

    Expansion using formula

    Faster for very small and univariate series
    

## rs_atanh#assign:dp {lead}
Instead of using a closed form formula, we differentiate atanh(p) to get
`1/(1-p**2) * dp`, whose series expansion is much easier to calculate.
Finally we integrate to get back atanh

## _tanh {doc}

    Helper function of :func:`rs_tanh`

    Return the series expansion of tanh of a univariate series using Newton's
    method. It takes advantage of the fact that series expansion of atanh is
    easier than that of tanh.

    See Also
    ========

    _tanh
    

## rs_compose_add#if:dp {lead}
`dp` is the multiplicity of the zeroes of the resultant;
these zeroes are missed in this computation so they are put here.
if p1 and p2 are monic irreducible polynomials,
there are zeroes in the resultant
if and only if p1 = p2 ; in fact in that case p1 and p2 have a
root in common, so gcd(p1, p2) != 1; being p1 and p2 irreducible
this means p1 = p2

## rs_min_pow {doc}
Find the minimum power of `a` in the series expansion of expr

## _rs_series#assign:args {lead}
TODO Use _parallel_dict_from_expr instead of sring as sring is
inefficient. For details, read the todo in sring.

## _rs_series#if:not any(arg.has(Function) for arg in args) and not expr.is_Function {lead}
expr does not contain any function to be expanded

## _rs_series#if:not expr.has(a)/elif:expr.is_Function/assign:R {lead}
Why do we need to compose these three rings?

We want to use a simple domain (like ``QQ`` or ``RR``) but they don't
support symbolic coefficients. We need a ring that for example lets
us have `sin(1)` and `cos(1)` as coefficients if we are expanding
`sin(x + 1)`. The ``EX`` domain allows all symbolic coefficients, but
that makes it very complex and hence slow.

To solve this problem, we add only those symbolic elements as
generators to our ring, that we need. Here, series_inner might
involve terms like `sin(4)`, `exp(a)`, etc, which are not there in
R1 or R. Hence, we compose these three rings to create one that has
the generators of all three.

## _rs_series#if:not expr.has(a)/elif:expr.is_Mul/for:arg in args {trail}
XXX Looks redundant

## _rs_series#if:not expr.has(a)/elif:isinstance(expr, Expr) and expr.is_constant() {lead}
The `is_constant` method is buggy hence we check it at the end.
See issue #9786 for details.

## rs_series#if:prec_got >= prec/else/for:more in range(1, 9) {lead}
increase the requested number of terms to get the desired
number keep increasing (up to 9) until the received order
is different than the original order and then predict how
many additional terms are needed
