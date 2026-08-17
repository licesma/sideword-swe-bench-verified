---
style: plain
---

## _args_sortkey {lead}
Key for sorting commutative args in canonical order

## _could_extract_minus_sign#assign:negative_args {lead}
assume expr is Add-like
We choose the one with less arguments with minus signs

## _could_extract_minus_sign#return {lead}
choose based on .sort_key() to prefer
x - 1 instead of 1 - x and
3 - sqrt(2) instead of -3 + sqrt(2)

## _addsort#call:args.sort {lead}
in-place sorting of args

## _unevaluated_Add#while:args/if:a.is_Add/call:args.extend {lead}
this will keep nesting from building up
so that x + (x + 1) -> x + x + 1 (3 args)

## Add.flatten {doc}

        Takes the sequence "seq" of nested Adds and returns a flatten list.

        Returns: (commutative_part, noncommutative_part, order_symbols)

        Applies associativity, all terms are commutable with respect to
        addition.

        NB: the removal of 0 is already handled by AssocOp.__new__

        See also
        ========

        sympy.core.mul.Mul.flatten

        

## Add.flatten#assign:terms {trail}
term -> coeff

## Add.flatten#assign:terms {post}
e.g. x**2 -> 5   for ... + 5*x**2 + ...

## Add.flatten#assign:coeff {trail}
coefficient (Number or zoo) to always be in slot 0

## Add.flatten#assign:coeff {post}
e.g. 3 + ...

## Add.flatten#for:o in seq/if:o.is_Order {lead}
O(x)

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Number {lead}
3 or NaN

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Number/if:(o is S.NaN or coeff is S.ComplexInfinity and o.is_finite is False) and not extra/return {lead}
we know for sure the result will be nan

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Number/if:coeff.is_Number or isinstance(coeff, AccumBounds)/if:coeff is S.NaN and not extra/return {lead}
we know for sure the result will be nan

## Add.flatten#for:o in seq/if:o.is_Order/elif:isinstance(o, MatrixExpr)/call:extra.append {lead}
can't add 0 to Matrix so make sure coeff is not 0

## Add.flatten#for:o in seq/if:o.is_Order/elif:o is S.ComplexInfinity/if:coeff.is_finite is False and not extra/return {lead}
we know for sure the result will be nan

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Add {lead}
Add([...])

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Add/call:seq.extend {lead}
NB: here we assume Add is always commutative

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Add/call:seq.extend/arg:o.args {trail}
TODO zerocopy?

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Mul {lead}
Mul([...])

## Add.flatten#for:o in seq/if:o.is_Order/elif:o.is_Pow {lead}
check for unevaluated Pow, e.g. 2**3 or 2**(-1/2)

## Add.flatten#for:o in seq/if:o.is_Order/else/assign:c {lead}
everything else

## Add.flatten#for:o in seq/if:s in terms {lead}
now we have:
o = c*s, where

c is a Number
s is an expression with number factor extracted
let's collect terms with the same s, so e.g.
2*x**2 + 3*x**2  ->  5*x**2

## Add.flatten#for:o in seq/if:s in terms/if:terms[s] is S.NaN and not extra/return {lead}
we know for sure the result will be nan

## Add.flatten#assign:newseq {lead}
now let's construct new args:
[2*x**2, x**3, 7*x**4, pi, ...]

## Add.flatten#for:s, c in terms.items()/if:c.is_zero {lead}
0*s

## Add.flatten#for:s, c in terms.items()/if:c.is_zero/elif:c is S.One {lead}
1*s

## Add.flatten#for:s, c in terms.items()/if:c.is_zero/else {lead}
c*s

## Add.flatten#for:s, c in terms.items()/if:c.is_zero/else/if:s.is_Mul/assign:cs {lead}
Mul, already keeps its arguments in perfect order.
so we can simply put c in slot0 and go the fast way.

## Add.flatten#for:s, c in terms.items()/if:c.is_zero/else/if:s.is_Mul/elif:s.is_Add/call:newseq.append {lead}
we just re-create the unevaluated Mul

## Add.flatten#for:s, c in terms.items()/if:c.is_zero/else/if:s.is_Mul/else/call:newseq.append {lead}
alternatively we have to call all Mul's machinery (slow)

## Add.flatten#if:coeff is S.Infinity {lead}
oo, -oo

## Add.flatten#if:coeff is S.ComplexInfinity/assign:newseq {lead}
zoo might be
  infinite_real + finite_im
  finite_real + infinite_im
  infinite_real + infinite_im
addition of a finite real or imaginary number won't be able to
change the zoo nature; adding an infinite qualtity would result
in a NaN condition if it had sign opposite of the infinite
portion of zoo, e.g., infinite_real - infinite_real.

## Add.flatten#if:order_factors {lead}
process O(x)

## Add.flatten#if:order_factors/for:t in newseq/for:o in order_factors/if:o.contains(t) {lead}
x + O(x) -> O(x)

## Add.flatten#if:order_factors/for:t in newseq/if:t is not None {lead}
x + O(x**2) -> x + O(x**2)

## Add.flatten#if:order_factors/for:o in order_factors {lead}
1 + O(1) -> O(1)

## Add.flatten#call:_addsort {lead}
order args canonically

## Add.flatten#if:coeff is not S.Zero {lead}
current code expects coeff to be first

## Add.flatten#if:noncommutative {lead}
we are done

## Add.class_key {doc}
Nice order of classes

## Add.kind#if:len(kinds) != 1/assign:result {lead}
Since addition is group operator, kind must be same.
We know that this is unexpected signature, so return this.

## Add.as_coeff_Add {doc}

        Efficiently extract the coefficient of a summation.
        

## Add._eval_power {lead}
Note, we intentionally do not implement Add.as_coeff_mul().  Rather, we
let Expr.as_coeff_mul() just always return (S.One, self) for an Add.  See
issue 5524.

## Add._eval_power#if:len(self.args) == 2 and any(_.is_infinite for _ in self.args)/if:e.is_zero is False and is_eq(e, S.One) is False/assign:a, b {lead}
looking for literal a + I*b

## Add._eval_power#if:e.is_Rational and self.is_number/if:ri/if:e.q == 2/if:D.is_Rational/assign:root {lead}
(r, i, D) is a Pythagorean triple

## Add._eval_power#if:e.is_Rational and self.is_number/if:ri/if:e.q == 2/if:D.is_Rational/return {lead}
principle value

## Add._eval_power#if:e.is_Rational and self.is_number/elif:e.is_Number and abs(e) != 1/assign:c, m {lead}
handle the Float case: (2.0 + 4*x)**e -> 4**e*(0.5 + x)**e

## Add._eval_power#if:e.is_Rational and self.is_number/elif:e.is_Number and abs(e) != 1/if:any(i.is_Float for i in c) {trail}
XXX should this always be done?

## Add._matches_simple#assign:coeff, terms {lead}
handle (w+3).matches('x+5') -> {w: x+2}

## Add._combine_inverse {doc}

        Returns lhs - rhs, but treats oo like a symbol so oo - oo
        returns 0, instead of a nan.
        

## Add.as_numer_denom#assign:content, expr {lead}
clear rational denominator

## Add.as_numer_denom#assign:nd {lead}
collect numerators and denominators of the terms

## Add.as_numer_denom#if:len(nd) == 1 {lead}
check for quick exit

## Add.as_numer_denom#for:d, n in nd.items() {lead}
sum up the terms having a common denominator

## Add.as_numer_denom#assign:denoms, numers {lead}
assemble single numerator and denominator

## Add._eval_is_real {lead}
assumption methods

## Add._eval_is_infinite#for:a in self.args/if:ainf is None/elif:ainf is True/if:sawinf is True {lead}
infinite+infinite might not be infinite

## Add._eval_is_zero#if:self.is_commutative is False/return {lead}
issue 10528: there is no way to know if a nc symbol
is zero or not

## Add._eval_subs#if:not old.is_Add/if:old is S.Infinity and -old in self.args/return {lead}
foo - oo is foo + (-oo) internally

## Add._eval_subs#if:coeff_self.is_Rational and coeff_old.is_Rational/if:terms_self == terms_old {trail}
(2 + a).subs( 3 + a, y) -> -1 + y

## Add._eval_subs#if:coeff_self.is_Rational and coeff_old.is_Rational/if:terms_self == -terms_old {trail}
(2 + a).subs(-3 - a, y) -> -1 - y

## Add._eval_subs#if:coeff_self.is_Rational and coeff_old.is_Rational or coeff_self == coeff_old/if:len(args_old) < len(args_self) {trail}
(a+b+c).subs(b+c,x) -> a+x

## Add._eval_subs#if:coeff_self.is_Rational and coeff_old.is_Rational or coeff_self == coeff_old/if:len(args_old) < len(args_self)/assign:args_old/arg:-terms_old {trail}
(a+b+c+d).subs(-b-c,x) -> a-x+d

## Add._eval_as_leading_term#if:any(isinstance(a, log) for a in self.args) {lead}
This expansion is the last part of expand_log. expand_log also calls
expand_mul with factor=True, which would be more expensive

## Add._eval_as_leading_term#if:is_zero is True/assign:n0 {lead}
simple leading term analysis gave us cancelled terms but we have to send
back a term, so compute the leading term (via series)

## Add.primitive#if:terms[0].is_Number or terms[0] is S.ComplexInfinity {lead}
we don't need a complete re-flattening since no new terms will join
so we just use the same sort as is used in Add.flatten. When the
coefficient changes, the ordering of terms may change, e.g.
    (3*x, 6*y) -> (2*y, x)

We do need to make sure that term[0] stays in position 0, however.


## Add.as_content_primitive#if:radical and prim.is_Add/assign:args {lead}
look for common radicals that can be removed

## Add.as_content_primitive#if:radical and prim.is_Add/for:m in args/else/for:r in rads {lead}
process rads
keep only those in common_q

## Add.as_content_primitive#if:radical and prim.is_Add/for:m in args/else/assign:G {lead}
find the gcd of bases for each q

## Add._mpc_ {doc}

        Convert self to an mpmath mpc if possible
        

## Add._mpc_#if:not imag_unit == S.ImaginaryUnit/raise:AttributeError {lead}
ValueError may seem more reasonable but since it's a @property,
we need to use AttributeError to keep from confusing things like
hasattr.
