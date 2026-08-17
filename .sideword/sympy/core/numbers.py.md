---
style: plain
---

## comp#if:not tol/if:tol is None/if:not fa and not fb/return {lead}
no floats -- compare exactly

## comp#if:not tol/if:tol is None/for:_ in range(2) {lead}
get a to be pure_complex

## mpf_norm {doc}
Return the mpf tuple normalized appropriately for the indicated
    precision after doing a check to see if zero should be returned or
    not when the mantissa is 0. ``mpf_normlize`` always assumes that this
    is zero, but it may not be since the mantissa for mpf's values "+inf",
    "-inf" and "nan" have a mantissa of zero, too.

    Note: this is not intended to validate a given mpf tuple, so sending
    mpf tuples that were not created by mpmath may produce bad results. This
    is only a wrapper to ``mpf_normalize`` which provides the check for non-
    zero mpfs that have a 0 for the mantissa.
    

## mpf_norm#if:not man/if:not bc {lead}
hack for mpf_normalize which does not do this;
it assumes that if man is zero the result is 0
(see issue 6639)

## mpf_norm#if:not man/if:not bc/else/return {lead}
don't change anything; this should already
be a well formed mpf tuple

## mpf_norm#import:mpmath.libmp.backend {lead}
Necessary if mpmath is using the gmpy backend

## _errdict {lead}
TODO: we should use the warnings module

## seterr {doc}

    Should SymPy raise an exception on 0/0 or return a nan?

    divide == True .... raise an exception
    divide == False ... return nan
    

## _decimal_to_Rational_prec {doc}
Convert an ordinary decimal instance to a Rational.

## _decimal_to_Rational_prec#if:e >= 0 {trail}
it's an integer

## _literal_float {doc}
Return True if n starts like a floating point number.

## igcd#decorator:lru_cache {lead~1}
(a,b) -> gcd(a,b)

## igcd#decorator:lru_cache {lead~2}
TODO caching with decorator, but not to degrade performance

## igcd#if:HAS_GMPY {trail}
Using gmpy if present to speed up.

## igcd_lehmer {doc}
Computes greatest common divisor of two integers.

    Explanation
    ===========

    Euclid's algorithm for the computation of the greatest
    common divisor  gcd(a, b)  of two (positive) integers
    a and b is based on the division identity
        a = q*b + r,
    where the quotient  q  and the remainder  r  are integers
    and  0 <= r < b. Then each common divisor of  a  and  b
    divides  r, and it follows that  gcd(a, b) == gcd(b, r).
    The algorithm works by constructing the sequence
    r0, r1, r2, ..., where  r0 = a, r1 = b,  and each  rn
    is the remainder from the division of the two preceding
    elements.

    In Python, q = a // b  and  r = a % b  are obtained by the
    floor division and the remainder operations, respectively.
    These are the most expensive arithmetic operations, especially
    for large  a  and  b.

    Lehmer's algorithm is based on the observation that the quotients
    qn = r(n-1) // rn  are in general small integers even
    when  a  and  b  are very large. Hence the quotients can be
    usually determined from a relatively small number of most
    significant bits.

    The efficiency of the algorithm is further enhanced by not
    computing each long remainder in Euclid's sequence. The remainders
    are linear combinations of  a  and  b  with integer coefficients
    derived from the quotients. The coefficients can be computed
    as far as the quotients can be determined from the chosen
    most significant parts of  a  and  b. Only then a new pair of
    consecutive remainders is computed and the algorithm starts
    anew with this pair.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Lehmer%27s_GCD_algorithm

    

## igcd_lehmer#assign:nbits {lead}
The algorithm works by using one or two digit division
whenever possible. The outer loop will replace the
pair (a, b) with a pair of shorter consecutive elements
of the Euclidean gcd sequence until a and b
fit into two Python (long) int digits.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/assign:n {lead}
Quotients are mostly small integers that can
be determined from most significant bits.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/assign:x, y/item:int(a >> n)/arg:a >> n {trail}
most significant bits

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/assign:A, B, C, D {lead}
Elements of the Euclidean gcd sequence are linear
combinations of a and b with integer coefficients.
Compute the coefficients of consecutive pairs
    a' = A*a + B*b, b' = C*a + D*b
using small integer arithmetic as far as possible.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/assign:A, B, C, D/item:1~1 {trail}
initial values

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/if:y + C <= 0 {lead~1}
The coefficients alternate in sign while looping.
The inner loop combines two steps to keep track
of the signs.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/if:y + C <= 0 {lead~2}
At this point we have
  A > 0, B <= 0, C <= 0, D > 0,
  x' = x + B <= x < x" = x + A,
  y' = y + C <= y < y" = y + D,
and
  x'*N <= a' < x"*N, y'*N <= b' < y"*N,
where N = 2**n.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/if:y + C <= 0 {lead~3}
Now, if y' > 0, and x"//y' and x'//y" agree,
then their common value is equal to  q = a'//b'.
In addition,
  x'%y" = x' - q*y" < x" - q*y' = x"%y',
and
  (x'%y")*N < a'%b' < (x"%y')*N.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/if:y + C <= 0 {lead~4}
On the other hand, we also have  x//y == q,
and therefore
  x'%y" = x + B - q*(y + D) = x%y + B',
  x"%y' = x + A - q*(y + C) = x%y + A',
where
   B' = B - q*D < 0, A' = A - q*C > 0.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/assign:x_qy, B_qD {lead}
Now  x'//y" <= q, and equality holds if
  x' - q*y" = (x - q*y) + (B - q*D) >= 0.
This is a minor optimization to avoid division.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/assign:x, y~1 {lead}
Next step in the Euclidean sequence.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/if:y + D <= 0 {lead}
At this point the signs of the coefficients
change and their roles are interchanged.
  A <= 0, B > 0, C > 0, D < 0,
  x' = x + A <= x < x" = x + B,
  y' = y + D < y < y" = y + C.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/while:True/assign:A, B, C, D~2/item:C {post}
Now the conditions on top of the loop
are again satisfied.
  A > 0, B < 0, C < 0, D > 0.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/if:B == 0/assign:a, b {lead}
This can only happen when y == 0 in the beginning
and the inner loop does nothing.
Long division is forced.

## igcd_lehmer#while:a.bit_length() > nbits and b != 0/assign:a, b {lead}
Compute new long arguments using the coefficients.

## igcd_lehmer#while:b {lead}
Small divisors. Finish with the standard algorithm.

## ilcm#for:b in args[1:]/assign:a {trail}
since gcd(a,b) | a

## Number {doc}
Represents atomic numbers in SymPy.

    Explanation
    ===========

    Floating point numbers are represented by the Float class.
    Rational numbers (of any size) are represented by the Rational class.
    Integer numbers (of any size) are represented by the Integer class.
    Float and Rational are subclasses of Number; Integer is a subclass
    of Rational.

    For example, ``2/3`` is represented as ``Rational(2, 3)`` which is
    a different object from the floating point number obtained with
    Python division ``2/3``. Even for numbers that are exactly
    represented in binary, there is a difference between how two forms,
    such as ``Rational(1, 2)`` and ``Float(0.5)``, are used in SymPy.
    The rational form is to be preferred in symbolic computations.

    Other kinds of numbers, such as algebraic numbers ``sqrt(2)`` or
    complex numbers ``3 + 4*I``, are not instances of Number class as
    they are not atomic.

    See Also
    ========

    Float, Integer, Rational
    

## Number._prec {lead}
Used to make max(x._prec, y._prec) return x._prec when only x is a float

## Number.__new__#if:isinstance(obj, str)/assign:_obj {trail}
float('INF') == float('inf')

## Number._as_mpf_val {doc}
Evaluation of mpf tuple accurate to at least prec bits.

## Number._eval_order#return {lead}
Order(5, x, y) -> Order(1,x,y)

## Number._eval_subs#return {trail}
there is no other possibility

## Number.as_coeff_mul#if:self.is_Rational or not rational {lead}
a -> c*t

## Number.as_coeff_add#if:self.is_Rational {lead}
a -> c + t

## Number.as_coeff_Mul {doc}
Efficiently extract the coefficient of a product. 

## Number.as_coeff_Add {doc}
Efficiently extract the coefficient of a summation. 

## Number.gcd {doc}
Compute GCD of `self` and `other`. 

## Number.lcm {doc}
Compute LCM of `self` and `other`. 

## Number.cofactors {doc}
Compute GCD and cofactors of `self` and `other`. 

## Float.is_rational {lead}
A Float represents many real numbers,
both rational and irrational.

## Float.__new__#del:prec {trail}
avoid using this deprecated kwarg

## Float.__new__#if:isinstance(num, str)/assign:num {lead}
Float accepts spaces as digit separators

## Float.__new__#if:isinstance(num, str)/elif:_is_numpy_instance(num) {trail}
support for numpy datatypes

## Float.__new__#if:precision is None or precision == '' {lead}
decimal precision(dps) is set and maybe binary precision(precision)
as well.From here on binary precision is used to compute the Float.
Hence, if supplied use binary precision else translate from decimal
precision.

## Float.__new__#if:isinstance(num, float)/elif:isinstance(num, tuple) and len(num) in (3, 4)/if:isinstance(num[1], str)/assign:num {lead}
it's a hexadecimal (coming from a pickled object)

## Float.__new__#if:isinstance(num, float)/elif:isinstance(num, tuple) and len(num) in (3, 4)/if:isinstance(num[1], str)/if:num[1].endswith('L') {lead}
If we're loading an object pickled in Python 2 into
Python 3, we may need to strip a tailing 'L' because
of a shim for int on Python 3, see issue #13470.

## Float.__new__#if:isinstance(num, float)/elif:isinstance(num, tuple) and len(num) in (3, 4)/if:isinstance(num[1], str)/if:num[1].startswith('0x') {lead}
Strip leading '0x' - gmpy2 only documents such inputs
with base prefix as valid when the 2nd argument (base) is 0.
When mpmath uses Sage as the backend, however, it
ends up including '0x' when preparing the picklable tuple.
See issue #19690.

## Float.__new__#if:isinstance(num, float)/elif:isinstance(num, tuple) and len(num) in (3, 4)/if:isinstance(num[1], str)/assign:num[1] {lead}
Now we can assume that it is in standard form

## Float.__new__#if:isinstance(num, float)/elif:isinstance(num, tuple) and len(num) in (3, 4)/if:isinstance(num[1], str)/else/if:len(num) == 4/return {lead}
handle normalization hack

## Float.__new__#if:isinstance(num, float)/elif:isinstance(num, tuple) and len(num) in (3, 4)/if:isinstance(num[1], str)/else/if:len(num) == 4/else/return {lead}
don't compute number or else it may
over/underflow

## Float._new#if:zero and _mpf_ == fzero {lead}
special cases

## Float._new#if:zero and _mpf_ == fzero/return {trail}
Float(0) -> 0.0; Float._new((0,0,0,0)) -> 0

## Float.__getnewargs_ex__ {lead}
mpz can't be pickled

## Float.__mod__#if:isinstance(other, Rational) and other.q != 1 and global_parameters.evaluate/return {lead}
calculate mod with Rationals, *then* round the result

## Float._eval_power {doc}

        expt is symbolic object but not equal to 0, 1

        (-p)**r -> exp(r*log(-p)) -> exp(r*(log(p) + I*Pi)) ->
                  -> p**r*(sin(Pi*r) + cos(Pi*r)*I)
        

## Float.__int__#return/arg:mlib.to_int(self._mpf_)/arg:self._mpf_ {trail}
uses round_fast = round_down

## Float.__eq__#if:other.is_Float/return {lead}
comparison is exact
so Float(.1, 3) != Float(.1, 33)

## Float.__eq__#if:other.is_Number/assign:ompf {lead}
numbers should compare at the same precision;
all _as_mpf_val routines should be sure to abide
by the request to change the prec if necessary; if
they don't, the equality test will fail since it compares
the mpf tuples

## Float.__eq__#return {trail}
Float != non-Number

## Float._Frel#if:other.is_Rational/expr:''' >>> f = Float(.1,2) >>> i = 1234567890 >>> (f*i)._mpf_ (0, 471, 18, 9) >>> mlib.mpf_mul(f._mpf_, mlib.from_int(i)) (0, 505555550955, -12, 39) ''' {lead}
test self*other.q <?> other.p without losing precision

## <module>#assign:converter[float] {lead}
Add sympify converters

## RealNumber {lead}
this is here to work nicely in Sage

## Rational.__new__#if:q is None/if:isinstance(p, SYMPY_INTS)/else/if:not isinstance(p, str)/try/except:(SympifyError, SyntaxError)/pass {trail}
error will raise below

## Rational.__new__#if:q is None/if:isinstance(p, SYMPY_INTS)/else/if:not isinstance(p, str)/else/try/except:ValueError/pass {trail}
error will raise below

## Rational.__new__#if:q == 0 {lead}
p and q are now ints

## Rational.__add__#if:global_parameters.evaluate/if:isinstance(other, Integer)/elif:isinstance(other, Rational)/return {lead}
TODO: this can probably be optimized more

## Rational.__mod__#if:global_parameters.evaluate/if:isinstance(other, Float)/return {lead}
calculate mod with Rationals, *then* round the answer

## Rational._eval_power#if:isinstance(expt, Number)/if:expt.is_extended_negative/assign:ne {lead}
(3/4)**-2 -> (4/3)**2

## Rational._eval_power#if:isinstance(expt, Number)/if:expt is S.Infinity {trail}
-oo already caught by test for negative

## Rational._eval_power#if:isinstance(expt, Number)/if:expt is S.Infinity/if:self.p > self.q/return {lead}
(3/2)**oo -> oo

## Rational._eval_power#if:isinstance(expt, Number)/if:expt is S.Infinity/if:self.p < -self.q/return {lead}
(-3/2)**oo -> oo + I*oo

## Rational._eval_power#if:isinstance(expt, Number)/if:isinstance(expt, Integer)/return {lead}
(4/3)**2 -> 4**2 / 3**2

## Rational.__eq__#if:not isinstance(other, Number)/return {lead}
S(0) == S.false is False
S(0) == False is True

## Rational.__eq__#if:other.is_Rational/return {lead}
a Rational is always in reduced form so will never be 2/4
so we can just check equivalence of args

## Rational.__eq__#if:other.is_Float/if:self.q & (self.q - 1) {lead}
all Floats have a denominator that is a power of 2
so if self doesn't, it can't be equal to other

## Rational.__eq__#if:other.is_Float/if:not t/if:not self.is_Integer or self.is_even {lead}
other is an odd integer

## Rational.__eq__#if:other.is_Float/if:t > 0/if:not self.is_Integer {lead}
other is an even integer

## Rational.__eq__#if:other.is_Float/if:t > 0/return {lead}
does m*2**t == self.p

## Rational.__eq__#if:other.is_Float/if:self.is_Integer {lead}
does non-integer s*m/2**-t = p/q?

## Rational._Rrel#try {lead}
if you want self < other, pass self, other, __gt__

## Rational.factors {doc}
A wrapper to factorint which return factors of self that are
        smaller than limit (or cheap to compute). Special methods of
        factoring are disabled by default so that only trial division is used.
        

## Rational.as_coeff_Mul {doc}
Efficiently extract the coefficient of a product. 

## Rational.as_coeff_Add {doc}
Efficiently extract the coefficient of a summation. 

## Integer.__new__#try {lead}
whereas we cannot, in general, make a Rational from an
arbitrary expression, we can make an Integer unambiguously
(except when a non-integer expression happens to round to
an integer). So we proceed by taking int() of the input and
let the int routines determine whether the expression can
be made into an int or whether an error should be raised.

## Integer.__new__#if:ival == 1 {lead}
We only work with well-behaved integer types. This converts, for
example, numpy.int32 instances.

## Integer.__int__ {lead}
Arithmetic operations are here for efficiency

## Integer.__add__ {lead}
TODO make it decorator + bytecodehacks?

## Integer._eval_is_odd {lead}
\#######################################

## Integer._eval_power {doc}

        Tries to do some simplifications on self**expt

        Returns None if no further simplifications can be done.

        Explanation
        ===========

        When exponent is a fraction (so we have for example a square root),
        we try to find a simpler representation by factoring the argument
        up to factors of 2**15, e.g.

          - sqrt(4) becomes 2
          - sqrt(-4) becomes 2*I
          - (2**(3+7)*3**(6+7))**Rational(1,7) becomes 6*18**(3/7)

        Further simplification would require a special call to factorint on
        the argument which is not done here for sake of speed.

        

## Integer._eval_power#if:expt is S.Infinity/return {lead}
cases -1, 0, 1 are done in their respective classes

## Integer._eval_power#if:not isinstance(expt, Number)/if:self.is_negative and expt.is_even {lead}
simplify when expt is even
(-2)**k --> 2**k

## Integer._eval_power#if:isinstance(expt, Float)/return {lead}
Rational knows how to exponentiate by a Float

## Integer._eval_power#if:expt is S.Half and self.is_negative/return {lead}
we extract I for this special case since everyone is doing so

## Integer._eval_power#if:expt.is_negative/assign:ne {lead}
invert base and change sign on exponent

## Integer._eval_power#assign:x, xexact {lead}
see if base is a perfect root, sqrt(4) --> 2

## Integer._eval_power#if:xexact/assign:result {lead}
if it's a perfect root we've finished

## Integer._eval_power#assign:b_pos {lead~1}
The following is an algorithm where we collect perfect roots
from the factors of base.

## Integer._eval_power#assign:b_pos {lead~2}
if it's not an nth root, it still might be a perfect power

## Integer._eval_power#assign:out_int {lead}
now process the dict of factors

## Integer._eval_power#assign:out_int {trail}
integer part

## Integer._eval_power#assign:out_rad {trail}
extracted radicals

## Integer._eval_power#for:prime, exponent in dict.items()/assign:div_e, div_m {lead}
remove multiples of expt.q: (2**12)**(1/10) -> 2*(2**2)**(1/10)

## Integer._eval_power#for:prime, exponent in dict.items()/if:div_m > 0/assign:g {lead}
see if the reduced exponent shares a gcd with e.q
(2**2)**(1/10) -> 2**(1/5)

## Integer._eval_power#for:p, ex in sqr_dict.items() {lead}
identify gcd of remaining powers

## Integer.__lshift__ {lead}
These bitwise operations (__lshift__, __rlshift__, ..., __invert__) are defined
for Integer only and not for general SymPy expressions. This is to achieve
compatibility with the numbers.Integral ABC which only defines these operations
among instances of numbers.Integral. Therefore, these methods check explicitly for
integer types rather than using sympify because they should not accept arbitrary
symbolic expressions and there is no symbolic analogue of numbers.Integral's
bitwise operations.

## <module>#assign:converter[int] {lead}
Add sympify converters

## AlgebraicNumber {doc}

    Class for representing algebraic numbers in SymPy.

    Symbolically, an instance of this class represents an element
    $\alpha \in \mathbb{Q}(\theta) \hookrightarrow \mathbb{C}$. That is, the
    algebraic number $\alpha$ is represented as an element of a particular
    number field $\mathbb{Q}(\theta)$, with a particular embedding of this
    field into the complex numbers.

    Formally, the primitive element $\theta$ is given by two data points: (1)
    its minimal polynomial (which defines $\mathbb{Q}(\theta)$), and (2) a
    particular complex number that is a root of this polynomial (which defines
    the embedding $\mathbb{Q}(\theta) \hookrightarrow \mathbb{C}$). Finally,
    the algebraic number $\alpha$ which we represent is then given by the
    coefficients of a polynomial in $\theta$.
    

## AlgebraicNumber.free_symbols {lead}
Optional alias symbol is not free.
Actually, alias should be a Str, but some methods
expect that it be an instance of Expr.

## AlgebraicNumber.is_aliased {doc}
Returns ``True`` if ``alias`` was set. 

## AlgebraicNumber.as_poly {doc}
Create a Poly instance from ``self``. 

## AlgebraicNumber.as_expr {doc}
Create a Basic expression from ``self``. 

## AlgebraicNumber.coeffs {doc}
Returns all SymPy coefficients of an algebraic number. 

## AlgebraicNumber.native_coeffs {doc}
Returns all native coefficients of an algebraic number. 

## AlgebraicNumber.to_algebraic_integer {doc}
Convert ``self`` to an algebraic integer. 

## AlgebraicNumber._eval_simplify#for:r in [r for r in self.minpoly.all_roots() if r.func != CRootOf]/if:minpoly(self.root - r).is_Symbol/if:measure(r) < ratio*measure(self.root) {lead}
use the matching root if it's simpler

## AlgebraicNumber.is_primitive_element {doc}

        Say whether this algebraic number $\alpha \in \mathbb{Q}(\theta)$ is
        equal to the primitive element $\theta$ for its field.
        

## AlgebraicNumber.is_primitive_element#return {lead}
Second case occurs if self.minpoly is linear:

## AlgebraicNumber.primitive_element {doc}

        Get the primitive element $\theta$ for the number field
        $\mathbb{Q}(\theta)$ to which this algebraic number $\alpha$ belongs.

        Returns
        =======

        AlgebraicNumber

        

## AlgebraicNumber.minpoly_of_element {doc}

        Compute the minimal polynomial for this algebraic number.

        Explanation
        ===========

        Recall that we represent an element $\alpha \in \mathbb{Q}(\theta)$.
        Our instance attribute ``self.minpoly`` is the minimal polynomial for
        our primitive element $\theta$. This method computes the minimal
        polynomial for $\alpha$.

        

## AlgebraicNumber.to_root {doc}

        Convert to an :py:class:`~.Expr` that is not an
        :py:class:`~.AlgebraicNumber`, specifically, either a
        :py:class:`~.ComplexRootOf`, or, optionally and where possible, an
        expression in radicals.

        Parameters
        ==========

        radicals : boolean, optional (default=True)
            If ``True``, then we will try to return the root as an expression
            in radicals. If that is not possible, we will return a
            :py:class:`~.ComplexRootOf`.

        minpoly : :py:class:`~.Poly`
            If the minimal polynomial for `self` has been pre-computed, it can
            be passed in order to save time.

        

## AlgebraicNumber._to_root_by_intervals#assign:n {lead}
Make n more than the number of decimal places in D0. This is to
eliminate false positives, i.e. cases where we appear to belong to
an interval but only due to rounding errors.

## AlgebraicNumber._to_root_by_distance#assign:prec1 {lead}
Compare sympy.polys.numberfields.minpoly._choose_factor()

## RationalConstant {doc}

    Abstract base class for rationals with specific behaviors

    Derived classes must define class attributes p and q and should probably all
    be singletons.
    

## Zero._eval_power#assign:coeff, terms {lead}
infinities are already handled with pos and neg
tests above; now throw away leading numbers on Mul
exponent

## Zero._eval_power#if:coeff is not S.One {trail}
there is a Number to discard

## Zero._eval_order#return {lead}
Order(0,x) -> 0

## Infinity._eval_power {doc}

        ``expt`` is symbolic object but not equal to 0 or 1.

        ================ ======= ==============================
        Expression       Result  Notes
        ================ ======= ==============================
        ``oo ** nan``    ``nan``
        ``oo ** -p``     ``0``   ``p`` is number, ``oo``
        ================ ======= ==============================

        See Also
        ========
        Pow
        NaN
        NegativeInfinity

        

## NegativeInfinity {doc}
Negative infinite quantity.

    NegativeInfinity is a singleton, and can be accessed
    by ``S.NegativeInfinity``.

    See Also
    ========

    Infinity
    

## NegativeInfinity._eval_power {doc}

        ``expt`` is symbolic object but not equal to 0 or 1.

        ================ ======= ==============================
        Expression       Result  Notes
        ================ ======= ==============================
        ``(-oo) ** nan`` ``nan``
        ``(-oo) ** oo``  ``nan``
        ``(-oo) ** -oo`` ``nan``
        ``(-oo) ** e``   ``oo``  ``e`` is positive even integer
        ``(-oo) ** o``   ``-oo`` ``o`` is positive odd integer
        ================ ======= ==============================

        See Also
        ========

        Infinity
        Pow
        NaN

        

## NaN.__eq__#return {lead}
NaN is structurally equal to another NaN

## NaN.__gt__ {lead}
Expr will _sympify and raise TypeError

## NumberSymbol.approximation {doc}
 Return an interval with number_cls endpoints
        that contains the value of NumberSymbol.
        If not implemented, then return None.
        

## NumberSymbol.__eq__#return {trail}
NumberSymbol != non-(Number|self)

## NumberSymbol.__int__#raise:NotImplementedError {lead}
subclass with appropriate return value

## Exp1.is_negative {trail}
XXX Forces is_negative/is_nonnegative

## Exp1._eval_power_exp_is_pow#if:isinstance(arg, log)/elif:not arg.is_Add {lead}
don't autoexpand Pow or Mul (see the issue 3351):

## Exp1._eval_power_exp_is_pow#if:isinstance(arg, log)/elif:not arg.is_Add/if:coeff/if:(2*coeff).is_integer/elif:coeff.is_Rational/assign:ncoeff {trail}
restrict to [0, 2pi)

## Exp1._eval_power_exp_is_pow#if:isinstance(arg, log)/elif:not arg.is_Add/if:coeff/if:(2*coeff).is_integer/elif:coeff.is_Rational/if:ncoeff > 1 {trail}
restrict to (-pi, pi]

## Exp1._eval_power_exp_is_pow#if:isinstance(arg, log)/elif:not arg.is_Add/assign:coeff, terms {lead~1}
Warning: code in risch.py will be very sensitive to changes
in this (see DifferentialExtension).

## Exp1._eval_power_exp_is_pow#if:isinstance(arg, log)/elif:not arg.is_Add/assign:coeff, terms {lead~2}
look for a single log factor

## Exp1._eval_power_exp_is_pow#if:isinstance(arg, log)/elif:not arg.is_Add/if:coeff in (oo, -oo) {lead}
but it can't be multiplied by oo

## GoldenRatio._as_mpf_val#param:self {post}
XXX track down why this has to be increased

## EulerGamma._as_mpf_val#param:self {post}
XXX track down why this has to be increased

## Catalan._as_mpf_val#assign:v {lead}
XXX track down why this has to be increased

## ImaginaryUnit._eval_power {doc}

        b is I = sqrt(-1)
        e is symbolic object but not equal to 0, 1

        I**r -> (-1)**(r/2) -> exp(r/2*Pi*I) -> sin(Pi*r/2) + cos(Pi*r/2)*I, r is decimal
        I**0 mod 4 -> 1
        I**1 mod 4 -> I
        I**2 mod 4 -> -1
        I**3 mod 4 -> -I
        

## sympify_mpq {lead}
XXX: The sympify_mpq function here was never used because it is
overridden by the other sympify_mpq function below. Maybe it should just
be removed or maybe it should be used for something...
