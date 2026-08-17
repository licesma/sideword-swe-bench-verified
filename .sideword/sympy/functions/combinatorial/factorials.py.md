---
style: plain
---

## CombinatorialFunction {doc}
Base class for combinatorial functions. 

## CombinatorialFunction._eval_simplify#assign:expr {lead}
combinatorial function with non-integer arguments is
automatically passed to gammasimp

## factorial {lead}
\##############################################################################
\####################### FACTORIAL and MULTI-FACTORIAL ########################
\##############################################################################

## factorial.eval#if:n.is_Number/if:n is S.Zero/elif:n.is_Integer/if:n.is_negative/else/if:n < 20/elif:HAS_GMPY {lead}
GMPY factorial is faster, use it when available

## factorial2.eval#param:cls {post}
TODO: extend this to complex numbers?

## factorial2.eval#if:arg.is_Number/if:arg.is_nonnegative {lead}
This implementation is faster than the recursive one
It also avoids "maximum recursion depth exceeded" runtime error

## factorial2._eval_is_even#assign:n {lead}
Double factorial is even for every positive even input

## factorial2._eval_is_integer#assign:n {lead}
Double factorial is an integer for every nonnegative input, and for
-1 and -3

## factorial2._eval_is_odd#assign:n {lead}
Double factorial is odd for every odd input not smaller than -3, and
for 0

## factorial2._eval_is_positive#assign:n {lead}
Double factorial is positive for every nonnegative input, and for
every odd negative input which is of the form -1-4k for an
nonnegative integer k

## RisingFactorial {lead}
\##############################################################################
\####################### RISING and FALLING FACTORIALS ########################
\##############################################################################

## binomial {lead}
\##############################################################################
\########################## BINOMIAL COEFFICIENTS #############################
\##############################################################################

## binomial.fdiff#if:argindex == 1/assign:n, k {lead}
http://functions.wolfram.com/GammaBetaErf/Binomial/20/01/01/

## binomial.fdiff#if:argindex == 1/elif:argindex == 2/assign:n, k {lead}
http://functions.wolfram.com/GammaBetaErf/Binomial/20/01/02/

## binomial._eval#import:sympy.functions.elementary.exponential {lead}
n.is_Number and k.is_Integer and k != 1 and n != k

## binomial._eval#if:k.is_Integer/if:n.is_Integer and n >= 0/if:prime_count_estimate < k {lead}
if the number of primes less than n is less than k, use prime sieve method
otherwise it is more memory efficient to compute factorials explicitly

## binomial._eval_expand_func {doc}

        Function to expand binomial(n,k) when m is positive integer
        Also,
        n is self.args[0] and k is self.args[1] while using binomial(n, k)
        
