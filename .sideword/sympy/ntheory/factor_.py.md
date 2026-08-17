---
style: plain
---

## <module> {doc}

Integer factorization


## MERSENNE_PRIME_EXPONENTS {lead}
Note: This list should be updated whenever new Mersenne primes are found.
Refer: https://www.mersenne.org/

## PERFECT {lead}
compute more when needed for i in Mersenne prime exponents

## PERFECT#item:6 {trail}
2**(i-1)*(2**i-1)

## MERSENNES#item:3 {trail}
2**i - 1

## _ismersenneprime#while:n > MERSENNES[-1] and j < len(MERSENNE_PRIME_EXPONENTS)/call:MERSENNES.append {lead}
conservatively grow the list

## _isperfect#if:n % 2 == 0/while:n > PERFECT[-1] and j < len(MERSENNE_PRIME_EXPONENTS)/assign:t {lead}
conservatively grow the list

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

## multiplicity_in_factorial#assign:test {lead}
keep only the largest of a given multiplicity since those
of a given multiplicity will be goverened by the behavior
of the largest factor

## multiplicity_in_factorial#for:k in list(factors.keys()) {lead}
remove others from factors

## multiplicity_in_factorial#for:i in factors/assign:mi {lead}
multiplicity of i in n! is

## multiplicity_in_factorial#for:i in factors/assign:mp {lead}
multiplicity of p in n! depends on multiplicity
of prime `i` in p, so we floor divide by factors[i]
and keep it if smaller than the multiplicity of p
seen so far

## perfect_power#if:n <= 3/return {lead}
no unique exponent for 0, 1
2 and 3 have exponents of 1

## perfect_power#assign:max_possible {trail}
only check values less than this

## perfect_power#assign:not_square {trail}
squares cannot end in 2, 3, 7, 8

## perfect_power#for:fac, e in zip(_factors(), candidates)/if:factor and n % fac == 0 {lead}
see if there is a factor present

## perfect_power#for:fac, e in zip(_factors(), candidates)/if:factor and n % fac == 0/if:fac == 2 {lead}
find what the potential power is

## perfect_power#for:fac, e in zip(_factors(), candidates)/if:factor and n % fac == 0/if:e == 1 {lead}
if it's a trivial power we are done

## perfect_power#for:fac, e in zip(_factors(), candidates)/if:factor and n % fac == 0/assign:r, exact {lead}
maybe the e-th root of n is exact

## perfect_power#for:fac, e in zip(_factors(), candidates)/if:factor and n % fac == 0/if:not exact/assign:m {lead}
Having a factor, we know that e is the maximal
possible value for a root of n.
If n = fac**e*m can be written as a perfect
power then see if m can be written as r**E where
gcd(e, E) != 1 so n = (fac**(e//E)*r)**E

## perfect_power#for:fac, e in zip(_factors(), candidates)/if:logn/e < 40 {lead}
Weed out downright impossible candidates

## perfect_power#for:fac, e in zip(_factors(), candidates)/assign:r, exact {lead}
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
return n, d if the sqrt(n) was not reached yet, else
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

## factorint#if:factordict and isinstance(n, (Mul, dict))/for:key in list(factordict.keys()) {lead}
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

## factorint#while:1~1/try/if:use_trial {lead}
Trial division

## factorint#while:1~1/try/if:not found_trial {lead}
Only used advanced methods when no small factors were found

## factorint#while:1~1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_pm1 {lead}
Pollard p-1

## factorint#while:1~1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_pm1/if:c/assign:ps {lead}
factor it and let _trial do the update

## factorint#while:1~1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_rho {lead}
Pollard rho

## factorint#while:1~1/try/if:not found_trial/if:use_pm1 or use_rho/if:use_rho/if:c/assign:ps {lead}
factor it and let _trial do the update

## factorint#while:1~1/assign:iteration {lead}
Use subexponential algorithms if use_ecm
Use pollard algorithms for finding small factors for 3 iterations
if after small factors the number of digits of n is >= 20 then use ecm

## _divisors {doc}
Helper function for divisors which generates the divisors.

## _udivisors {doc}
Helper function for udivisors which generates the unitary divisors.

## _antidivisors {doc}
Helper function for antidivisors which generates the antidivisors.

## reduced_totient._from_factors {doc}
Subroutine to compute totient from already-computed factors
        

## reduced_totient._from_distinct_primes {doc}
Subroutine to compute totient from the list of assumed
        distinct primes
        

## divisor_sigma.eval#if:n.is_integer {trail}
symbolic case

## is_perfect#assign:iknow {lead}
all perfect numbers for Mersenne primes with exponents
less than or equal to 43112609 are known

## is_perfect#if:iknow <= len(PERFECT) - 1 and n <= PERFECT[iknow]/return {lead}
there may be gaps between this and larger known values
so only conclude in the range for which all values
are known

## is_perfect#if:n%2 == 0/else/if:n < 10**2000 {trail}
http://www.lirmm.fr/~ochem/opn/

## is_perfect#if:n%2 == 0/else/if:n % 105 == 0 {trail}
not divis by 105

## is_perfect#if:n%2 == 0/else/if:not any(n%m == r for m, r in [(12, 1), (468, 117), (324, 81)]) {post}
there are many criteria that the factor structure of n
must meet; since we will have to factor it to test the
structure we will have the factors and can then check
to see whether it is a perfect number or not. So we
skip the structure checks and go straight to the final
test below.
