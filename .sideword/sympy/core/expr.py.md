---
style: plain
---

## Expr {doc}

    Base class for algebraic expressions.

    Explanation
    ===========

    Everything that requires arithmetic operations to be defined
    should subclass this class, instead of Basic (which should be
    used only for argument storage and expression manipulation, i.e.
    pattern matching, substitutions, etc).

    If you want to override the comparisons of expressions:
    Should use _eval_is_ge for inequality, or _eval_is_eq, with multiple dispatch.
    _eval_is_ge return true if x >= y, false if x < y, and None if the two types
    are not comparable or the comparison is indeterminate

    See Also
    ========

    sympy.core.basic.Basic
    

## Expr.is_scalar {trail}
self derivative is 1

## Expr.sort_key#if:expr.is_Pow/if:expr.base is S.Exp1/assign:expr, exp {lead}
If we remove this, many doctests will go crazy:
(keeps E**x sorted like the exp(x) function,
 part of exp(x) to E**x transition)

## Expr.__hash__#assign:h {lead}
hash cannot be cached using cache_it because infinite recurrence
occurs as hash is needed for setting cache dictionary keys

## Expr._hashable_content {doc}
Return a tuple of information about self that can be used to
        compute the hash. If a class defines additional attributes,
        like ``name`` in Symbol, then this method should be updated
        accordingly to return such relevant attributes.
        Defining more than _hashable_content is necessary if __eq__ has
        been defined by a class. See note about this in Basic.__eq__.

## Expr.__eq__#if:not isinstance(other, Basic)/if:iterable(other, exclude=(str, NotIterable) ) and not hasattr(other, '_sympy_')/return {lead}
XXX iterable self should have it's own __eq__
method if the path gives a false negative
comparison

## Expr.__eq__#if:not (self.is_Number and other.is_Number) and ( type(self) != type(other)) {lead}
check for pure number expr

## Expr.__eq__#for:a, b in zip(a, b) {lead}
check number *in* an expression

## Expr._op_priority {lead}
***************
* Arithmetics *
***************
Expr and its sublcasses use _op_priority to determine which object
passed to a binary special method (__mul__, etc.) will handle the
operation. In general, the 'call_highest_priority' decorator will choose
the object with the highest _op_priority to handle the call.
Custom subclasses that want to define their own binary special methods
should set an _op_priority value that is higher than the default.

**NOTE**:
This is a temporary fix, and will eventually be replaced with
something better and more powerful.  See issue 5510.

## Expr.__neg__#assign:c {lead}
Mul has its own __neg__ routine, so we just
create a 2-args Mul with the -1 in the canonical
slot 0.

## Expr.__int__#import:.symbol {lead}
Although we only need to round to the units position, we'll
get one more digit so the extra testing below can be avoided
unless the rounded value rounded to an integer, e.g. if an
expression were equal to 1.9 and we rounded to the unit position
we would get a 2 and would not know if this rounded up or not
without doing a test (as done below). But if we keep an extra
digit we know that 1.9 is not the same as 1 and there is no
need for further testing: our int value is correct. If the value
were 1.99, however, this would round to 2.0 and our int value is
off by one. So...if our round value is the same as the int value
(regardless of how much extra work we do to calculate extra decimal
places) we need to test whether we are off by one.

## Expr.__int__#if:i == r and not (self - i).equals(0) {lead}
off-by-one check

## Expr.__int__#if:i == r and not (self - i).equals(0)/assign:diff_sign {lead}
in the following (self - i).evalf(2) will not always work while
(self - r).evalf(2) and the use of subs does; if the test that
was added when this comment was added passes, it might be safe
to simply use sign to compute this rather than doing this by hand:

## Expr.__float__#assign:result {lead}
Don't bother testing if it's a number; if it's not this is going
to fail, and if it is we still need to check that it evalf'ed to
a number.

## Expr._random#if:free/try/except:(ValueError, TypeError)/return {lead}
if an out of range value resulted in evalf problems
then return None -- XXX is there a way to know how to
select a good random number for a given expression?
e.g. when calculating n! negative values for n should not
be used

## Expr._random#if:not hasattr(nmag, '_prec')/return {lead}
e.g. exp_polar(2*I*pi) doesn't evaluate but is_number is True

## Expr._random#if:nmag._prec == 1/for:prec in giant_steps(2, DEFAULT_MAXPREC) {lead~1}
increase the precision up to the default maximum
precision to see if we can get any significance

## Expr._random#if:nmag._prec == 1/for:prec in giant_steps(2, DEFAULT_MAXPREC) {lead~2}
evaluate

## Expr._random#return {lead}
never got any significance

## Expr.is_constant#if:not free/return {trail}
assume f(1) is some constant

## Expr.is_constant#assign:wrt~1 {lead}
if we are only interested in some symbols and they are not in the
free symbols then this expression is constant wrt those symbols

## Expr.is_constant#assign:expr {lead}
simplify unless this has already been done

## Expr.is_constant#if:expr.is_zero {lead}
is_zero should be a quick assumptions check; it can be wrong for
numbers (see test_is_not_constant test), giving False when it
shouldn't, but hopefully it will never give True unless it is sure.

## Expr.is_constant#assign:wrt_number {lead}
Don't attempt substitution or differentiation with non-number symbols

## Expr.is_constant#assign:failing_number {lead}
try numerical evaluation to see if we get two different values

## Expr.is_constant#if:wrt_number == free/try {lead}
try 0 (for a) and 1 (for b)

## Expr.is_constant#if:wrt_number == free/try/if:a is S.NaN/assign:a {lead}
evaluation may succeed when substitution fails

## Expr.is_constant#if:wrt_number == free/if:a is not None and a is not S.NaN/try/if:b is S.NaN/assign:b {lead}
evaluation may succeed when substitution fails

## Expr.is_constant#if:wrt_number == free/if:a is not None and a is not S.NaN/assign:b~1 {lead}
try random real

## Expr.is_constant#if:wrt_number == free/if:a is not None and a is not S.NaN/assign:b~2 {lead}
try random complex

## Expr.is_constant#for:w in wrt_number {lead}
now we will test each wrt symbol (or all free symbols) to see if the
expression depends on them or not using differentiation. This is
not sufficient for all expressions, however, so we don't return
False if we get a derivative other than 0 with free symbols.

## Expr.equals {doc}
Return True if self == other, False if it doesn't, or None. If
        failing_expression is True then the expression which did not simplify
        to a 0 will be returned instead of None.

        Explanation
        ===========

        If ``self`` is a Number (or complex number) that is not zero, then
        the result is False.

        If ``self`` is a number and has not evaluated to zero, evalf will be
        used to test whether the expression evaluates to zero. If it does so
        and the result has significance (i.e. the precision is either -1, for
        a Rational result, or is greater than 1) then the evalf value will be
        used to return True or False.

        

## Expr.equals#assign:diff {lead}
they aren't the same so see if we can make the difference 0;
don't worry about doing simplification steps one at a time
because if the expression ever goes to 0 then the subsequent
simplification steps that are done will be very fast.

## Expr.equals#if:not diff.has(Add, Mod)/return {lead}
if there is no expanding to be done after simplifying
then this can't be a zero

## Expr.equals#if:len(factors) > 1 {trail}
avoid infinity recursion

## Expr.equals#if:len(factors) > 1/if:None not in fac_zero {trail}
every part can be decided

## Expr.equals#if:not diff.is_number/if:constant is None/return {lead}
e.g. unless the right simplification is done, a symbolic
zero is possible (see expression of issue 6829: without
simplification constant will be None).

## Expr.equals#if:constant is True/assign:ndiff {lead}
this gives a number whether there are free symbols or not

## Expr.equals#if:constant is True/if:ndiff and ndiff.is_comparable {lead}
is_comparable will work whether the result is real
or complex; it could be None, however.

## Expr.equals#if:diff.is_number {lead}
sometimes we can use a simplified result to give a clue as to
what the expression should be; if the expression is *not* zero
then we should have been able to compute that and so now
we can just consider the cases where the approximation appears
to be zero -- we try to prove it via minimal_polynomial.

removed
ns = nsimplify(diff)
if diff.is_number and (not ns or ns == diff):

The thought was that if it nsimplifies to 0 that's a sure sign
to try the following to prove it; or if it changed but wasn't
zero that might be a sign that it's not going to be easy to
prove. But tests seem to be working without that logic.


## Expr.equals#if:diff.is_number/assign:surds {lead}
try to prove via self-consistency

## Expr.equals#if:diff.is_number/call:surds.sort {lead}
it seems to work better to try big ones first

## Expr.equals#if:diff.is_number/for:s in surds/try/assign:sol {lead}
simplify is False here -- this expression has already
been identified as being hard to identify as zero;
we will handle the checking ourselves using nsimplify
to see if we are in the right ballpark or not and if so
*then* the simplification will be attempted.

## Expr.equals#if:diff.is_number/for:s in surds/try/if:sol/if:s in sol/return {lead}
the self-consistent result is present

## Expr.equals#if:diff.is_number/for:s in surds/try/if:sol/if:all(si.is_Integer for si in sol)/return {lead}
perfect powers are removed at instantiation
so surd s cannot be an integer

## Expr.equals#if:diff.is_number/for:s in surds/try/if:sol/if:all(i.is_algebraic is False for i in sol)/return {lead}
a surd is algebraic

## Expr.equals#if:diff.is_number/for:s in surds/try/if:sol/if:any(si in surds for si in sol)/return {lead}
it wasn't equal to s but it is in surds
and different surds are not equal

## Expr.equals#if:diff.is_number/if:True {lead}
try to prove with minimal_polynomial but know when
*not* to use this or else it can take a long time. e.g. issue 8354

## Expr.equals#if:diff.is_number/if:True {trail}
change True to condition that assures non-hang

## Expr.equals#if:constant not in (True, None) and constant != 0 {lead}
diff has not simplified to zero; constant is either None, True
or the number with significance (is_comparable) that was randomly
calculated twice as the same value.

## Expr._eval_is_extended_positive_negative#if:self.is_number/try {lead}
check to see that we can get a value

## Expr._eval_is_extended_positive_negative#if:self.is_number/try/except:ValueError {lead}
XXX: This shouldn't be caught here
Catches ValueError: hypsum() failed to converge to the requested
34 bits of accuracy

## Expr._eval_is_extended_positive_negative#if:self.is_number/if:getattr(n2, '_prec', 1) == 1 {trail}
no significance

## Expr._eval_interval {doc}

        Returns evaluation over an interval.  For most functions this is:

        self.subs(x, b) - self.subs(x, a),

        possibly using limit() if NaN is returned from subs, or if
        singularities are found between a and b.

        If b or a is None, it only evaluates -self.subs(x, a) or self.subs(b, x),
        respectively.

        

## Expr._eval_interval#if:a.is_comparable and b.is_comparable/assign:singularities {lead}
check the singularities of self within the interval
if singularities is a ConditionSet (not iterable), catch the exception and pass

## Expr._eval_interval#if:a.is_comparable and b.is_comparable/try/for:s in singularities/if:value is S.NaN/break {lead}
no need to keep adding, it will stay NaN

## Expr._eval_power#return {lead}
subclass to compute self**other for cases when
other is not NaN, 0, or 1

## Expr.conjugate {doc}
Returns the complex conjugate of 'self'.

## Expr._parse_order {doc}
Parse and configure the ordering of terms. 

## Expr.as_ordered_factors {doc}
Return list of ordered factors (if Mul) else [self].

## Expr.as_poly#try/except:(PolynomialError, GeneratorsNeeded)/return {lead}
PolynomialError is caught for e.g. exp(x).as_poly(x)
GeneratorsNeeded is caught for e.g. S(2).as_poly()

## Expr.as_ordered_terms#if:order is None and self.is_Add/assign:key {lead}
Spot the special case of Add(Number, Mul(Number, expr)) with the
first number positive and the second number negative

## Expr.as_terms {doc}
Transform an expression to a list of terms. 

## Expr.removeO {doc}
Removes the additive O(..) symbol if there is one

## Expr.getO {doc}
Returns the additive O(..) symbol if there is one, else None.

## Expr.getn#if:o is None/elif:o.is_Order/if:o.is_Mul {trail}
x**n*log(x)**n or x**n/log(x)**n

## Expr.count_ops {doc}
wrapper for count_ops that returns the operation count.

## Expr.coeff#assign:x~2 {lead}
continue with the full method, looking for this power of x:

## Expr.coeff.find {doc}
 Find where list sub appears in list l. When ``first`` is True
            the first occurrence from the left is returned, else the last
            occurrence is returned. Return None if sub is not in l.

            Examples
            ========

            >> l = range(5)*2
            >> find(l, [2, 3])
            2
            >> find(l, [2, 3], first=0)
            7
            >> find(l, [2, 4])
            None

            

## Expr.coeff#if:_first and self.is_Add and not self_c and not x_c/assign:xargs {lead}
get the part that depends on x exactly

## Expr.coeff#for:a in args {lead}
find the parts that pass the commutative terms

## Expr.coeff#if:one_c/else {trail}
both nc

## Expr.coeff#if:one_c/else/if:not co {lead}
now check the non-comm parts

## Expr.coeff#if:one_c/else/assign:hit {lead}
look for single match

## Expr.as_independent#assign:sym {lead}
sift out deps into symbolic and other and ignore
all symbols but those that are in the free symbols

## Expr.as_independent#for:d in deps/if:isinstance(d, Symbol) {trail}
Symbol.is_Symbol is True

## Expr.as_independent.has {doc}
return the standard has() if there are no literal symbols, else
            check to see that symbol-deps are in the free symbols.

## Expr.as_independent#if:func is Add {trail}
all terms were treated as commutative

## Expr.as_independent#if:func is Add/else {trail}
handle noncommutative by stopping at first dependent term

## Expr.as_powers_dict {doc}
Return self as a dictionary of factors with each factor being
        treated as a power. The keys are the bases of the factors and the
        values, the corresponding exponents. The resulting dictionary should
        be used with caution if the expression is a Mul and contains non-
        commutative factors since the order that they appeared will be lost in
        the dictionary.

        See Also
        ========
        as_ordered_factors: An alternative for noncommutative applications,
                            returning an ordered list of factors.
        args_cnc: Similar to as_ordered_factors, but guarantees separation
                  of commutative and noncommutative factors.
        

## Expr.as_base_exp#return {lead}
a -> b ** e

## Expr.as_numer_denom {doc}
 expression -> a/b -> a, b

        This is just a stub that should be defined by
        an object's class methods to get anything else.

        See Also
        ========

        normal: return ``a/b`` instead of ``(a, b)``

        

## Expr.normal {doc}
 expression -> a/b

        See Also
        ========

        as_numer_denom: return ``(a, b)`` instead of ``a/b``

        

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/if:c.is_Number and c is not S.NegativeOne {lead}
assert cs >= 1

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/if:c.is_Number and c is not S.NegativeOne/if:cs is not S.One {lead}
assert c != 1 (handled at top)

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/if:c.is_Number and c is not S.NegativeOne/if:cs is not S.One/if:xc is not None/return {trail}
rely on 2-arg Mul to restore Add

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/if:c.is_Number and c is not S.NegativeOne/return {trail}
|c| != 1 can only be extracted from cs

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/assign:newargs {lead}
check args of ps

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/for:arg in ps.args/if:newarg is None/return {trail}
all or nothing

## Expr.extract_multiplicatively#if:self.is_Number/elif:self.is_Add/if:cs is not S.One/return {lead}
args may be in different order

## Expr.extract_additively#if:self.is_Number/if:co > 0 and diff > 0 and diff < co or co < 0 and diff < 0 and diff > co {lead}
XXX should we match types? i.e should 3 - .1 succeed?

## Expr.extract_additively#if:c.is_Add and c.args[0].is_Number {lead}
handle the args[0].is_Number case separately
since we will have trouble looking for the coeff of
a number.

## Expr.extract_additively#if:c.is_Add and c.args[0].is_Number/assign:co {lead}
whole term as a term factor

## Expr.extract_additively#if:c.is_Add and c.args[0].is_Number/assign:h, t {lead}
term-wise

## Expr.extract_additively#assign:co {lead}
whole term as a term factor

## Expr.extract_additively#assign:coeffs {lead}
term-wise

## Expr.extract_branch_factor#assign:branchfact {lead}
round down to nearest multiple of 2

## Expr._eval_is_polynomial#if:not self.has_free(*syms)/return {lead}
constant polynomial

## Expr._eval_is_polynomial#if:not self.has_free(*syms) {post}
subclasses should return True or False

## Expr._eval_is_rational_function#if:not self.has_free(*syms) {post}
subclasses should return True or False

## Expr._eval_is_meromorphic#if:not self.has_free(x) {post}
subclasses should return True or False

## Expr._eval_is_algebraic_expr#if:not self.has_free(*syms) {post}
subclasses should return True or False

## Expr.series {lead}
\##################################################################################
\#################### SERIES, LEADING TERM, LIMIT, ORDER METHODS ##################
\##################################################################################

## Expr.series#if:x0 or dir == '-' {lead}
use rep to shift origin to x0 and change sign (if dir is negative)
and undo the process with rep2

## Expr.series#if:x0 or dir == '-'/if:n is None {trail}
lseries...

## Expr.series#if:x.is_positive is x.is_negative is None or x.is_Symbol is not True {lead}
from here on it's x0=0 and dir='+' handling

## Expr.series#if:x.is_positive is x.is_negative is None or x.is_Symbol is not True/assign:xpos {lead}
replace x with an x that has a positive assumption

## Expr.series#if:n is not None {trail}
nseries handling

## Expr.series#if:n is not None/if:o/assign:ngot {lead}
make sure the requested order is returned

## Expr.series#if:n is not None/if:o/if:ngot > n/if:n != 0 {lead}
leave o in its current form (e.g. with x*log(x)) so
it eats terms properly, then replace it below

## Expr.series#if:n is not None/if:o/if:ngot > n/elif:ngot < n/import:sympy.functions.elementary.integers {lead}
increase the requested number of terms to get the desired
number keep increasing (up to 9) until the received order
is different than the original order and then predict how
many additional terms are needed

## Expr.series#if:n is not None/if:o/elif:s1.has(Order)/return {lead}
asymptotic expansion

## Expr.series#if:n is not None/else {trail}
lseries handling

## Expr.series.yield_lseries {doc}
Return terms of lseries one at a time.

## Expr.series.yield_lseries#for:si in s/assign:yielded {lead}
yield terms 1 at a time if possible
by increasing order until all the
terms have been returned

## Expr.aseries#import:sympy.functions.elementary.exponential {lead}
We move one level up by replacing `x` by `exp(x)`, and then
computing the asymptotic series for f(exp(x)). Then asymptotic series
can be obtained by moving one-step back, by replacing x by ln(x).

## Expr.aseries#assign:func, logw {lead}
f is rewritten in terms of omega

## Expr.aseries#if:hir {lead}
Hierarchical series

## Expr.aseries#for:t in terms {lead}
Then we recursively expand these coefficients one by one into
their asymptotic series in terms of their most rapidly varying subexpressions.

## Expr.aseries#for:t in terms/if:coeff.has(x)/assign:snew {lead}
Recursive step

## Expr.taylor_term {doc}
General method for the taylor term.

        This method is slow, because it differentiates n-times. Subclasses can
        redefine it to make it faster by using the "previous_terms".
        

## Expr.lseries {doc}

        Wrapper for series yielding an iterator of the terms of the series.

        Note: an infinite series will yield an infinite iterator. The following,
        for exaxmple, will never terminate. It will just keep printing terms
        of the sin(x) series::

          for term in sin(x).lseries(x):
              print term

        The advantage of lseries() over nseries() is that many times you are
        just interested in the next term in the series (i.e. the first term for
        example), but you do not know how many you should ask for in nseries()
        using the "n" parameter.

        See also nseries().
        

## Expr._eval_lseries#assign:n {lead}
default implementation of lseries is using nseries(), and adaptively
increasing the "n". As you can see, it is not very efficient, because
we are calculating the series over and over again. Subclasses should
override this method and implement much more efficient yielding of
terms.

## Expr.nseries#if:x is None or x0 or dir != '+' {trail}
{see XPOS above} or (x.is_positive == x.is_negative == None):

## Expr._eval_nseries {doc}

        Return terms of series for self up to O(x**n) at x=0
        from the positive direction.

        This is a method that should be overridden in subclasses. Users should
        never call this method directly (use .nseries() instead), so you do not
        have to write docstrings for _eval_nseries().
        

## Expr.limit {doc}
 Compute limit x->xlim.
        

## Expr.compute_leading_term {doc}

        as_leading_term is only allowed for results of .series()
        This is a wrapper to compute a series first.
        

## Expr.as_coeff_exponent {doc}
 ``c*x**e -> c,e`` where x can be any symbolic expression.
        

## Expr.as_coeff_Mul {doc}
Efficiently extract the coefficient of a product. 

## Expr.as_coeff_Add {doc}
Efficiently extract the coefficient of a summation. 

## Expr.fps {doc}

        Compute formal power power series of self.

        See the docstring of the :func:`fps` function in sympy.series.formal for
        more information.
        

## Expr.fourier_series {doc}
Compute fourier sine/cosine series of self.

        See the docstring of the :func:`fourier_series` in sympy.series.fourier
        for more information.
        

## Expr.diff {lead}
\##################################################################################
\#################### DERIVATIVE, INTEGRAL, FUNCTIONAL METHODS ####################
\##################################################################################

## Expr._eval_expand_complex {lead~1}
\##########################################################################
\##################### EXPRESSION EXPANSION METHODS #######################
\##########################################################################

## Expr._eval_expand_complex {lead~2}
Relevant subclasses should override _eval_expand_hint() methods.  See
the docstring of expand() for more info.

## Expr._expand_hint {doc}

        Helper for ``expand()``.  Recursively calls ``expr._eval_expand_hint()``.

        Returns ``(expr, hit)``, where expr is the (possibly) expanded
        ``expr`` and ``hit`` is ``True`` if ``expr`` was truly expanded and
        ``False`` otherwise.
        

## Expr._expand_hint#if:deep and getattr(expr, 'args', ()) and not expr.is_Atom {lead}
XXX: Hack to support non-Basic args
             |
             V

## Expr.expand {doc}

        Expand an expression using hints.

        See the docstring of the expand() function in sympy.core.function for
        more information.

        

## Expr.expand._expand_hint_key {lead~1}
Although the hints are sorted here, an earlier hint may get applied
at a given node in the expression tree before another because of how
the hints are applied.  e.g. expand(log(x*(y + z))) -> log(x*y +
x*z) because while applying log at the top level, log and mul are
applied at the deeper level in the tree so that when the log at the
upper level gets applied, the mul has already been applied at the
lower level.

## Expr.expand._expand_hint_key {lead~2}
Additionally, because hints are only applied once, the expression
may not be expanded all the way.   For example, if mul is applied
before multinomial, x*(x + 1)**2 won't be expanded all the way.  For
now, we just use a special case to make multinomial run before mul,
so that at least polynomials will be expanded all the way.  In the
future, smarter heuristics should be applied.
TODO: Smarter heuristics

## Expr.expand._expand_hint_key {doc}
Make multinomial come before mul

## Expr.integrate {lead}
\##########################################################################
\################## GLOBAL ACTION VERB WRAPPER METHODS ####################
\##########################################################################

## Expr.integrate {doc}
See the integrate function in sympy.integrals

## Expr.nsimplify {doc}
See the nsimplify function in sympy.simplify

## Expr.separate {doc}
See the separate function in sympy.simplify

## Expr.collect {doc}
See the collect function in sympy.simplify

## Expr.together {doc}
See the together function in sympy.polys

## Expr.apart {doc}
See the apart function in sympy.polys

## Expr.ratsimp {doc}
See the ratsimp function in sympy.simplify

## Expr.trigsimp {doc}
See the trigsimp function in sympy.simplify

## Expr.radsimp {doc}
See the radsimp function in sympy.simplify

## Expr.powsimp {doc}
See the powsimp function in sympy.simplify

## Expr.combsimp {doc}
See the combsimp function in sympy.simplify

## Expr.gammasimp {doc}
See the gammasimp function in sympy.simplify

## Expr.factor {doc}
See the factor() function in sympy.polys.polytools

## Expr.cancel {doc}
See the cancel function in sympy.polys

## Expr.invert {doc}
Return the multiplicative inverse of ``self`` mod ``g``
        where ``self`` (and ``g``) may be symbolic expressions).

        See Also
        ========
        sympy.core.numbers.mod_inverse, sympy.polys.polytools.invert
        

## Expr.round#assign:digits_to_decimal/arg:x {trail}
_mag(12) = 2, _mag(.012) = -1

## Expr.round#if:dps is None/assign:dps {lead}
assume everything is exact so use the Python
float default or whatever was requested

## Expr.round#assign:shift {lead}
this will shift all digits to right of decimal
and give us dps to work with as an int

## Expr.round#assign:extra {trail}
how far we look past known digits

## Expr.round#assign:xf {lead}
NOTE
mpmath will calculate the binary representation to
an arbitrary number of digits but we must base our
answer on a finite number of those digits, e.g.
.575 2589569785738035/2**52 in binary.
mpmath shows us that the first 18 digits are
    >>> Float(.575).n(18)
    0.574999999999999956
The default precision is 15 digits and if we ask
for 15 we get
    >>> Float(.575).n(15)
    0.575000000000000
mpmath handles rounding at the 15th digit. But we
need to be careful since the user might be asking
for rounding at the last digit and our semantics
are to round toward the even final digit when there
is a tie. So the extra digit will be used to make
that decision. In this case, the value is the same
to 15 digits:
    >>> Float(.575).n(16)
    0.5750000000000000
Now converting this to the 15 known digits gives
    575000000000000.0
which rounds to integer
   5750000000000000
And now we can round to the desired digt, e.g. at
the second from the left and we get
   5800000000000000
and rescaling that gives
   0.58
as the final result.
If the value is made slightly less than 0.575 we might
still obtain the same value:
   >>> Float(.575-1e-16).n(16)*10**15
   574999999999999.8
What 15 digits best represents the known digits (which are
to the left of the decimal? 5750000000000000, the same as
before. The only way we will round down (in this case) is
if we declared that we had more than 15 digits of precision.
For example, if we use 16 digits of precision, the integer
we deal with is
   >>> Float(.575-1e-16).n(17)*10**16
   5749999999999998.4
and this now rounds to 5749999999999998 and (if we round to
the 2nd digit from the left) we get 5700000000000000.


## Expr.round#assign:sign {lead}
use the last digit to select the value of xi
nearest to x before rounding at the desired digit

## Expr.round#if:dif2 > .5/assign:xi {trail}
round away from 0

## Expr.round#if:dif2 > .5/elif:dif2 == .5/assign:xi {trail}
round toward even

## Expr.round#assign:ip {lead}
shift p to the new position

## Expr.round#assign:xr {lead}
let Python handle the int rounding then rescale

## Expr.round#assign:rv {lead}
restore scale

## Expr.round#if:rv.is_Integer {lead}
return Float or Integer

## Expr.round#if:rv.is_Integer/if:n is None {trail}
the single-arg case

## Expr.round#if:rv.is_Integer/return {lead}
use str or else it won't be a float

## Expr.round#if:rv.is_Integer/return/arg:str(rv)/arg:rv {trail}
keep same precision

## AtomicExpr {doc}

    A parent class for object which are both atoms and Exprs.

    For example: Symbol, Number, Rational, Integer, ...
    But not: Add, Mul, Pow, ...
    

## _mag#if:(xpos/10**mag_first_dig) >= 1 {lead}
check that we aren't off by 1
