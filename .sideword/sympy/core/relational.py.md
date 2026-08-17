---
style: plain
---

## _canonical {lead}
Note, see issue 4986.  Ideally, we wouldn't want to subclass both Boolean
and Expr.

## _canonical#assign:reps {lead}
return a condition in which all relationals are canonical

## _canonical#return/arg:reps {post}
XXX: AttributeError was being caught here but it wasn't triggered by any of
the tests so I've removed it...

## Relational.__new__ {lead}
ValidRelationOperator - Defined below, because the necessary classes
  have not yet been defined

## Relational.__new__#if:cls is not Relational {lead}
If called by a subclass, do nothing special and pass on to Expr.

## Relational.__new__#try {lead}
If called directly with an operator, look up the subclass
corresponding to that operator and delegate to it

## Relational.__new__#try/if:isinstance(rv, (Eq, Ne)) {lead}
/// drop when Py2 is no longer supported
validate that Booleans are not being used in a relational
other than Eq/Ne;

## Relational.__new__#try/if:isinstance(rv, (Eq, Ne))/elif:isinstance(rv, Relational) {trail}
could it be otherwise?

## Relational.__new__#try/return {lead}
\\\

## Relational.lhs {doc}
The left-hand side of the relation.

## Relational.rhs {doc}
The right-hand side of the relation.

## Relational.negated#return {lead}
If there ever will be new Relational subclasses, the following line
will work until it is properly sorted out
return ops.get(self.func, lambda a, b, evaluate=False: ~(self.func(a,
     b, evaluate=evaluate)))(*self.args, evaluate=False)

## Relational.canonical#if:not isinstance(r.lhs, BooleanAtom) and r.lhs.could_extract_minus_sign() {lead}
Check if first value has negative sign

## Relational.canonical#if:not isinstance(r.lhs, BooleanAtom) and r.lhs.could_extract_minus_sign()/elif:not isinstance(r.rhs, BooleanAtom) and not r.rhs.is_number and r.rhs.could_extract_minus_sign()/assign:expr1, _ {lead}
Right hand side has a minus, but not lhs.
How does the expression with reversed signs behave?
This is so that expressions of the type Eq(x, -y) and Eq(-x, y)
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

## Relational._eval_as_set#import:sympy.solvers.inequalities {lead}
self is univariate and periodicity(self, x) in (0, None)

## Relational.binary_symbols#return {lead}
override where necessary

## Equality.__new__#if:evaluate/if:hasattr(lhs, '_eval_Eq') {lead}
If one expression has an _eval_Eq, return its results.

## Equality.__new__#if:evaluate/if:lhs == rhs {lead}
If expressions have the same structure, they must be equal.

## Equality.__new__#if:evaluate/if:lhs == rhs/return {trail}
e.g. True == True

## Equality.__new__#if:evaluate/if:lhs == rhs/elif:all(isinstance(i, BooleanAtom) for i in (rhs, lhs))/return {trail}
True != False

## Equality.__new__#if:evaluate/if:lhs == rhs/elif:not (lhs.is_Symbol or rhs.is_Symbol) and ( isinstance(lhs, Boolean) != isinstance(rhs, Boolean))/return {trail}
only Booleans can equal Booleans

## Equality.__new__#if:evaluate/assign:fin {lead}
check finiteness

## Equality.__new__#if:evaluate/if:None not in fin/if:L is False/if:lhs == -rhs {trail}
Eq(oo, -oo)

## Equality.__new__#if:evaluate/if:all(isinstance(i, Expr) for i in (lhs, rhs))/assign:dif {lead}
see if the difference evaluates

## Equality.__new__#if:evaluate/if:all(isinstance(i, Expr) for i in (lhs, rhs))/if:z is not None/if:z is False and dif.is_commutative {trail}
issue 10728

## Equality.__new__#if:evaluate/if:all(isinstance(i, Expr) for i in (lhs, rhs))/assign:n2 {lead}
evaluate numerically if possible

## Equality.__new__#if:evaluate/if:all(isinstance(i, Expr) for i in (lhs, rhs))/assign:n, d {lead}
see if the ratio evaluates

## Equality.__new__#if:evaluate/if:all(isinstance(i, Expr) for i in (lhs, rhs))/if:n.is_zero/elif:n.is_finite/if:d.is_infinite/elif:n.is_zero is False/if:rv is None/assign:l, r {lead}
if the condition that makes the denominator
infinite does not make the original expression
True then False can be returned

## Equality.__new__#if:evaluate/if:all(isinstance(i, Expr) for i in (lhs, rhs))/if:n.is_zero/elif:any(a.is_infinite for a in Add.make_args(n))/assign:rv {lead}
(inf or nan)/x != 0

## Equality._eval_rewrite_as_Add#if:evaluate/return {lead}
allow cancellation of args

## Equality._eval_rewrite_as_Add#if:evaluate is None/return {lead}
no cancellation, but canonical

## Equality._eval_rewrite_as_Add#return {lead}
no cancellation, not canonical

## Equality._eval_simplify#assign:e {lead}
standard simplify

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

    

## _Inequality.__new__#if:evaluate/assign:r {lead}
First we invoke the appropriate inequality method of `lhs`
(e.g., `lhs.__lt__`).  That method will try to reduce to
boolean or raise an exception.  It may keep calling
superclasses until it reaches `Expr` (e.g., `Expr.__lt__`).
In some cases, `Expr` will just invoke us again (if neither it
nor a subclass was able to reduce to boolean or raise an
exception).  In that case, it must call us with
`evaluate=False` to prevent infinite recursion.

## _Inequality.__new__#if:evaluate/if:r is not None {post}
Note: not sure r could be None, perhaps we never take this
path?  In principle, could use this to shortcut out if a
class realizes the inequality cannot be evaluated further.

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

    

## GreaterThan._eval_relation#return {lead}
We don't use the op symbol here: workaround issue #7951

## LessThan._eval_relation#return {lead}
We don't use the op symbol here: workaround issue #7951

## StrictGreaterThan._eval_relation#return {lead}
We don't use the op symbol here: workaround issue #7951

## StrictLessThan._eval_relation#return {lead}
We don't use the op symbol here: workaround issue #7951

## <module>#assign:Relational.ValidRelationOperator {lead}
A class-specific (not object-specific) data item used for a minor speedup.
It is defined here, rather than directly in the class, because the classes
that it references have not been defined until now (e.g. StrictLessThan).
