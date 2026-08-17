---
style: plain
---

## _primitive_root_prime_iter#assign:v {lead}
it is assumed that p is an int

## _primitive_root_prime_iter#while:a < p/for:pw in v/if:pow(a, pw, p) == 1 {lead}
a TypeError below may indicate that p was not an int

## primitive_root#if:len(f) == 2/for:p1, e1 in f.items() {lead}
case p = 2*p1**k, p1 prime

## primitive_root#if:len(f) == 2/else/if:n > 1/assign:g {lead}
see Ref [2], page 81

## _sqrt_mod_tonelli_shanks {doc}

    Returns the square root in the case of ``p`` prime with ``p == 1 (mod 8)``

    References
    ==========

    .. [1] R. Crandall and C. Pomerance "Prime Numbers", 2nt Ed., page 101

    

## _sqrt_mod_tonelli_shanks#while:1 {lead}
find a non-quadratic residue

## _sqrt_mod_tonelli_shanks#assign:A {lead}
assert legendre_symbol(d, p) == -1

## _sqrt_mod_tonelli_shanks#assign:x {lead}
assert A*pow(D, m, p) % p == 1

## _product {doc}

    Cartesian product generator

    Notes
    =====

    Unlike itertools.product, it works also with iterables which do not fit
    in memory. See http://bugs.python.org/issue10109

    Author: Fernando Sumudu
    with small changes
    

## _sqrt_mod_prime_power#if:k == 1/return {lead}
``_sqrt_mod_tonelli_shanks(a, p)`` is not deterministic;
sort to get always the same result

## _sqrt_mod_prime_power#if:k > 1/if:p == 2 {lead}
see Ref.[2]

## _sqrt_mod_prime_power#if:k > 1/if:p == 2/assign:rv {lead}
according to Ref.[2] for k > 2 there are two solutions
(mod 2**k-1), that is four solutions (mod 2**k), which can be
obtained from the roots of x**2 = 0 (mod 8)

## _sqrt_mod_prime_power#if:k > 1/if:p == 2/assign:n {lead}
hensel lift them to solutions of x**2 = 0 (mod 2**k)
if r**2 - a = 0 mod 2**nx but not mod 2**(nx+1)
then r + 2**(nx - 1) is a root mod 2**(nx+1)

## _sqrt_mod_prime_power#if:k > 1/if:p == 2/for:r in rv/while:nx < k/assign:nx {lead}
assert (r**2 - a)% (1 << (nx + 1)) == 0

## _sqrt_mod_prime_power#if:k > 1/if:p == 2/for:r in rv/if:x < (1 << nx) and x not in res {lead}
assert (x**2 - a) % pk == 0

## _sqrt_mod_prime_power#if:k > 1/assign:n {lead}
hensel lifting with Newton iteration, see Ref.[3] chapter 9
with f(x) = x**2 - a; one has f'(a) != 0 (mod p) for p != 2

## _sqrt_mod1 {doc}

    Find solution to ``x**2 == a mod p**n`` when ``a % p == 0``

    see http://www.numbertheory.org/php/squareroot.html
    

## _sqrt_mod1#if:a == 0/assign:m {lead}
case gcd(a, p**k) = p**n

## _sqrt_mod1#assign:f {lead}
case gcd(a, p**k) = p**r, r < n

## is_nthpow_residue {doc}

    Returns True if ``x**n == a (mod m)`` has solutions.

    References
    ==========

    .. [1] P. Hackman "Elementary Number Theory" (2009), page 76

    

## _is_nthpow_residue_bign {doc}
Returns True if ``x**n == a (mod m)`` has solutions for n > 2.

## _is_nthpow_residue_bign#if:primitive_root(m) is None {lead}
assert n > 2
assert a > 0 and m > 0

## _is_nthpow_residue_bign#if:primitive_root(m) is None/for:prime, power in factorint(m).items() {lead}
assert m >= 8

## _is_nthpow_residue_bign_prime_power {doc}
Returns True/False if a solution for ``x**n == a (mod(p**k))``
    does/doesn't exist.

## _is_nthpow_residue_bign_prime_power#if:a % p {lead}
assert a > 0
assert n > 2
assert p is prime
assert k > 0

## _nthroot_mod1 {doc}

    Root of ``x**q = s mod p``, ``p`` prime and ``q`` divides ``p - 1``

    References
    ==========

    .. [1] A. M. Johnston "A Generalized qth Root Algorithm"

    

## _nthroot_mod1#if:not isprime(q)/else/assign:k {lead}
determine k

## _nthroot_mod1#if:not isprime(q)/else/assign:f1 {lead}
find z, x, r1

## _nthroot_mod1#if:not isprime(q)/else/assign:r {post}
assert pow(r, q, p) == s

## _nthroot_mod1#assign:hx {lead}
assert pow(h, q, p) == 1

## nthroot_mod#if:not is_nthpow_residue(a, n, p) {lead}
see Hackman "Elementary Number Theory" (2009), page 76

## nthroot_mod#assign:pa {lead}
The roots of ``x**n - a = 0 (mod p)`` are roots of
``gcd(x**n - a, x**(p - 1) - 1) = 0 (mod p)``

## nthroot_mod#while:pb/assign:q, r {lead}
x**pa - a = 0; x**pb - b = 0
x**pa - a = x**(q*pb + r) - a = (x**pb)**q * x**r - a =
            b**q * x**r - a; x**r - c = 0; c = b**-q * a mod p
