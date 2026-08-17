---
style: plain
---

## solve_congruence.combine {doc}
Return the tuple (a, m) which satisfies the requirement
        that n = a + i*m satisfy n = a1 + j*m1 and n = a2 = k*m2.

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Method_of_successive_substitution
        

## solve_congruence#if:hint.get('check', True)/assign:uniq {lead}
ignore redundant pairs but raise an error otherwise; also
make sure that a unique set of bases is sent to gf_crt if
they are all prime.

The routine will work out less-trivial violations and
return None, e.g. for the pairs (1,3) and (14,42) there
is no answer because 14 mod 42 (having a gcd of 14) implies
(14/2) mod (42/2), (14/7) mod (42/7) and (14/14) mod (42/14)
which, being 0 mod 3, is inconsistent with 1 mod 3. But to
preprocess the input beyond checking of another pair with 42
or 3 as the modulus (for this example) is not necessary.

## solve_congruence#if:hint.get('check', True)/if:all(isprime(m) for r, m in rm) {lead}
if the moduli are co-prime, the crt will be significantly faster;
checking all pairs for being co-prime gets to be slow but a prime
test is a good trade-off
