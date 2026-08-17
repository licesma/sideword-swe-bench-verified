---
style: plain
---

## <module> {doc}

Integer factorization


## MERSENNE_PRIME_EXPONENTS {lead}
Note: This list should be updated whenever new Mersenne primes are found.
Refer: https://www.mersenne.org/

## smoothness#if:n == 1/return/item:1~1 {trail}
not prime, but otherwise this causes headaches

## smoothness_p#if:visual in (1, 0) {lead}
visual must be True, False or other (stored as None)

## trailing#assign:z {lead}
2**m is quick for z up through 2**30

## trailing#if:z < 300/assign:t {lead}
fixed 8-byte reduction

## trailing#assign:t {lead}
binary reduction important when there might be a large
number of trailing 0s

## multiplicity#while:not rem/if:m > 5/assign:e {lead}
The multiplicity could be very large. Better
to increment in powers of two

## perfect_power#assign:max_possible {trail}
only check values less than this

## perfect_power#assign:not_square {trail}
squares cannot end in 2, 3, 7, 8

## perfect_power#for:e in candidates/if:factor {lead}
see if there is a factor present

## perfect_power#for:e in candidates/if:factor/if:n % afactor == 0/if:afactor == 2 {lead}
find what the potential power is

## perfect_power#for:e in candidates/if:factor/if:n % afactor == 0/if:e == 1 {lead}
if it's a trivial power we are done

## perfect_power#for:e in candidates/if:factor/if:n % afactor == 0/assign:r, exact {lead}
maybe the bth root of n is exact

## perfect_power#for:e in candidates/if:factor/if:n % afactor == 0/if:not exact/assign:n {lead}
then remove this factor and check to see if
any of e's factors are a common exponent; if
not then it's not a perfect power

## perfect_power#for:e in candidates/if:factor/if:n % afactor == 0/if:not exact/if:m is False/else/assign:g {lead}
adjust the two exponents so the bases can
be combined

## perfect_power#for:e in candidates/if:factor/if:n % afactor == 0/else/assign:afactor {lead}
get the next factor ready for the next pass through the loop

## perfect_power#for:e in candidates/if:logn/e < 40 {lead}
Weed out downright impossible candidates

## perfect_power#for:e in candidates/assign:r, exact {lead}
now see if the plausible e makes a perfect power

## pollard_rho#for:i in range(retries + 1)/while:1/assign:V/arg:F(V)/arg:V {trail}
V is 2x further along than U

## pollard_rho#for:i in range(retries + 1)/assign:a/arg:1 {trail}
for x**2 + a, a%n should not be 0 or -2

## pollard_pm1#for:i in range(retries + 1) {lead}
computing a**lcm(1,2,3,..B) % n for B > 2
it looks weird, but it's right: primes run [2, B]
and the answer's not right until the loop is done.

## pollard_pm1#for:i in range(retries + 1)/assign:a {lead}
get a new a:
since the exponent, lcm(1..B), is even, if we allow 'a' to be 'n-1'
then (n - 1)**even % n will be 1 which will give a g of 0 and 1 will
give a zero, too, so we set the range as [2, n-2]. Some references
say 'a' should be coprime to n, but either will detect factors.

## _trial {doc}

    Helper function for integer factorization. Trial factors ``n`
    against all integers given in the sequence ``candidates``
    and updates the dict ``factors`` in-place. Returns the reduced
    value of ``n`` and a flag indicating whether any factors were found.
    

## _check_termination {doc}

    Helper function for integer factorization. Checks if ``n``
    is a prime or a perfect power, and in those cases updates
    the factorization and raises ``StopIteration``.
    

## _check_termination#assign:p {lead}
since we've already been factoring there is no need to do
simultaneous factoring with the power check

## _factorint_small {doc}

    Return the value of n and either a 0 (indicating that factorization up
    to the limit was complete) or else the next near-prime that would have
    been tested.

    Factoring stops if there are fail_max unsuccessful tests in a row.

    If factors of n were found they will be in the factors dictionary as
    {factor: multiplicity} and the returned value of n will have had those
    factors removed. The factors dictionary is modified in-place.

    

## _factorint_small.done {doc}
return n, d if the sqrt(n) wasn't reached yet, else
           n, 0 indicating that factoring is done.
        

## _factorint_small#assign:m~2 {lead}
reduce

## _factorint_small#if:limit*limit > n {lead}
when d*d exceeds maxx or n we are done; if limit**2 is greater
than n then maxx is set to zero so the value of n will flag the finish

## _factorint_small#while:fails < fail_max/assign:m~1 {lead}
d = 6*i - 1
reduce

## _factorint_small#while:fails < fail_max/assign:m~2 {lead}
d = 6*i - 1
reduce

## _factorint_small#while:fails < fail_max/assign:d~2 {lead}
d = 6*(i + 1) - 1

## factorint#if:factordict and (isinstance(n, Mul) or isinstance(n, dict))/for:key in list(factordict.keys()) {lead}
check it

## factorint#if:isinstance(n, factorial)/if:x >= 20/assign:m {trail}
to initialize the if condition below

## factorint#if:isinstance(n, factorial)/if:x >= 20/else/assign:n {lead}
if n < 20!, direct computation is faster
since it uses a lookup table

## factorint#if:n < 0 {lead}
special cases

## factorint#if:limit and limit < 2/elif:n < 10/return {lead}
doing this we are assured of getting a limit > 2
when we have to compute it later

## factorint#if:verbose {lead}
do simplistic factorization

## factorint#if:use_trial/assign:small~1 {lead}
this is the preliminary factorization for small factors

## factorint#try {lead~1}
continue with more advanced factorization methods

## factorint#try {lead~2}
first check if the simplistic run didn't finish
because of the limit and check for a perfect
power before exiting

## factorint#try/if:limit and next_p > limit/return {post}
Before quitting (or continuing on)...

## factorint#try/if:limit and next_p > limit/else/assign:sqrt_n {lead}
...do a Fermat test since it's so easy and we need the
square root anyway. Finding 2 factors is easy if they are
"close enough." This is the big root equivalent of dividing by
2, 3, 5.

## factorint#try/if:limit and next_p > limit/else/for:i in range(3)/assign:b2 {trail}
equiv to (a + 1)**2 - n

## factorint#try/if:limit and next_p > limit/else/call:_check_termination {lead}
...see if factorization can be terminated

## factorint#assign:low, high {lead}
these are the limits for trial division which will
be attempted in parallel with pollard methods

## factorint#assign:limit~2 {lead}
add 1 to make sure limit is reached in primerange calls

## factorint#while:1/try/if:use_trial {lead}
Trial division

## factorint#while:1/try/if:not found_trial {lead}
Only used advanced methods when no small factors were found

## factorint#while:1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_pm1 {lead}
Pollard p-1

## factorint#while:1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_pm1/if:c/assign:ps {lead}
factor it and let _trial do the update

## factorint#while:1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_rho {lead}
Pollard rho

## factorint#while:1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_rho/if:c/assign:ps {lead}
factor it and let _trial do the update

## _divisors {doc}
Helper function for divisors which generates the divisors.

## _udivisors {doc}
Helper function for udivisors which generates the unitary divisors.

## _antidivisors {doc}
Helper function for antidivisors which generates the antidivisors.
