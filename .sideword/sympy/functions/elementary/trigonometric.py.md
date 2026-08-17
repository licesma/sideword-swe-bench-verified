---
style: plain
---

## _imaginary_unit_as_coefficient {lead}
\##############################################################################
\######################### UTILITIES ##########################################
\##############################################################################

## _imaginary_unit_as_coefficient {doc}
 Helper to extract symbolic coefficient for imaginary unit 

## TrigonometricFunction {lead}
\##############################################################################
\######################### TRIGONOMETRIC FUNCTIONS ############################
\##############################################################################

## TrigonometricFunction {doc}
Base class for trigonometric functions. 

## _pi_coeff#if:arg is pi/elif:arg.is_Mul/if:cx/assign:c, x {trail}
pi is not included as coeff

## _pi_coeff#if:arg is pi/elif:arg.is_Mul/if:cx/if:c.is_Float/assign:f {lead}
recast exact binary fractions to Rationals

## _pi_coeff#if:arg is pi/elif:arg.is_Mul/if:cx/if:x.is_integer/if:c2 == 1/elif:not c2/if:x.is_even is not None {trail}
known parity

## sin.eval#if:pi_coeff is not None/if:(2*pi_coeff).is_integer/if:pi_coeff.is_even is False {lead}
is_even-case handled above as then pi_coeff.is_integer,
so check if known to be not even

## sin.eval#if:pi_coeff is not None/if:pi_coeff.is_Rational {lead}
https://github.com/sympy/sympy/issues/6048
transform a sine to a cosine, to avoid redundant code

## sin._eval_expand_trig#if:arg.is_Add {trail}
TODO, implement more if deep stuff here

## sin._eval_expand_trig#if:arg.is_Add/assign:x, y {lead}
TODO: Do this more efficiently for more than two terms

## sin._eval_expand_trig#if:arg.is_Add/elif:arg.is_Mul/if:n.is_Integer {trail}
n will be positive because of .eval

## sin._eval_expand_trig#if:arg.is_Add/elif:arg.is_Mul/assign:n, x/arg:rational {post}
canonicalization

## sin._eval_expand_trig#if:arg.is_Add/elif:arg.is_Mul/if:n.is_Integer/if:n.is_odd {lead}
See http://mathworld.wolfram.com/Multiple-AngleFormulas.html

## cos.eval#if:arg.is_Number/if:arg is S.NaN/elif:arg in (S.Infinity, S.NegativeInfinity)/return {lead}
In this case it is better to return AccumBounds(-1, 1)
rather than returning S.NaN, since AccumBounds(-1, 1)
preserves the information that sin(oo) is between
-1 and 1, where S.NaN does not do that.

## cos.eval#if:pi_coeff is not None/if:(2*pi_coeff).is_integer/if:pi_coeff.is_even is False {lead}
is_even-case handled above as then pi_coeff.is_integer,
so check if known to be not even

## cos.eval#if:pi_coeff is not None/assign:cst_table_some {lead}
cosine formula #####################
https://github.com/sympy/sympy/issues/6048
explicit calculations are performed for
cos(k pi/n) for n = 8,10,12,15,20,24,30,40,60,120
Some other exact values like cos(k pi/240) can be
calculated using a partial-fraction decomposition
by calling cos( X ).rewrite(sqrt)

## cos.eval#if:pi_coeff is not None/if:pi_coeff.is_Rational/assign:table2 {lead}
If nested sqrt's are worse than un-evaluation
you can require q to be in (1, 2, 3, 4, 6, 12)
q <= 12, q=15, q=20, q=24, q=30, q=40, q=60, q=120 return
expressions with 2 or fewer sqrt nestings.

## cos._eval_rewrite_as_sqrt.migcdex#if:len(x) == 1 {lead}
recursive calcuation of gcd and linear combination
for a sequence of integers.
Given  (x1, x2, x3)
Returns (y1, y1, y3, g)
such that g is the gcd and x1*y1+x2*y2+x3*y3 - g = 0
Note, that this is only one such linear combination.

## cos._eval_rewrite_as_sqrt#if:pi_coeff.is_integer/return {lead}
it was unevaluated

## cos._eval_rewrite_as_sqrt._cospi257 {doc}
 Express cos(pi/257) explicitly as a function of radicals
                Based upon the equations in
                http://math.stackexchange.com/questions/516142/how-does-cos2-pi-257-look-like-in-real-radicals
                See also http://www.susqu.edu/brakke/constructions/257-gon.m.txt
            

## cos._eval_rewrite_as_sqrt#assign:cst_table_some {lead}
65537 is the only other known Fermat prime and the very
large expression is intentionally omitted from SymPy; see
http://www.susqu.edu/brakke/constructions/65537-gon.m.txt

## cos._eval_rewrite_as_sqrt._fermatCoords#assign:primes {lead}
if n can be factored in terms of Fermat primes with
multiplicity of each being 1, return those primes, else
False

## cos._eval_rewrite_as_sqrt#if:not pi_coeff.q % 2 {trail}
recursively remove factors of 2

## cos._eval_expand_trig#if:arg.is_Add {trail}
TODO: Do this more efficiently for more than two terms

## tan.inverse {doc}

        Returns the inverse of this function.
        

## tan.eval#if:pi_coeff is not None/if:pi_coeff.is_Rational/assign:table10 {lead}
ensure simplified results are returned for n*pi/5, n*pi/10

## tan.eval#if:pi_coeff is not None/if:pi_coeff.is_Rational/assign:cresult, sresult {lead}
see cos() to specify which expressions should  be
expanded automatically in terms of radicals

## tan.eval#if:arg.is_Add/if:m/if:tanm is S.ComplexInfinity/else {trail}
tanm == 0

## tan._eval_is_extended_real#return {lead}
FIXME: currently tan(pi/2) return zoo

## cot.inverse {doc}

        Returns the inverse of this function.
        

## cot.eval#if:pi_coeff is not None/if:pi_coeff.is_Rational/assign:cresult, sresult {lead}
see cos() to specify which expressions should be
expanded automatically in terms of radicals

## cot.eval#if:arg.is_Add/if:m/if:cotm is S.ComplexInfinity/else {trail}
cotm == 0

## cot._eval_expand_trig#return/arg:arg {trail}
XXX sec and csc return 1/cos and 1/sin

## ReciprocalTrigonometricFunction {doc}
Base class for reciprocal functions of trigonometric functions. 

## ReciprocalTrigonometricFunction._reciprocal_of {trail}
mandatory, to be defined in subclass

## ReciprocalTrigonometricFunction._is_even {lead~1}
_is_even and _is_odd are used for correct evaluation of csc(-x), sec(-x)
TODO refactor into TrigonometricFunction common parts of
trigonometric functions eval() like even/odd, func(x+2*k*pi), etc.

## ReciprocalTrigonometricFunction._is_even {lead~2}
optional, to be defined in subclasses:

## ReciprocalTrigonometricFunction._call_reciprocal#assign:o {lead}
Calls method_name on _reciprocal_of

## ReciprocalTrigonometricFunction._calculate_reciprocal#assign:t {lead}
If calling method_name on _reciprocal_of returns a value != None
then return the reciprocal of that value

## ReciprocalTrigonometricFunction._rewrite_reciprocal#assign:t {lead}
Special handling for rewrite functions. If reciprocal rewrite returns
unmodified expression, then return None

## sec.taylor_term#if:n < 0 or n % 2 == 1 {lead}
Reference Formula:
http://functions.wolfram.com/ElementaryFunctions/Sec/06/01/02/01/

## sinc.fdiff#if:argindex == 1/return {lead}
We would like to return the Piecewise here, but Piecewise.diff
currently can't handle removable singularities, meaning things
like sinc(x).diff(x, 2) give the wrong answer at x = 0. See
https://github.com/sympy/sympy/issues/11402.

return Piecewise(((x*cos(x) - sin(x))/x**2, Ne(x, S.Zero)), (S.Zero, S.true))

## InverseTrigonometricFunction {lead}
\##############################################################################
\########################## TRIGONOMETRIC INVERSES ############################
\##############################################################################

## InverseTrigonometricFunction {doc}
Base class for inverse trigonometric functions.

## InverseTrigonometricFunction._asin_table#return {lead}
Only keys with could_extract_minus_sign() == False
are actually needed.

## InverseTrigonometricFunction._atan_table#return {lead}
Only keys with could_extract_minus_sign() == False
are actually needed.

## InverseTrigonometricFunction._acsc_table#return {lead}
Keys for which could_extract_minus_sign()
will obviously return True are omitted.

## asin.eval#if:isinstance(arg, sin)/if:ang.is_comparable/assign:ang {trail}
restrict to [0,2*pi)

## asin.eval#if:isinstance(arg, sin)/if:ang.is_comparable/if:ang > pi {trail}
restrict to (-pi,pi]

## asin.eval#if:isinstance(arg, sin)/if:ang.is_comparable/if:ang > pi/2 {lead}
restrict to [-pi/2,pi/2]

## asin.eval#if:isinstance(arg, cos) {trail}
acos(x) + asin(x) = pi/2

## asin._eval_as_leading_term {trail}
asin

## asin._eval_as_leading_term#if:x0 in (-S.One, S.One, S.ComplexInfinity) {lead}
Handling branch points

## asin._eval_as_leading_term#if:(1 - x0**2).is_negative {lead}
Handling points lying on branch cuts (-oo, -1) U (1, oo)

## asin._eval_nseries {trail}
asin

## asin._eval_nseries#if:arg0 is S.One/if:not g.is_meromorphic(x, 0) {trail}
cannot be expanded

## asin._eval_nseries#if:arg0 is S.NegativeOne/if:not g.is_meromorphic(x, 0) {trail}
cannot be expanded

## asin.inverse {doc}

        Returns the inverse of this function.
        

## acos.eval#if:isinstance(arg, cos)/if:ang.is_comparable/assign:ang {trail}
restrict to [0,2*pi)

## acos.eval#if:isinstance(arg, cos)/if:ang.is_comparable/if:ang > pi {trail}
restrict to [0,pi]

## acos.eval#if:isinstance(arg, sin) {trail}
acos(x) + asin(x) = pi/2

## acos._eval_as_leading_term {trail}
acos

## acos._eval_as_leading_term#if:x0 == 1 {lead}
Handling branch points

## acos._eval_as_leading_term#if:(1 - x0**2).is_negative {lead}
Handling points lying on branch cuts (-oo, -1) U (1, oo)

## acos._eval_nseries {trail}
acos

## acos._eval_nseries#if:arg0 is S.One/if:not g.is_meromorphic(x, 0) {trail}
cannot be expanded

## acos._eval_nseries#if:arg0 is S.NegativeOne/if:not g.is_meromorphic(x, 0) {trail}
cannot be expanded

## acos.inverse {doc}

        Returns the inverse of this function.
        

## atan.eval#if:isinstance(arg, tan)/if:ang.is_comparable/assign:ang {trail}
restrict to [0,pi)

## atan.eval#if:isinstance(arg, tan)/if:ang.is_comparable/if:ang > pi/2 {trail}
restrict to [-pi/2,pi/2]

## atan.eval#if:isinstance(arg, cot) {trail}
atan(x) + acot(x) = pi/2

## atan.eval#if:isinstance(arg, cot)/if:ang.is_comparable/if:ang > pi/2 {trail}
restrict to [-pi/2,pi/2]

## atan._eval_as_leading_term {trail}
atan

## atan._eval_as_leading_term#if:x0 in (-S.ImaginaryUnit, S.ImaginaryUnit, S.ComplexInfinity) {lead}
Handling branch points

## atan._eval_as_leading_term#if:(1 + x0**2).is_negative {lead}
Handling points lying on branch cuts (-I*oo, -I) U (I, I*oo)

## atan._eval_nseries {trail}
atan

## atan.inverse {doc}

        Returns the inverse of this function.
        

## acot.eval#if:arg.is_number/if:arg in atan_table/if:ang > pi/2 {trail}
restrict to (-pi/2,pi/2]

## acot.eval#if:isinstance(arg, cot)/if:ang.is_comparable/assign:ang {trail}
restrict to [0,pi)

## acot.eval#if:isinstance(arg, cot)/if:ang.is_comparable/if:ang > pi/2 {trail}
restrict to (-pi/2,pi/2]

## acot.eval#if:isinstance(arg, tan) {trail}
atan(x) + acot(x) = pi/2

## acot.eval#if:isinstance(arg, tan)/if:ang.is_comparable/if:ang > pi/2 {trail}
restrict to (-pi/2,pi/2]

## acot.taylor_term#if:n == 0/return {trail}
FIX THIS

## acot._eval_as_leading_term {trail}
acot

## acot._eval_as_leading_term#if:x0 in (-S.ImaginaryUnit, S.ImaginaryUnit, S.Zero) {lead}
Handling branch points

## acot._eval_as_leading_term#if:x0.is_imaginary and (1 + x0**2).is_positive {lead}
Handling points lying on branch cuts [-I, I]

## acot._eval_nseries {trail}
acot

## acot.inverse {doc}

        Returns the inverse of this function.
        

## asec.eval#if:isinstance(arg, sec)/if:ang.is_comparable/assign:ang {trail}
restrict to [0,2*pi)

## asec.eval#if:isinstance(arg, sec)/if:ang.is_comparable/if:ang > pi {trail}
restrict to [0,pi]

## asec.eval#if:isinstance(arg, csc) {trail}
asec(x) + acsc(x) = pi/2

## asec.inverse {doc}

        Returns the inverse of this function.
        

## asec._eval_as_leading_term {trail}
asec

## asec._eval_as_leading_term#if:x0 == 1 {lead}
Handling branch points

## asec._eval_as_leading_term#if:x0.is_real and (1 - x0**2).is_positive {lead}
Handling points lying on branch cuts (-1, 1)

## asec._eval_nseries {trail}
asec

## acsc.eval#if:isinstance(arg, csc)/if:ang.is_comparable/assign:ang {trail}
restrict to [0,2*pi)

## acsc.eval#if:isinstance(arg, csc)/if:ang.is_comparable/if:ang > pi {trail}
restrict to (-pi,pi]

## acsc.eval#if:isinstance(arg, csc)/if:ang.is_comparable/if:ang > pi/2 {lead}
restrict to [-pi/2,pi/2]

## acsc.eval#if:isinstance(arg, sec) {trail}
asec(x) + acsc(x) = pi/2

## acsc.inverse {doc}

        Returns the inverse of this function.
        

## acsc._eval_as_leading_term {trail}
acsc

## acsc._eval_as_leading_term#if:x0 in (-S.One, S.One, S.Zero) {lead}
Handling branch points

## acsc._eval_as_leading_term#if:x0.is_real and (1 - x0**2).is_positive {lead}
Handling points lying on branch cuts (-1, 1)

## acsc._eval_nseries {trail}
acsc

## atan2.eval#if:x is S.NegativeInfinity/if:y.is_zero/return {lead}
Special case y = 0 because we define Heaviside(0) = 1/2

## atan2.fdiff#if:argindex == 1/return {lead}
Diff wrt y

## atan2.fdiff#if:argindex == 1/elif:argindex == 2/return {lead}
Diff wrt x
