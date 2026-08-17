---
style: plain
---

## <module> {doc}

Generating and counting primes.



## <module>#import:array {lead}
Using arrays for sieving instead of lists greatly reduces
memory consumption

## Sieve.__init__ {lead}
data shared (and updated) by all Sieve instances

## Sieve._list#arg:2 {trail}
primes

## Sieve._tlist#arg:0 {trail}
totient

## Sieve._mlist#arg:0~1 {trail}
mobius

## Sieve._reset {doc}
Reset all caches (default). To reset one or more set the
            desired keyword to True.

## Sieve.extend#assign:maxbase {lead}
We need to sieve against all bases up to sqrt(n).
This is a recursive call that will do nothing if there are enough
known bases already.

## Sieve.extend#assign:begin {lead}
Create a new sieve starting from sqrt(n)

## Sieve.extend#for:p in self.primerange(2, maxbase) {lead}
Now eliminate all multiples of primes in [2, sqrt(n)]

## Sieve.extend#for:p in self.primerange(2, maxbase)/assign:startindex {lead}
Start counting at a multiple of p, offsetting
the index to account for the new sieve's base index

## Sieve.extend#assign:self._list {lead}
Merge the sieves

## Sieve.primerange#if:b is None {lead}
wrapping ceiling in as_int will raise an error if there was a problem
determining whether the expression was exactly an integer or not

## Sieve.totientrange#assign:a {lead}
wrapping ceiling in as_int will raise an error if there was a problem
determining whether the expression was exactly an integer or not

## Sieve.mobiusrange#assign:a {lead}
wrapping ceiling in as_int will raise an error if there was a problem
determining whether the expression was exactly an integer or not

## Sieve.search#assign:test {lead}
wrapping ceiling in as_int will raise an error if there was a problem
determining whether the expression was exactly an integer or not

## Sieve.__getitem__ {doc}
Return the nth prime number

## Sieve.__getitem__#if:isinstance(n, slice)/assign:start {lead}
Python 2.7 slices have 0 instead of None for start, so
we can't default to 1.

## Sieve.__getitem__#if:isinstance(n, slice)/if:start < 1/raise:IndexError {lead}
sieve[:5] would be empty (starting at -1), let's
just be explicit and raise.

## Sieve.__getitem__#if:isinstance(n, slice)/else/if:n < 1/raise:IndexError {lead}
offset is one, so forbid explicit access to sieve[0]
(would surprisingly return the last one).

## sieve {lead}
Generate a global object for repeated use in trial division etc

## prime#assign:a {trail}
Lower bound for binary search

## prime#assign:b/arg:n*(log(n) + log(log(n))) {trail}
Upper bound for the search.

## primepi.eval#for:i in range(2, lim + 1)/if:arr1[i] == arr1[i - 1] {lead}
Presently, arr1[k]=phi(k,i - 1),
arr2[k] = phi(n // k,i - 1)

## prevprime#assign:n {lead}
wrapping ceiling in as_int will raise an error if there was a problem
determining whether the expression was exactly an integer or not

## primerange#if:b <= sieve._list[-1] {lead}
if we already have the range, return it

## primerange#if:b <= sieve._list[-1] {post}
otherwise compute, without storing, the desired range.

## primerange#assign:a {lead}
wrapping ceiling in as_int will raise an error if there was a problem
determining whether the expression was exactly an integer or not

## cycle_length#assign:power {lead}
main phase: search successive powers of two

## cycle_length#assign:tortoise, hare/item:f(x0)/arg:x0 {trail}
f(x0) is the element/node next to x0.

## cycle_length#while:tortoise != hare and (not nmax or i < nmax)/if:power == lam {trail}
time to start a new power of two?

## cycle_length#if:not values/assign:mu {lead}
Find the position of the first repetition of length lambda

## composite#assign:a {trail}
Lower bound for binary search

## composite#assign:b/arg:n*(log(n) + log(log(n))) {trail}
Upper bound for the search.
