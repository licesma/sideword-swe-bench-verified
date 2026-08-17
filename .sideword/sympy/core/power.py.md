---
style: plain
---

## isqrt {doc}
Return the largest integer less than or equal to sqrt(n).

## isqrt#if:n < 4503599761588224 {lead}
Fast path: with IEEE 754 binary64 floats and a correctly-rounded
math.sqrt, int(math.sqrt(n)) works for any integer n satisfying 0 <= n <
4503599761588224 = 2**52 + 2**27. But Python doesn't guarantee either
IEEE 754 format floats *or* correct rounding of math.sqrt, so check the
answer and fall back to the slow method if necessary.

## integer_nthroot#if:HAS_GMPY and n < 2**63/if:HAS_GMPY >= 2 {lead}
Currently it works only for n < 2**63, else it produces TypeError
sympy issue: https://github.com/sympy/sympy/issues/18374
gmpy2 issue: https://github.com/aleaxit/gmpy/issues/257

## _integer_nthroot_python#try {lead}
Get initial estimate for Newton's method. Care must be taken to
avoid overflow

## _integer_nthroot_python#if:guess > 2**50/assign:xprev, x {lead}
Newton iteration

## _integer_nthroot_python#assign:t {lead}
Compensate

## _integer_nthroot_python#return/item:int(x)/arg:x {trail}
int converts long to int if possible

## Pow {doc}

    Defines the expression x**y as "x raised to a power y"

    .. deprecated:: 1.7

       Using arguments that aren't subclasses of :class:`~.Expr` in core
       operators (:class:`~.Mul`, :class:`~.Add`, and :class:`~.Pow`) is
       deprecated. See :ref:`non-expr-args-deprecated` for details.

    Singleton definitions involving (0, 1, -1, oo, -oo, I, -I):

    +--------------+---------+-----------------------------------------------+
    | expr         | value   | reason                                        |
    +==============+=========+===============================================+
    | z**0         | 1       | Although arguments over 0**0 exist, see [2].  |
    +--------------+---------+-----------------------------------------------+
    | z**1         | z       |                                               |
    +--------------+---------+-----------------------------------------------+
    | (-oo)**(-1)  | 0       |                                               |
    +--------------+---------+-----------------------------------------------+
    | (-1)**-1     | -1      |                                               |
    +--------------+---------+-----------------------------------------------+
    | S.Zero**-1   | zoo     | This is not strictly true, as 0**-1 may be    |
    |              |         | undefined, but is convenient in some contexts |
    |              |         | where the base is assumed to be positive.     |
    +--------------+---------+-----------------------------------------------+
    | 1**-1        | 1       |                                               |
    +--------------+---------+-----------------------------------------------+
    | oo**-1       | 0       |                                               |
    +--------------+---------+-----------------------------------------------+
    | 0**oo        | 0       | Because for all complex numbers z near        |
    |              |         | 0, z**oo -> 0.                                |
    +--------------+---------+-----------------------------------------------+
    | 0**-oo       | zoo     | This is not strictly true, as 0**oo may be    |
    |              |         | oscillating between positive and negative     |
    |              |         | values or rotating in the complex plane.      |
    |              |         | It is convenient, however, when the base      |
    |              |         | is positive.                                  |
    +--------------+---------+-----------------------------------------------+
    | 1**oo        | nan     | Because there are various cases where         |
    | 1**-oo       |         | lim(x(t),t)=1, lim(y(t),t)=oo (or -oo),       |
    |              |         | but lim( x(t)**y(t), t) != 1.  See [3].       |
    +--------------+---------+-----------------------------------------------+
    | b**zoo       | nan     | Because b**z has no limit as z -> zoo         |
    +--------------+---------+-----------------------------------------------+
    | (-1)**oo     | nan     | Because of oscillations in the limit.         |
    | (-1)**(-oo)  |         |                                               |
    +--------------+---------+-----------------------------------------------+
    | oo**oo       | oo      |                                               |
    +--------------+---------+-----------------------------------------------+
    | oo**-oo      | 0       |                                               |
    +--------------+---------+-----------------------------------------------+
    | (-oo)**oo    | nan     |                                               |
    | (-oo)**-oo   |         |                                               |
    +--------------+---------+-----------------------------------------------+
    | oo**I        | nan     | oo**e could probably be best thought of as    |
    | (-oo)**I     |         | the limit of x**e for real x as x tends to    |
    |              |         | oo. If e is I, then the limit does not exist  |
    |              |         | and nan is used to indicate that.             |
    +--------------+---------+-----------------------------------------------+
    | oo**(1+I)    | zoo     | If the real part of e is positive, then the   |
    | (-oo)**(1+I) |         | limit of abs(x**e) is oo. So the limit value  |
    |              |         | is zoo.                                       |
    +--------------+---------+-----------------------------------------------+
    | oo**(-1+I)   | 0       | If the real part of e is negative, then the   |
    | -oo**(-1+I)  |         | limit is 0.                                   |
    +--------------+---------+-----------------------------------------------+

    Because symbolic computations are more flexible than floating point
    calculations and we prefer to never return an incorrect answer,
    we choose not to conform to all IEEE 754 conventions.  This helps
    us avoid extra test-case code in the calculation of limits.

    See Also
    ========

    sympy.core.numbers.Infinity
    sympy.core.numbers.NegativeInfinity
    sympy.core.numbers.NaN

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Exponentiation
    .. [2] https://en.wikipedia.org/wiki/Exponentiation#Zero_to_the_power_of_zero
    .. [3] https://en.wikipedia.org/wiki/Indeterminate_forms

    

## Pow.__new__#import:.relational {lead}
XXX: This can be removed when non-Expr args are disallowed rather
than deprecated.

## Pow.__new__#for:arg in [b, e] {lead}
XXX: This should raise TypeError once deprecation period is over:

## Pow.__new__#if:evaluate/if:e is S.Zero/elif:(e.is_Symbol and e.is_integer or e.is_Integer ) and (b.is_number and b.is_Mul or b.is_Number ) and b.could_extract_minus_sign() {lead}
autosimplification if base is a number and exp odd/even
if base is Number then the base will end up positive; we
do not do this with arbitrary expressions since symbolic
cancellation might occur as in (x - 1)/(1 - x) -> -1. If
we returned Piecewise((-1, Ne(x, 1))) for such cases then
we could do this...but we don't

## Pow.__new__#if:evaluate/if:S.NaN in (b, e) {trail}
XXX S.NaN**x -> S.NaN under assumption that x != 0

## Pow.__new__#if:evaluate/if:S.NaN in (b, e)/else/import:sympy.functions.elementary.exponential {lead}
recognize base as E

## Pow._eval_power#if:b is S.NaN/return {trail}
let __new__ handle it

## Pow._eval_power#if:other.is_integer/elif:b.is_polar {trail}
e.g. exp_polar, besselj, var('p', polar=True)...

## Pow._eval_power._half {lead}
helper functions ===========================

## Pow._eval_power._half {doc}
Return True if the exponent has a literal 2 as the
                denominator, else None.

## Pow._eval_power._n2 {doc}
Return ``e`` evaluated to a Number with 2 significant
                digits, else None.

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real {lead}
===================================================

## Pow._eval_power._n2#try/except:PrecisionExhausted {post}
we need _half(other) with constant floor or
floor(S.Half - e*arg(b)/2/pi) == 0

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/if:e == -1 {lead}
handle -1 as special case

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/if:e == -1/if:_half(other) {lead}
floor arg. is 1/2 + arg(b)/2/pi

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/if:e == -1/if:_half(other)/if:b.is_negative is True/elif:b.is_negative is False {trail}
XXX ok if im(b) != 0?

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/if:(abs(e) < 1) == True or e == 1/assign:s {trail}
floor = 0

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/if:(abs(e) < 1) == True or e == 1/elif:b.is_extended_nonnegative/assign:s {trail}
floor = 0

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/if:(abs(e) < 1) == True or e == 1/elif:re(b).is_extended_nonnegative and (abs(e) < 2) == True/assign:s {trail}
floor = 0

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/else/try {lead}
e.is_extended_real is False requires:
    _half(other) with constant floor or
    floor(S.Half - im(e*log(b))/2/pi) == 0

## Pow._eval_power#if:other.is_integer/elif:e.is_extended_real is not None/if:e.is_extended_real/else/try/if:s.is_extended_real and _n2(sign(s) - s) == 0 {lead}
be careful to test that s is -1 or 1 b/c sign(I) == I:
so check that s is real

## Pow._eval_Mod {doc}
A dispatched function to compute `b^e \bmod q`, dispatched
        by ``Mod``.

        Notes
        =====

        Algorithms:

        1. For unevaluated integer power, use built-in ``pow`` function
        with 3 arguments, if powers are not too large wrt base.

        2. For very large powers, use totient reduction if $e \ge \log(m)$.
        Bound on m, is for safe factorization memory wise i.e. $m^{1/4}$.
        For pollard-rho to be faster than built-in pow $\log(e) > m^{1/4}$
        check is added.

        3. For any unevaluated power found in `b` or `e`, the step 2
        will be recursed down to the base and the exponent
        such that the $b \bmod q$ becomes the new base and
        $\phi(q) + e \bmod \phi(q)$ becomes the new exponent, and then
        the computation for the reduced expression can be done.
        

## Pow._eval_Mod#if:exp.is_integer and exp.is_positive/if:isinstance(exp, Pow) and exp.is_integer and exp.is_number/if:bit_length <= 80 {lead}
XXX Mod-Pow actually attempts to do a hanging evaluation
if this dispatched function returns None.
May need some fixes in the dispatcher itself.

## Pow._eval_is_zero#if:self.base.is_zero/elif:self.base.is_finite and self.exp.is_negative/return {lead}
when self.base.is_zero is None

## Pow._eval_is_integer#if:b.is_rational/if:b.is_integer is False and e.is_positive/return {trail}
rat**nonneg

## Pow._eval_is_extended_real#if:real_b is False and real_e {trail}
we already know it's not imag

## Pow._eval_is_extended_real#if:real_b is False and real_e/if:i.is_complex {trail}
finite

## Pow._eval_is_imaginary#if:self.base == S.Exp1/if:f.is_even {lead}
exp(pi*integer) = 1 or -1, so not imaginary

## Pow._eval_is_imaginary#if:self.base == S.Exp1/if:f.is_odd {lead}
exp(pi*integer + pi/2) = I or -I, so it is imaginary

## Pow._eval_is_imaginary#if:self.exp.is_imaginary/if:imlog is not None/return {trail}
I**i -> real; (2*I)**i -> complex ==> not imaginary

## Pow._eval_is_imaginary#if:self.base.is_extended_real is False {trail}
we already know it's not imag

## Pow._eval_is_prime {doc}

        An integer raised to the n(>=2)-th power cannot be a prime.
        

## Pow._eval_is_composite {doc}

        A power is composite if both base and exponent are greater than 1
        

## Pow._eval_subs._check {doc}
Return (bool, pow, remainder_pow) where, if bool is True, then the
            exponent of Pow `old` will combine with `pow` so the substitution
            is valid, otherwise bool will be False.

            For noncommutative objects, `pow` will be an integer, and a factor
            `Pow(old.base, remainder_pow)` needs to be included. If there is
            no such factor, None is returned. For commutative objects,
            remainder_pow is always None.

            cti are the coefficient and terms of an exponent of self or old
            In this _eval_subs routine a change like (b**(2*x)).subs(b**x, y)
            will give y**2 since (b**x)**2 == b**(2*x); if that equality does
            not hold then the substitution should not occur so `bool` will be
            False.

            

## Pow._eval_subs._check#if:terms1 == terms2/if:old.is_commutative/assign:pow {lead}
Allow fractional powers for commutative objects

## Pow._eval_subs._check#if:terms1 == terms2/if:old.is_commutative/try/except:ValueError/assign:combines {lead}
These conditions ensure that (b**e)**f == b**(e*f) for any f

## Pow._eval_subs._check#if:terms1 == terms2/if:old.is_commutative/else/if:not isinstance(terms1, tuple) {lead}
With noncommutative symbols, substitute only integer powers

## Pow._eval_subs._check#if:terms1 == terms2/if:old.is_commutative/else/try/assign:pow, remainder {lead}
Round pow toward zero

## Pow._eval_subs._check#if:terms1 == terms2/if:old.is_commutative/else/try/except:ValueError/pass {lead}
Can't substitute

## Pow._eval_subs#if:isinstance(old, self.func) and self.exp == old.exp {lead}
issue 10829: (4**x - 3*y + 2).subs(2**x, y) -> y**2 - 3*y + 2

## Pow._eval_subs#if:isinstance(old, self.func) and self.base == old.base/if:self.exp.is_Add is False/if:ok/assign:result {lead}
issue 5180: (x**(6*y)).subs(x**(3*y),z)->z**2

## Pow._eval_subs#if:isinstance(old, self.func) and self.base == old.base/if:self.exp.is_Add is False/else {trail}
b**(6*x + a).subs(b**(3*x), y) -> y**2 * b**a

## Pow._eval_subs#if:isinstance(old, self.func) and self.base == old.base/if:self.exp.is_Add is False/else/assign:oarg {lead}
exp(exp(x) + exp(x**2)).subs(exp(exp(x)), w) -> w * exp(exp(x**2))

## Pow._eval_subs#if:isinstance(old, self.func) and self.base == old.base/if:self.exp.is_Add is False/else/for:a in self.exp.args/if:ok/elif:not old.is_commutative and not newa.is_integer/return {lead}
If any term in the exponent is non-integer,
we do not do any substitutions in the noncommutative case

## Pow._eval_subs#if:(isinstance(old, exp) or (old.is_Pow and old.base is S.Exp1)) and self.exp.is_extended_real and self.base.is_positive/if:ok/assign:result/arg:new {trail}
(2**x).subs(exp(x*log(2)), z) -> z

## Pow._eval_expand_power_exp {doc}
a**(n + m) -> a**n*a**m

## Pow._eval_expand_power_base {doc}
(a*b)**n -> a**n * b**n

## Pow._eval_expand_power_base#if:nc {lead}
expand each term - this is top-level-only
expansion but we have to watch out for things
that don't have an _eval_expand method

## Pow._eval_expand_power_base#assign:other, maybe_real {lead}
sift the commutative bases

## Pow._eval_expand_power_base#if:force or e.is_integer {lead}
bring out the bases that can be separated from the base

## Pow._eval_expand_power_base#if:force or e.is_integer/assign:cargs {lead}
treat all commutatives the same and put nc in other

## Pow._eval_expand_power_base#if:force or e.is_integer/assign:other {post}
this is just like what is happening automatically, except
that now we are doing it for an arbitrary exponent for which
no automatic expansion is done

## Pow._eval_expand_power_base#if:force or e.is_integer/else/if:len(neg) > 1 {lead}
handle negatives by making them all positive and putting
the residual -1 in other

## Pow._eval_expand_multinomial {doc}
(a + b + ..)**n -> a**n + n*a**(n-1)*b + .., n is nonzero integer

## Pow._eval_expand_multinomial#if:exp.is_Rational and exp.p > 0 and base.is_Add/if:base.is_commutative/if:order_terms/assign:f {lead}
(f(x) + O(x^n))^m -> f(x)^m + m*f(x)^{m-1} *O(x^n)

## Pow._eval_expand_multinomial#if:exp.is_Rational and exp.p > 0 and base.is_Add/if:base.is_commutative/if:base.is_number/assign:a, b {lead}
Efficiently expand expressions of the form (a + b*I)**n
where 'a' and 'b' are real numbers and 'n' is integer.

## Pow._eval_expand_multinomial#if:exp.is_Rational and exp.p > 0 and base.is_Add/if:base.is_commutative/import:sympy.ntheory.multinomial {lead}
(x + y)**3 -> x**3 + 3*x**2*y + 3*x*y**2 + y**3
in this particular example:
p = [x,y]; n = 3
so now it's easy to get the correct result -- we get the
coefficients first:

## Pow._eval_expand_multinomial#if:exp.is_Rational and exp.p > 0 and base.is_Add/if:base.is_commutative/return {lead}
in our example: {(3, 0): 1, (1, 2): 3, (0, 3): 1, (2, 1): 3}
and now construct the expression.

## Pow._eval_expand_multinomial#if:exp.is_Rational and exp.p > 0 and base.is_Add/if:base.is_commutative/else/if:n == 2/else/if:multi.is_Add/else/return {lead}
XXX can this ever happen if base was an Add?

## Pow._eval_expand_multinomial#if:exp.is_Rational and exp.p > 0 and base.is_Add/elif:exp.is_Rational and exp.p < 0 and base.is_Add and abs(exp.p) > exp.q/return {post}
 a + b      a  b
 n      --> n  n, where n, a, b are Numbers

## Pow.as_real_imag#if:self.exp.is_Integer/if:exp >= 0/if:re_e.is_Number and im_e.is_Number/assign:expr {lead}
We can be more efficient in this case

## Pow.as_real_imag#if:self.exp.is_Integer/if:exp >= 0/assign:expr/arg:(a + b)**exp {trail}
a = re, b = im; expr = (a + b*I)**exp

## Pow.as_real_imag#if:self.exp.is_Integer/if:exp >= 0/else/if:re_e.is_Number and im_e.is_Number/assign:expr {lead}
We can be more efficient in this case

## Pow.as_real_imag#if:self.exp.is_Integer/assign:r~1 {lead}
Terms with even b powers will be real

## Pow.as_real_imag#if:self.exp.is_Integer/assign:r~2 {lead}
Terms with odd b powers will be imaginary

## Pow.as_real_imag#if:self.exp.is_Rational/assign:r {lead}
XXX: This is not totally correct since for x**(p/q) with
     x being imaginary there are actually q roots, but
     only a single one is returned from here.

## Pow._eval_evalf#if:base == S.Exp1/import:sympy.functions.elementary.exponential {lead}
Use mpmath function associated to class "exp":

## Pow._eval_is_rational#if:self.exp.is_integer and self.base.is_rational and fuzzy_not(fuzzy_and([self.exp.is_negative, self.base.is_zero])) {lead}
The evaluation of self.func below can be very expensive in the case
of integer**integer if the exponent is large.  We should try to exit
before that if possible:

## Pow._eval_is_rational#assign:p/arg:*self.as_base_exp() {trail}
in case it's unevaluated

## Pow._eval_is_rational#if:e.is_Rational and b.is_Rational/return {lead}
we didn't check that e is not an Integer
because Rational**Integer autosimplifies

## Pow._eval_is_rational#if:e.is_integer/if:b.is_rational/if:b == e {trail}
always rational, even for 0**0

## Pow._eval_is_algebraic._is_one#try/except:ValueError/return {lead}
when the operation is not allowed

## Pow._eval_is_meromorphic#assign:base_merom {lead}
f**g is meromorphic if g is an integer and f is meromorphic.
E**(log(f)*g) is meromorphic if log(f)*g is meromorphic
and finite.

## Pow._eval_is_meromorphic#if:base_merom is False/return {lead}
f**g = E**(log(f)*g) may be meromorphic if the
singularities of log(f) and g cancel each other,
for example, if g = 1/log(f). Hence,

## Pow._eval_is_meromorphic#assign:b_zero {lead}
b is extended complex as base is meromorphic.
log(base) is finite and meromorphic when b != 0, zoo.

## Pow._eval_is_meromorphic#if:log_defined is False {trail}
zero or pole of base

## Pow._eval_is_meromorphic#if:log_defined is False/return {trail}
False or None

## Pow._eval_is_meromorphic#if:not exp_merom/return {trail}
False or None

## Pow._eval_rewrite_as_exp#if:base.has(Symbol)/if:global_parameters.exp_is_pow {lead}
delay evaluation if expo is non symbolic
(as exp(x*log(5)) automatically reduces to x**5)

## Pow.as_numer_denom#assign:neg_exp {lead}
this should be the same as ExpBase.as_numer_denom wrt
exponent handling

## Pow.as_numer_denom#if:not (d.is_extended_real or int_exp) {lead}
the denominator cannot be separated from the numerator if
its sign is unknown unless the exponent is an integer, e.g.
sqrt(a/b) != sqrt(a)/sqrt(b) when a=1 and b=-1. But if the
denominator is negative the numerator and denominator can
be negated and the denominator (now positive) separated.

## Pow.matches#if:expr is S.One {lead}
special case, pattern = 1 and expr.exp can match to 0

## Pow.matches#if:not isinstance(expr, Expr) {lead}
make sure the expression to be matched is an Expr

## Pow.matches#assign:sb, se {lead}
special case number

## Pow._eval_nseries#import:sympy.functions.elementary.exponential {lead}
NOTE! This function is an important part of the gruntz algorithm
      for computing limits. It has to return a generalized power
      series with coefficients in C(log, log(x)). In more detail:
It has to return an expression
    c_0*x**e_0 + c_1*x**e_1 + ... (finitely many terms)
where e_i are numbers (not necessarily integers) and c_i are
expressions involving only numbers, the log function, and log(x).
The series expansion of b**e is computed as follows:
1) We express b as f*(1 + g) where f is the leading term of b.
   g has order O(x**d) where d is strictly positive.
2) Then b**e = (f**e)*((1 + g)**e).
   (1 + g)**e is computed using binomial series.

## Pow._eval_nseries#if:self.base is S.Exp1/for:i in range(1, n) {lead}
series of exp(e0 + t) in t

## Pow._eval_nseries#try~2/except:(ValueError, NotImplementedError)/if:limit(g/x**maxpow, x, 0) == 0/return {lead}
g has higher order zero

## Pow._eval_nseries#try~2/except:(ValueError, NotImplementedError)/if:limit(g/x**maxpow, x, 0) == 0/return {trail}
first term of binomial series

## Pow._eval_nseries#if:c.is_Float and d == S.Zero/import:sympy.simplify.simplify {lead}
Convert floats like 0.5 to exact SymPy numbers like S.Half, to
prevent rounding errors which can induce wrong values of d leading
to execution of an inappropriate code block (line 1741 - 1750)

## Pow._eval_as_leading_term#if:self.base is S.Exp1/else/if:not e.is_integer and f.is_negative/if:im(ndir).is_negative/return {lead}
Normally, f**e would evaluate to exp(e*log(f)) but on branch cuts
an other value is expected through the following computation
exp(e*(log(f) - 2*pi*I)) == f**e*exp(-2*e*pi*I) == f**e*(-1)**(-2*e).

## Pow._taylor_term {trail}
of (1 + x)**e

## Pow.as_content_primitive#if:b.is_Rational/assign:h, t {lead}
e
= ce*pe
= ce*(h + t)
= ce*h + ce*t
=> self
= b**(ce*h)*b**(ce*t)
= b**(cehp/cehq)*b**(ce*t)
= b**(iceh + r/cehq)*b**(ce*t)
= b**(iceh)*b**(r/cehq)*b**(ce*t)
= b**(iceh)*b**(ce*t + r/cehq)

## Pow.as_content_primitive#if:e.is_Rational and b.is_Mul {lead}
b**e = (h*t)**e = h**e*t**e = c*m*t**e

## Pow.as_content_primitive#if:e.is_Rational and b.is_Mul/assign:h, t/arg:radical {trail}
h is positive

## Pow.as_content_primitive#if:e.is_Rational and b.is_Mul/assign:c, m/arg:h {trail}
so c is positive

## Pow.as_content_primitive#if:e.is_Rational and b.is_Mul/if:m is S.One or me == e {trail}
probably always true

## Pow.as_content_primitive#if:e.is_Rational and b.is_Mul/if:m is S.One or me == e/return {lead}
return the following, not return c, m*Pow(t, e)
which would change Pow into Mul; we let SymPy
decide what to do by using the unevaluated Mul, e.g
should it stay as sqrt(2 + 2*sqrt(5)) or become
sqrt(2)*sqrt(1 + sqrt(5))

## Pow.is_constant#if:bz {trail}
recalculate with assumptions in case it's unevaluated
