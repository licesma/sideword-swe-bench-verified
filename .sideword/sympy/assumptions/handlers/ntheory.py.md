---
style: plain
---

## <module> {doc}

Handlers for keys related to number theory: prime, even, odd, etc.


## _PrimePredicate_number {lead}
PrimePredicate

## _PrimePredicate_number#assign:exact {lead}
helper method

## _PrimePredicate_number#if:exact {post}
when not exact, we won't give a True or False
since the number represents an approximate value

## _~4 {doc}

    Integer**Integer     -> !Prime
    

## _~10#decorator:CompositePredicate.register {lead}
CompositePredicate

## _~11#if:_positive/if:_integer/if:expr.equals(1) {lead}
Positive integer which is not prime is not
necessarily composite

## _EvenPredicate_number {lead}
EvenPredicate

## _EvenPredicate_number#try {lead}
helper method

## _~14 {doc}

    Even * Integer    -> Even
    Even * Odd        -> Even
    Integer * Odd     -> ?
    Odd * Odd         -> Odd
    Even * Even       -> Even
    Integer * Integer -> Even if Integer + Integer = Odd
    otherwise         -> ?
    

## _~14#for:arg in expr.args/if:ask(Q.integer(arg), assumptions) {lead}
check for all integers and at least one even

## _~14#for:arg in expr.args/if:ask(Q.integer(arg), assumptions)/elif:ask(Q.irrational(arg), assumptions)/if:irrational {lead}
one irrational makes the result False
two makes it undefined

## _~15 {doc}

    Even + Odd  -> Odd
    Even + Even -> Even
    Odd  + Odd  -> Even

    

## _~24#decorator:OddPredicate.register {lead}
OddPredicate
