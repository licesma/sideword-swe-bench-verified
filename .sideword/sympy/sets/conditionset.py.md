---
style: plain
---

## ConditionSet.__new__#if:isinstance(sym, (Tuple, tuple)) {lead}
nonlinsolve uses ConditionSet to return an unsolved system
of equations (see _return_conditionset in solveset) so until
that is changed we do minimal checking of the args

## ConditionSet.__new__#if:isinstance(sym, (Tuple, tuple)) {trail}
unsolved eqns syntax

## ConditionSet.__new__#if:isinstance(base_set, cls)/if:sym == s/else/assign:dum {lead}
user will have to use cls.sym to get symbol

## ConditionSet._eval_subs#if:not isinstance(self.sym, Expr)/return {lead}
Don't do anything with the equation set syntax;
that should go away, eventually.

## ConditionSet._eval_subs#if:old == sym/assign:base {lead}
we try to be as lenient as possible to allow
the dummy symbol to be changed

## ConditionSet._eval_subs#if:old == sym/if:isinstance(new, Symbol)/if:new.assumptions0 == old.assumptions0 or len(new.assumptions0) == 1 and old.is_commutative == new.is_commutative {lead}
if the assumptions don't match, the cond
might evaluate or change

## ConditionSet._eval_subs#if:old == sym/if:isinstance(new, Symbol)/if:new.assumptions0 == old.assumptions0 or len(new.assumptions0) == 1 and old.is_commutative == new.is_commutative/if:base != self.base_set/return {lead}
it will be aggravating to have the dummy
symbol change if you are trying to target
the base set so if the base set is changed
leave the dummy symbol alone -- a second
subs will be needed to change the dummy

## ConditionSet._eval_subs#if:old == sym/return {lead}
don't target cond: it is there to tell how
the base set should be filtered and if new is not in
the base set then this substitution is ignored

## ConditionSet.dummy_eq#if:isinstance(self.sym, Symbol) != isinstance(other.sym, Symbol)/return {lead}
this test won't be necessary when unsolved equations
syntax is removed

## ConditionSet.dummy_eq#if:isinstance(self.sym, Symbol) and isinstance(other.sym, Symbol)/assign:o {lead}
this code will not need to be in an if-block when
the unsolved equations syntax is removed
