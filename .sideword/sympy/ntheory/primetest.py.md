---
style: plain
---

## <module> {doc}

Primality testing



## is_square#if:not 0x2020212020202130202021202030213 & (1 << (n & 127)) {lead}
def magic(n):
    s = {x**2 % n for x in range(n)}
    return sum(1 << bit for bit in s)
>>> print(hex(magic(128)))
0x2020212020202130202021202030213
>>> print(hex(magic(99)))
0x209060049048220348a410213
>>> print(hex(magic(91)))
0x102e403012a0c9862c14213
>>> print(hex(magic(85)))
0x121065188e001c46298213

## is_square#if:not 0x2020212020202130202021202030213 & (1 << (n & 127))/return {trail}
e.g. 2, 3

## is_square#if:not 0x209060049048220348a410213 & (1 << (m % 99))/return {trail}
e.g. 17, 68

## is_square#if:not 0x102e403012a0c9862c14213 & (1 << (m % 91))/return {trail}
e.g. 97, 388

## is_square#if:not 0x121065188e001c46298213 & (1 << (m % 85))/return {trail}
e.g. 793, 1408

## is_square#return {lead}
n is either:
  a) odd = 4*even + 1 (and square if even = k*(k + 1))
  b) even with
    odd multiplicity of 2 --> not square, e.g. 39040
    even multiplicity of 2, e.g. 4, 16, 36, ..., 16324
        removal of factors of 2 to give an odd, and rejection if
        any(i%2 for i in divmod(odd - 1, 4))
        will give an odd number in form 4*even + 1.
Use of `trailing` to check the power of 2 is not done since it
does not apply to a large percentage of arbitrary numbers
and the integer_nthroot is able to quickly resolve these cases.

## _test {doc}
Miller-Rabin strong pseudoprime test for one base.
    Return False if n is definitely composite, True if n is
    probably prime, with a probability greater than 3/4.

    

## _test#assign:b {lead}
do the Fermat test

## _test#if:b == 1 or b == n - 1/else/for:j in range(1, s)/if:b == 1 {lead}
see I. Niven et al. "An Introduction to Theory of Numbers", page 78

## mr#assign:s {lead}
remove powers of 2 from n-1 (= t * 2**s)

## mr#for:base in bases/if:base >= n {lead}
Bases >= n are wrapped, bases < 2 are invalid

## _lucas_sequence#if:Q == 1/while:b > 1 {lead}
Optimization for extra strong tests.

## _lucas_sequence#if:Q == 1/elif:P == 1 and Q == -1/while:b > 1 {lead}
Small optimization for 50% of Selfridge parameters.

## _lucas_sequence#if:Q == 1/else/while:b > 1 {lead}
The general case with any P and Q.

## _lucas_selfridge_params {doc}
Calculates the Selfridge parameters (D, P, Q) for n.  This is
       method A from page 1401 of Baillie and Wagstaff.

    References
    ==========
    .. [1] "Lucas Pseudoprimes", Baillie and Wagstaff, 1980.
           http://mpqs.free.fr/LucasPseudoprimes.pdf
    

## _lucas_extrastrong_params {doc}
Calculates the "extra strong" parameters (D, P, Q) for n.

    References
    ==========
    .. [1] OEIS A217719: Extra Strong Lucas Pseudoprimes
           https://oeis.org/A217719
    .. [1] https://en.wikipedia.org/wiki/Lucas_pseudoprime
    

## is_strong_lucas_prp#assign:s {lead}
remove powers of 2 from n+1 (= k * 2**s)

## is_extra_strong_lucas_prp#import:sympy.ntheory.factor_ {lead}
Implementation notes:
  1) the parameters differ from Thomas R. Nicely's.  His parameter
     selection leads to pseudoprimes that overlap M-R tests, and
     contradict Baillie and Wagstaff's suggestion of (D|n) = -1.
  2) The MathWorld page as of June 2013 specifies Q=-1.  The Lucas
     sequence must have Q=1.  See Grantham theorem 2.3, any of the
     references on the MathWorld page, or run it and see Q=-1 is wrong.

## is_extra_strong_lucas_prp#assign:s {lead}
remove powers of 2 from n+1 (= k * 2**s)

## isprime#if:n in [2, 3, 5] {lead}
Step 1, do quick composite testing via trial division.  The individual
modulo tests benchmark faster than one or two primorial igcds for me.
The point here is just to speedily handle small numbers and many
composites.  Step 2 only requires that n <= 2 get handled here.

## isprime#import:sympy.ntheory.generate {lead}
bisection search on the sieve if the sieve is large enough

## isprime#if:HAS_GMPY == 2 {lead}
If we have GMPY2, skip straight to step 3 and do a strong BPSW test.
This should be a bit faster than our step 2, and for large values will
be a lot faster than our step 3 (C+GMP vs. Python).

## isprime#if:n < 341531 {lead}
Step 2: deterministic Miller-Rabin testing for numbers < 2^64.  See:
   https://miller-rabin.appspot.com/
for lists.  We have made sure the M-R routine will successfully handle
bases larger than n, so we can use the minimal set.
In September 2015 deterministic numbers were extended to over 2^81.
   https://arxiv.org/pdf/1509.00864.pdf
   https://oeis.org/A014233

## isprime#return {lead~1}
We could do this instead at any point:
if n < 18446744073709551616:
  return mr(n, [2]) and is_extra_strong_lucas_prp(n)

## isprime#return {lead~2}
Here are tests that are safe for MR routines that don't understand
large bases.
if n < 9080191:
   return mr(n, [31, 73])
if n < 19471033:
   return mr(n, [2, 299417])
if n < 38010307:
   return mr(n, [2, 9332593])
if n < 316349281:
   return mr(n, [11000544, 31481107])
if n < 4759123141:
   return mr(n, [2, 7, 61])
if n < 105936894253:
   return mr(n, [2, 1005905886, 1340600841])
if n < 31858317218647:
   return mr(n, [2, 642735, 553174392, 3046413974])
if n < 3071837692357849:
   return mr(n, [2, 75088, 642735, 203659041, 3613982119])
if n < 18446744073709551616:
   return mr(n, [2, 325, 9375, 28178, 450775, 9780504, 1795265022])

## isprime#return {lead~3}
Step 3: BPSW.

 Time for isprime(10**2000 + 4561), no gmpy or gmpy2 installed
    44.0s   old isprime using 46 bases
     5.3s   strong BPSW + one random base
     4.3s   extra strong BPSW + one random base
     4.1s   strong BPSW
     3.2s   extra strong BPSW

## isprime#return {lead~4}
Classic BPSW from page 1401 of the paper.  See alternate ideas below.

## isprime#return {post~1}
Using extra strong test, which is somewhat faster
return mr(n, [2]) and is_extra_strong_lucas_prp(n)

## isprime#return {post~2}
Add a random M-R base
import random
return mr(n, [2, random.randint(3, n-1)]) and is_strong_lucas_prp(n)

## is_gaussian_prime {doc}
Test if num is a Gaussian prime number.

    References
    ==========

    .. [1] https://oeis.org/wiki/Gaussian_primes
    
