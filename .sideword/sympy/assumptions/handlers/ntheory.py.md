---
style: plain
---

## <module> {doc}

Handlers for keys related to number theory: prime, even, odd, etc.


## AskPrimeHandler {doc}

    Handler for key 'prime'
    Test that an expression represents a prime number. When the
    expression is an exact number, the result (when True) is subject to
    the limitations of isprime() which is used to return the result.
    

## AskPrimeHandler._number#assign:exact {lead}
helper method

## AskPrimeHandler._number#if:exact {post}
when not exact, we won't give a True or False
since the number represents an approximate value

## AskPrimeHandler.Pow {doc}

        Integer**Integer     -> !Prime
        

## AskCompositeHandler.Basic#if:_positive/if:_integer/if:expr.equals(1) {lead}
Positive integer which is not prime is not
necessarily composite

## AskEvenHandler._number#try {lead}
helper method

## AskEvenHandler.Mul {doc}

        Even * Integer    -> Even
        Even * Odd        -> Even
        Integer * Odd     -> ?
        Odd * Odd         -> Odd
        Even * Even       -> Even
        Integer * Integer -> Even if Integer + Integer = Odd
        otherwise         -> ?
        

## AskEvenHandler.Mul#for:arg in expr.args/if:ask(Q.integer(arg), assumptions) {lead}
check for all integers and at least one even

## AskEvenHandler.Mul#for:arg in expr.args/if:ask(Q.integer(arg), assumptions)/elif:ask(Q.irrational(arg), assumptions)/if:irrational {lead}
one irrational makes the result False
two makes it undefined

## AskEvenHandler.Add {doc}

        Even + Odd  -> Odd
        Even + Even -> Even
        Odd  + Odd  -> Even

        

## AskOddHandler {doc}

    Handler for key 'odd'
    Test that an expression represents an odd number
    
