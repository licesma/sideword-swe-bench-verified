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

## factorial.eval#if:n.is_Number/if:n.is_zero/elif:n.is_Integer/if:n.is_negative/else/if:n < 20/elif:HAS_GMPY {lead}
GMPY factorial is faster, use it when available

## factorial._facmod#assign:pw {lead}
Exponent of prime p in n! is e_p(n) = [n/p] + [n/p**2] + ...
for p > sqrt(n), e_p(n) < sqrt(n), the primes with [n/p] = m,
occur consecutively and are grouped together in pw[m] for
simultaneous exponentiation at a later stage

## factorial._facmod#assign:m {trail}
to initialize the if condition below

## factorial._eval_Mod#if:n.is_integer and n.is_nonnegative and q.is_integer/if:d.is_nonpositive/else/if:d == 1/if:isprime {lead}
Apply Wilson's theorem (if a natural number n > 1
is a prime number, then (n-1)! = -1 mod n) and
its inverse (if n > 4 is a composite number, then
(n-1)! = 0 mod n)

## factorial._eval_as_leading_term#return {lead}
\###################################################
The correct result here should be 'None'.        #
Indeed arg in not bounded as x tends to 0.       #
Consequently the series expansion does not admit #
the leading term.                                #
For compatibility reasons, the return value here #
is the original function, i.e. factorial(arg),   #
instead of None.                                 #
\###################################################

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

## binomial._eval#param:self {post}
n.is_Number and k.is_Integer and k != 1 and n != k

## binomial.eval#if:k.is_integer/elif:n_nonneg is False and n_isint/return {lead}
a special case when binomial evaluates to complex infinity

## binomial._eval_Mod#if:all(x.is_Integer for x in (n, k, q))/if:k < 0 {lead}
handle negative integers k or n

## binomial._eval_Mod#if:all(x.is_Integer for x in (n, k, q))/if:k > n {lead}
non negative integers k and n

## binomial._eval_Mod#if:all(x.is_Integer for x in (n, k, q))/if:isprime/if:aq < n/assign:N, K {lead}
use Lucas Theorem

## binomial._eval_Mod#if:all(x.is_Integer for x in (n, k, q))/if:isprime/if:aq < n/else/assign:d {lead}
use Factorial Modulo

## binomial._eval_Mod#if:all(x.is_Integer for x in (n, k, q))/if:isprime/else/assign:M {lead}
Binomial Factorization is performed by calculating the
exponents of primes <= n in `n! /(k! (n - k)!)`,
for non-negative integers n and k. As the exponent of
prime in n! is e_p(n) = [n/p] + [n/p**2] + ...
the exponent of prime in binomial(n, k) would be
e_p(n) - e_p(k) - e_p(n - k)

## binomial._eval_expand_func {doc}

        Function to expand binomial(n, k) when m is positive integer
        Also,
        n is self.args[0] and k is self.args[1] while using binomial(n, k)
        
