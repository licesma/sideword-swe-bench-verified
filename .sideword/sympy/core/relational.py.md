---
style: plain
---

## _canonical {lead}
Note, see issue 4986.  Ideally, we wouldn't want to subclass both Boolean
and Expr.
from .. import Expr

## _canonical#assign:reps {lead}
return a condition in which all relationals are canonical

## _canonical#return/arg:reps {post}
XXX: AttributeError was being caught here but it wasn't triggered by any of
the tests so I've removed it...

## _canonical_coeff#assign:rel {lead}
return -2*x + 1 < 0 as x > 1/2
XXX make this part of Relational.canonical?

## _canonical_coeff#if:not rel.is_Relational or rel.rhs.is_Boolean/return {trail}
Eq(x, True)

## Relational.__new__ {lead}
ValidRelationOperator - Defined below, because the necessary classes
  have not yet been defined

## Relational.__new__#if:cls is not Relational {lead}
If called by a subclass, do nothing special and pass on to Basic.

## Relational.__new__#assign:cls {lead}
XXX: Why do this? There should be a separate function to make a
particular subclass of Relational from a string.

If called directly with an operator, look up the subclass
corresponding to that operator and delegate to it

## Relational.__new__#if:not issubclass(cls, (Eq, Ne))/if:any(map(_nontrivBool, (lhs, rhs))) {lead}
validate that Booleans are not being used in a relational
other than Eq/Ne;
Note: Symbol is a subclass of Boolean but is considered
acceptable here.

## Relational.lhs {doc}
The left-hand side of the relation.

## Relational.rhs {doc}
The right-hand side of the relation.

## Relational.negated#return {lead}
If there ever will be new Relational subclasses, the following line
will work until it is properly sorted out
return ops.get(self.func, lambda a, b, evaluate=False: ~(self.func(a,
     b, evaluate=evaluate)))(*self.args, evaluate=False)

## Relational.canonical#if:LHS_CEMS and LHS_CEMS() {lead}
Check if first value has negative sign

## Relational.canonical#if:LHS_CEMS and LHS_CEMS()/elif:not r.rhs.is_number and RHS_CEMS and RHS_CEMS()/assign:expr1, _ {lead}
Right hand side has a minus, but not lhs.
How does the expression with reversed signs behave?
This is so that expressions of the type
Eq(x, -y) and Eq(-x, y)
have the same canonical representation

## Relational.equals {doc}
Return True if the sides of the relationship are mathematically
        identical and the type of relationship is the same.
        If failing_expression is True, return the expression whose truth value
        was unknown.

## Relational._eval_simplify#if:r.is_Relational/assign:v {lead}
replace dif with a valid Number that will
allow a definitive comparison with 0

## Relational._eval_simplify#if:r.is_Relational/if:dif.is_comparable/elif:dif.equals(0) {trail}
XXX this is expensive

## Relational._eval_simplify#if:r.is_Relational/assign:free {lead}
If there is only one symbol in the expression,
try to write it on a simplified form

## Relational._eval_simplify#if:r.is_Relational/if:len(free) == 1/try/if:m.is_zero is False/if:m.is_negative/assign:r {lead}
Dividing with a negative number, so change order of arguments
canonical will put the symbol back on the lhs later

## Relational._eval_simplify#if:r.is_Relational/if:len(free) == 1/try/except:ValueError/import:sympy.polys.polyerrors {lead}
maybe not a linear function, try polynomial

## Relational._eval_simplify#if:r.is_Relational/if:len(free) == 1/elif:len(free) >= 2/try/if:scale.is_zero is False/if:constant != 0/assign:newexpr {lead}
lhs: expression, rhs: constant

## Relational._eval_simplify#if:r.is_Relational/if:len(free) == 1/elif:len(free) >= 2/try/if:scale.is_zero is False/if:constant != 0/else/assign:lhsterm {lead}
keep first term on lhs

## Relational._eval_simplify#assign:r~3 {lead}
Did we get a simplified result?

## Relational._eval_as_set#import:sympy.solvers.inequalities {lead}
self is univariate and periodicity(self, x) in (0, None)

## Relational._eval_as_set#try/except:NotImplementedError/assign:xset {lead}
solve_univariate_inequality raises NotImplementedError for
unsolvable equations/inequalities.

## Relational.binary_symbols#return {lead}
override where necessary

## Equality._eval_rewrite_as_Add#if:evaluate/return {lead}
allow cancellation of args

## Equality._eval_rewrite_as_Add#if:evaluate is None/return {lead}
no cancellation, but canonical

## Equality._eval_rewrite_as_Add#return {lead}
no cancellation, not canonical

## Equality._eval_simplify#assign:e {lead}
standard simplify

## Equality.integrate {doc}
See the integrate function in sympy.integrals

## Unequality._eval_simplify#assign:eq {lead}
simplify as an equality

## Unequality._eval_simplify#if:isinstance(eq, Equality)/return {lead}
send back Ne with the new args

## Unequality._eval_simplify#return {trail}
result of Ne is the negated Eq

## _Inequality {doc}
Internal base class for all *Than types.

    Each subclass must implement _eval_relation to provide the method for
    comparing two real numbers.

    

## _Inequality.__new__#if:evaluate/return {lead}
First we invoke the appropriate inequality method of `lhs`
(e.g., `lhs.__lt__`).  That method will try to reduce to
boolean or raise an exception.  It may keep calling
superclasses until it reaches `Expr` (e.g., `Expr.__lt__`).
In some cases, `Expr` will just invoke us again (if neither it
nor a subclass was able to reduce to boolean or raise an
exception).  In that case, it must call us with
`evaluate=False` to prevent infinite recursion.

## _Inequality.__new__#return {lead}
make a "non-evaluated" Expr for the inequality

## _Greater {doc}
Not intended for general use

    _Greater is only used so that GreaterThan and StrictGreaterThan may
    subclass it for the .gts and .lts properties.

    

## _Less {doc}
Not intended for general use.

    _Less is only used so that LessThan and StrictLessThan may subclass it for
    the .gts and .lts properties.

    

## <module>#assign:Relational.ValidRelationOperator {lead}
A class-specific (not object-specific) data item used for a minor speedup.
It is defined here, rather than directly in the class, because the classes
that it references have not been defined until now (e.g. StrictLessThan).

## _n2 {doc}
Return (a - b).evalf(2) if a and b are comparable, else None.
    This should only be used when a and b are already sympified.
    

## _n2#if:a.is_comparable and b.is_comparable {lead}
/!\ it is very important (see issue 8245) not to
use a re-evaluated number in the calculation of dif

## is_lt {doc}
Fuzzy bool for lhs is strictly less than rhs.

    See the docstring for :func:`~.is_ge` for more.
    

## is_gt {doc}
Fuzzy bool for lhs is strictly greater than rhs.

    See the docstring for :func:`~.is_ge` for more.
    

## is_le {doc}
Fuzzy bool for lhs is less than or equal to rhs.

    See the docstring for :func:`~.is_ge` for more.
    

## is_ge#if:retval is not None/else/if:n2 is not None/if:n2 in (S.Infinity, S.NegativeInfinity) {lead}
use float comparison for infinity.
otherwise get stuck in infinite recursion

## is_neq {doc}
Fuzzy bool for lhs does not equal rhs.

    See the docstring for :func:`~.is_eq` for more.
    

## is_eq#for:side1, side2 in (lhs, rhs), (rhs, lhs) {lead}
here, _eval_Eq is only called for backwards compatibility
new code should use is_eq with multiple dispatch as
outlined in the docstring

## is_eq#if:lhs == rhs {lead}
retval is still None, so go through the equality logic
If expressions have the same structure, they must be equal.

## is_eq#if:lhs == rhs/return {trail}
e.g. True == True

## is_eq#if:lhs == rhs/elif:all(isinstance(i, BooleanAtom) for i in (rhs, lhs))/return {trail}
True != False

## is_eq#if:lhs == rhs/elif:not (lhs.is_Symbol or rhs.is_Symbol) and ( isinstance(lhs, Boolean) != isinstance(rhs, Boolean))/return {trail}
only Booleans can equal Booleans

## is_eq#if:_lhs.is_infinite or _rhs.is_infinite/assign:I {lead}
Try to split real/imaginary parts and equate them

## is_eq#if:_lhs.is_infinite or _rhs.is_infinite/assign:arglhs {lead}
Compare e.g. zoo with 1+I*oo by comparing args

## is_eq#if:_lhs.is_infinite or _rhs.is_infinite/if:not (arglhs == S.NaN and argrhs == S.NaN) {lead}
Guard against Eq(nan, nan) -> False

## is_eq#if:all(isinstance(i, Expr) for i in (lhs, rhs))/assign:dif {lead}
see if the difference evaluates

## is_eq#if:all(isinstance(i, Expr) for i in (lhs, rhs))/if:z is not None/if:z is False and _dif.is_commutative {trail}
issue 10728

## is_eq#if:all(isinstance(i, Expr) for i in (lhs, rhs))/assign:n, d {lead}
see if the ratio evaluates

## is_eq#if:all(isinstance(i, Expr) for i in (lhs, rhs))/if:_n.is_zero/elif:_n.is_finite/if:_d.is_infinite/elif:_n.is_zero is False/if:rv is None/import:sympy.simplify.simplify {lead}
if the condition that makes the denominator
infinite does not make the original expression
True then False can be returned

## is_eq#if:all(isinstance(i, Expr) for i in (lhs, rhs))/if:_n.is_zero/elif:any(is_infinite(a, assumptions) for a in Add.make_args(n))/assign:rv {lead}
(inf or nan)/x != 0
