---
style: plain
---

## <module> {doc}

Adaptive numerical evaluation of SymPy expressions, using mpmath
for mathematical functions.


## bitcount {doc}
Return smallest integer, b, such that |n|/2**b < 1.
    

## INF {lead}
Used in a few places as placeholder values to denote exponents and
precision levels, e.g. of exact numbers. Must be careful to avoid
passing these to mpmath functions or returning them in final results.

## DEFAULT_MAXPREC {lead}
~= 100 digits. Real men set this to INF.

## <module>#expr:""" An mpf value tuple is a tuple of integers (sign, man, exp, bc) representing a floating-point number: [1, -1][sign]*man*2**exp where sign is 0 or 1 and bc should correspond to the number of bits used to represent the mantissa (man) in binary notation, e.g. """ {lead}
----------------------------------------------------------------------------#
                                                                           #
             Helper functions for arithmetic and complex parts             #
                                                                           #
----------------------------------------------------------------------------#

## MPF_TUP#item:int~1 {trail}
mpf value tuple

## TMP_RES {trail}
temporary result, should be some variant of

## TMP_RES {post}
tUnion[tTuple[Optional[MPF_TUP], Optional[MPF_TUP],
              Optional[int], Optional[int]],
       'ComplexInfinity']
but mypy reports error because it doesn't know as we know
1. re and re_acc are either both None or both MPF_TUP
2. sometimes the result can't be zoo

## OPT_DICT {lead}
type of the "options" parameter in internal evalf functions

## SCALED_ZERO_TUP {lead}
I don't know what this is, see function scaled_zero below

## complex_accuracy {doc}

    Returns relative accuracy of a complex number with given accuracies
    for the real and imaginary parts. The relative accuracy is defined
    in the complex norm sense as ||z|+|error|| / |z| where error
    is equal to (real absolute error) + (imag absolute error)*i.

    The full expression for the (logarithmic) error can be approximated
    easily by using the max norm to approximate the complex norm.

    In the worst case (re and im equal), this is wrong by a factor
    sqrt(2), or by log2(sqrt(2)) = 0.5 bit.
    

## get_complex_part {doc}
no = 0 for real part, no = 1 for imaginary part

## get_complex_part#while:1/if:(not value) or accuracy >= prec or -value[2] > prec {lead}
XXX is the last one correct? Consider re((1+I)**2).n()

## chop_parts {doc}

    Chop off tiny real or complex parts.
    

## chop_parts#if:re and re not in _infs_nan and (fastlog(re) < -prec + 4) {lead}
Method 1: chop based on absolute value

## chop_parts#if:re and im {lead}
Method 2: chop if inaccurate and relatively small

## get_integer_part {doc}

    With no = 1, computes ceiling(expr)
    With no = -1, computes floor(expr)

    Note: this function either gives the exact result or signals failure.
    

## get_integer_part#assign:assumed_size {lead}
The expression is likely less than 2^30 or so

## get_integer_part#if:ire and iim {lead}
We now know the size, so we can calculate how much extra precision
(if any) is needed to get within the nearest integer

## get_integer_part#if:ire and iim/else/if:return_ints {lead}
... or maybe the expression was exactly zero

## get_integer_part.calc_part {lead}
We can now easily find the nearest integer, but to find floor/ceil, we
must also calculate whether the difference to the nearest integer is
positive or negative (which may fail if very close).

## get_integer_part.calc_part#if:is_int/assign:ire, iim, ire_acc, iim_acc {lead}
make sure that we had enough precision to distinguish
between nint and the re or im part (re_im) of expr that
was passed to calc_part

## get_integer_part.calc_part#if:is_int/assign:ire, iim, ire_acc, iim_acc/arg:re_im - nint {trail}
don't need much precision

## get_integer_part.calc_part#if:is_int/assign:size {trail}
-ve b/c ire is less than 1

## get_integer_part.calc_part#if:not is_int/assign:s {lead}
if there are subs and they all contain integer re/im parts
then we can (hopefully) safely substitute them into the
expression

## get_integer_part.calc_part#if:not is_int/if:s/for:v in s.values() {lead}
use strict=False with as_int because we take
2.0 == 2

## add_terms {lead}
----------------------------------------------------------------------------#
                                                                           #
                           Arithmetic operations                           #
                                                                           #
----------------------------------------------------------------------------#

## add_terms {doc}

    Helper for evalf_add. Adds a list of (mpfval, accuracy) terms.

    Returns
    =======

    - None, None if there are no non-zero terms;
    - terms[0] if there is only 1 term;
    - scaled_zero if the sum of the terms produces a zero by cancellation
      e.g. mpfs representing 1 and -1 would produce a scaled zero which need
      special handling since they are not actually zero and they are purposely
      malformed to ensure that they cannot be used in anything but accuracy
      calculations;
    - a tuple that is scaled to target_prec that corresponds to the
      sum of the terms.

    The returned mpf tuple will be normalized to target_prec; the input
    prec is used to define the working precision.

    XXX explain why this is needed and why one cannot just loop using mpf_add
    

## add_terms#assign:special {lead}
see if any argument is NaN or oo and thus warrants a special return

## add_terms#for:x, accuracy in terms/if:exp >= sum_exp/if:(delta > working_prec) and ((not sum_man) or delta - bitcount(abs(sum_man)) > working_prec) {lead}
x much larger than existing sum?
first: quick test

## add_terms#for:x, accuracy in terms/if:exp >= sum_exp/else/if:delta - bc > working_prec {lead}
x much smaller than existing sum?

## evalf_mul#if:res/assign:_, h {lead}
the only pure complex that is a mul is h*I

## evalf_mul#assign:has_zero {lead}
see if any argument is NaN or oo and thus warrants a special return

## evalf_mul#assign:acc {lead}
With guard digits, multiplication in the real case does not destroy
accuracy. This is also true in the complex case when considering the
total accuracy; however accuracy for the real or imaginary parts
separately may be lower.

## evalf_mul#assign:working_prec {lead}
XXX: big overestimate

## evalf_mul#assign:start {lead}
Empty product is 1

## evalf_mul#assign:last {lead}
First, we multiply all pure real or pure imaginary numbers.
direction tells us that the result should be multiplied by
I**direction; all other numbers get put into complex_factors
to be multiplied out after the first phase.

## evalf_mul#if:not complex_factors/if:direction & 1 {lead}
multiply by i

## evalf_mul#if:not complex_factors/else/if:(man, exp, bc) != start {lead}
initialize with the first term

## evalf_mul#if:not complex_factors/else/if:(man, exp, bc) != start/assign:re, im {lead}
there was a real part; give it an imaginary part

## evalf_mul#if:not complex_factors/else/if:(man, exp, bc) != start/else/assign:wre, wim, wre_acc, wim_acc {lead}
there is no real part to start (other than the starting 1)

## evalf_mul#if:not complex_factors/else/for:wre, wim, wre_acc, wim_acc in complex_factors[i0:]/assign:acc {lead}
acc is the overall accuracy of the product; we aren't
computing exact accuracies of the product.

## evalf_mul#if:not complex_factors/else/if:direction & 1 {lead}
multiply by I

## evalf_pow#if:exp.is_Integer {lead}
We handle x**n separately. This has two purposes: 1) it is much
faster, because we avoid calling evalf on the exponent, and 2) it
allows better handling of real/imaginary parts that are exactly zero

## evalf_pow#if:exp.is_Integer/if:not p {lead}
Exact

## evalf_pow#if:exp.is_Integer/assign:prec {lead}
Exponentiation by p magnifies relative error by |p|, so the
base must be evaluated with increased precision if p is large

## evalf_pow#if:exp.is_Integer/if:re and not im {lead}
Real to integer power

## evalf_pow#if:exp.is_Integer/if:im and not re {lead}
(x*I)**n = I**n * x**n

## evalf_pow#if:exp.is_Integer/if:not re {lead}
Zero raised to an integer power

## evalf_pow#if:exp.is_Integer/assign:re, im {lead}
General complex number to arbitrary integer power

## evalf_pow#if:exp.is_Integer/return {lead}
Assumes full accuracy in input

## evalf_pow#if:exp is S.Half {lead}
Pure square root

## evalf_pow#if:exp is S.Half/if:xim {lead}
General complex square root

## evalf_pow#if:exp is S.Half/if:mpf_lt(xre, fzero) {lead}
Square root of a negative real number

## evalf_pow#if:exp is S.Half/return {lead}
Positive square root

## evalf_pow#assign:prec {lead}
We first evaluate the exponent to find its magnitude
This determines the working precision that must be used

## evalf_pow#if:not (yre or yim) {lead}
Special cases: x**0

## evalf_pow#if:ysize > 5 {lead}
Restart if too big
XXX: prec + ysize might exceed maxprec

## evalf_pow#if:base is S.Exp1 {lead}
Pure exponential function; no need to evalf the base

## evalf_pow#if:not (xre or xim) {lead}
0**y

## evalf_pow#if:not (xre or xim)/if:yre[0] == 1 {trail}
y < 0

## evalf_pow#if:yim {lead}
(real ** complex) or (complex ** complex)

## evalf_pow#if:xim {lead}
complex ** real

## evalf_pow#if:xim/elif:mpf_lt(xre, fzero) {lead}
negative ** real

## evalf_pow#if:xim/else {lead}
positive ** real

## evalf_exp {lead}
----------------------------------------------------------------------------#
                                                                           #
                           Special functions                               #
                                                                           #
----------------------------------------------------------------------------#

## evalf_trig {doc}

    This function handles sin and cos of complex arguments.

    TODO: should also handle tan of complex arguments.
    

## evalf_trig#assign:xprec {lead}
20 extra bits is possibly overkill. It does make the need
to restart very unlikely

## evalf_trig#assign:xsize {lead}
For trigonometric functions, we are interested in the
fixed-point (absolute) accuracy of the argument.

## evalf_trig#if:xsize < 1 {lead}
Magnitude <= 1.0. OK to compute directly, because there is no
danger of hitting the first root of cos (with sin, magnitude
<= 2.0 would actually be ok)

## evalf_trig#if:xsize >= 10 {lead}
Very large

## evalf_trig#while:1 {lead}
Need to repeat in case the argument is very close to a
multiple of pi (or pi/2), hitting close to a root

## evalf_log#if:xre is xim is None {lead}
evalf can return NoneTypes if chop=True
issue 18516, 19623

## evalf_log#if:xre is xim is None/assign:xre {lead}
Dear reviewer, I do not know what -inf is;
it looks to be (1, 0, -789, -3)
but I'm not sure in general,
so we just let mpmath figure
it out by taking log of 0 directly.
It would be better to return -inf instead.

## evalf_log#if:xim/assign:re {lead}
XXX: use get_abs etc instead

## evalf_log#if:prec - size > workprec and re != fzero/assign:add {lead}
We actually need to compute 1+x accurately, not x

## evalf_log#if:prec - size > workprec and re != fzero/assign:re {lead}
xre is now x - 1 so we add 1 back here to calculate x

## evalf_subs {doc}
 Change all Float entries in `subs` to have precision prec. 

## evalf_piecewise#raise:NotImplementedError {lead}
We still have undefined symbols

## as_mpmath {lead}
----------------------------------------------------------------------------#
                                                                           #
                           High-level operations                           #
                                                                           #
----------------------------------------------------------------------------#

## as_mpmath#assign:result {lead}
XXX

## do_integral#if:xlow == xhigh/elif:x not in func.free_symbols/if:xhigh.free_symbols & xlow.free_symbols {lead}
only the difference in limits matters in this case
so if there is a symbol in common that will cancel
out when taking the difference, then use that
difference

## do_integral#with:workprec(prec + 5)/import:sympy.functions.elementary.trigonometric {lead}
Integration is like summation, and we can phone home from
the integrand function to update accuracy summation style
Note that this accuracy is inaccurate, since it fails
to account for the variable quadrature weights,
but it is better than nothing

## do_integral#with:workprec(prec + 5)/if:options.get('quad') == 'osc'/assign:quadrature_error {lead}
XXX: quadosc does not do error detection yet

## do_integral#if:have_part[0]/if:re == fzero/assign:re/arg:re_s {trail}
handled ok in evalf_integral

## do_integral#if:have_part[1]/if:im == fzero/assign:im/arg:im_s {trail}
handled ok in evalf_integral

## evalf_integral#while:1/if:accuracy >= prec {trail}
achieved desired precision

## evalf_integral#while:1/if:workprec >= maxprec {trail}
can't increase accuracy any more

## evalf_integral#while:1/if:accuracy == -1/assign:workprec {lead}
maybe the answer really is zero and maybe we just haven't increased
the precision enough. So increase by doubling to not take too long
to get to maxprec.

## check_convergence {doc}

    Returns
    =======

    (h, g, p) where
    -- h is:
        > 0 for convergence of rate 1/factorial(n)**h
        < 0 for divergence of rate factorial(n)**(-h)
        = 0 for geometric or polynomial convergence or divergence

    -- abs(g) is:
        > 1 for geometric convergence of rate 1/h**n
        < 1 for geometric divergence of rate h**n
        = 1 for polynomial convergence or divergence

        (g < 0 indicates an alternating series)

    -- p is:
        > 1 for polynomial convergence of rate 1/n**h
        <= 1 for polynomial divergence of rate n**(-h)

    

## hypsum {doc}

    Sum a rapidly convergent infinite hypergeometric series with
    given general term, e.g. e = hypsum(1/factorial(n), n). The
    quotient between successive terms must be a quotient of integer
    polynomials.
    

## hypsum#if:h > 0 or (h == 0 and abs(g) > 1) {lead}
Direct summation if geometric or faster

## hypsum#if:h > 0 or (h == 0 and abs(g) > 1)/else/assign:vold {lead}
We have polynomial convergence: use Richardson extrapolation

## hypsum#if:h > 0 or (h == 0 and abs(g) > 1)/else/while:True/assign:prec2 {lead}
Need to use at least quad precision because a lot of cancellation
might occur in the extrapolation process; we check the answer to
make sure that the desired precision has been reached, too.

## hypsum#if:h > 0 or (h == 0 and abs(g) > 1)/else/while:True/assign:prec {trail}
double precision each time

## evalf_sum#try/assign:v {lead}
Use fast hypergeometric summation if possible

## evalf_sum#try/except:NotImplementedError/assign:eps {lead}
Euler-Maclaurin summation for general series

## evalf_symbol {lead}
----------------------------------------------------------------------------#
                                                                           #
                           Symbolic interface                              #
                                                                           #
----------------------------------------------------------------------------#

## evalf {doc}

    Evaluate the ``Expr`` instance, ``x``
    to a binary precision of ``prec``. This
    function is supposed to be used internally.

    Parameters
    ==========

    x : Expr
        The formula to evaluate to a float.
    prec : int
        The binary precision that the output should have.
    options : dict
        A dictionary with the same entries as
        ``EvalfMixin.evalf`` and in addition,
        ``maxprec`` which is the maximum working precision.

    Returns
    =======

    An optional tuple, ``(re, im, re_acc, im_acc)``
    which are the real, imaginary, real accuracy
    and imaginary accuracy respectively. ``re`` is
    an mpf value tuple and so is ``im``. ``re_acc``
    and ``im_acc`` are ints.

    NB: all these return values can be ``None``.
    If all values are ``None``, then that represents 0.
    Note that 0 is also represented as ``fzero = (0, 0, 0, 0)``.
    

## evalf#try/except:KeyError/if:'subs' in options {lead}
Fall back to ordinary evalf if possible

## evalf#try/except:KeyError/if:as_real_imag is None/raise:NotImplementedError {trail}
e.g. FiniteSet(-1.0, 1.0).evalf()

## evalf#if:options.get("verbose")/call:print~3/arg:"### raw" {trail}
r[0], r[2]

## evalf#if:chop/if:chop is True/else/assign:chop_prec {lead}
convert (approximately) from given tolerance;
the formula here will will make 1e-i rounds to 0 for
i in the range +/-27 while 2e-i will not be chopped

## quad_to_mpmath {doc}
Turn the quad returned by ``evalf`` into an ``mpf`` or ``mpc``. 

## EvalfMixin {doc}
Mixin class adding evalf capability.

## EvalfMixin.evalf#if:n == 1 and isinstance(self, Number) {lead}
for sake of sage that doesn't like evalf(1)

## EvalfMixin.evalf#try/except:NotImplementedError/if:hasattr(self, 'subs') and subs is not None {lead}
Fall back to the ordinary evalf

## EvalfMixin.evalf#try/except:NotImplementedError/if:hasattr(self, 'subs') and subs is not None {trail}
issue 20291

## EvalfMixin.evalf#try/except:NotImplementedError/try/assign:result {lead}
If the result is numerical, normalize it

## EvalfMixin.evalf#try/except:NotImplementedError/try/except:NotImplementedError/return {lead}
Probably contains symbols or unknown functions

## EvalfMixin._evalf {doc}
Helper for evalf. Does the same thing but takes binary precision

## EvalfMixin._to_mpmath#assign:errmsg {lead}
mpmath functions accept ints as input

## EvalfMixin._to_mpmath#try/except:NotImplementedError/assign:re, im {lead}
Number + Number*I is also fine

## N#return {lead}
by using rational=True, any evaluation of a string
will be done using exact values for the Floats

## _evalf_with_bounded_error {doc}

    Evaluate *x* to within a bounded absolute error.

    Parameters
    ==========

    x : Expr
        The quantity to be evaluated.
    eps : Expr, None, optional (default=None)
        Positive real upper bound on the acceptable error.
    m : int, optional (default=0)
        If *eps* is None, then use 2**(-m) as the upper bound on the error.
    options: OPT_DICT
        As in the ``evalf`` function.

    Returns
    =======

    A tuple ``(re, im, re_acc, im_acc)``, as returned by ``evalf``.

    See Also
    ========

    evalf

    

## _evalf_with_bounded_error#assign:nr, ni {lead}
Note: If x = a + b*I, then |a| <= 2|c| and |b| <= 2|d|, with equality
only in the zero case.
If a is non-zero, then |c| = 2**nc for some integer nc, and c has
bitcount 1. Therefore 2**fastlog(c) = 2**(nc+1) = 2|c| is an upper bound
on |a|. Likewise for b and d.

## _evalf_with_bounded_error#assign:p {lead}
If x is 0, then n is MINUS_INF, and p will be 1. Otherwise,
n - 1 bits get us past the integer parts of a and b, and +1 accounts for
the factor of <= sqrt(2) that is |x|/max(|a|, |b|).
