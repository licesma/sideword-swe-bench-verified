---
style: plain
---

## CommutativePredicate {doc}

    Commutative predicate.

    Explanation
    ===========

    ``ask(Q.commutative(x))`` is true iff ``x`` commutes with any other
    object with respect to multiplication operation.

    

## CommutativePredicate.name {lead}
TODO: Add examples

## IsTruePredicate.__call__#if:isinstance(arg, AppliedPredicate) {lead}
No need to wrap another predicate

## IsTruePredicate.__call__#if:getattr(arg, "is_Relational", False) {lead}
Convert relational predicates instead of wrapping them
