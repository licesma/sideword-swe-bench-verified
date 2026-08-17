---
style: plain
---

## SievePolynomial.__init__ {doc}
This class denotes the seive polynomial.
        If ``g(x) = (a*x + b)**2 - N``. `g(x)` can be expanded
        to ``a*x**2 + 2*a*b*x + b**2 - N``, so the coefficient
        is stored in the form `[a**2, 2*a*b, b**2 - N]`. This
        ensures faster `eval` method because we dont have to
        perform `a**2, 2*a*b, b**2` every time we call the
        `eval` method. As multiplication is more expensive
        than addition, by using modified_coefficient we get
        a faster seiving process.

        Parameters
        ==========

        modified_coeff : modified_coefficient of sieve polynomial
        a : parameter of the sieve polynomial
        b : parameter of the sieve polynomial
        

## SievePolynomial.eval {doc}

        Compute the value of the sieve polynomial at point x.

        Parameters
        ==========

        x : Integer parameter for sieve polynomial
        

## FactorBaseElem {doc}
This class stores an element of the `factor_base`.
    

## FactorBaseElem.__init__ {doc}

        Initialization of factor_base_elem.

        Parameters
        ==========

        prime : prime number of the factor_base
        tmem_p : Integer square root of x**2 = n mod prime
        log_p : Compute Natural Logarithm of the prime
        

## _generate_factor_base {doc}
Generate `factor_base` for Quadratic Sieve. The `factor_base`
    consists of all the the points whose ``legendre_symbol(n, p) == 1``
    and ``p < num_primes``. Along with the prime `factor_base` also stores
    natural logarithm of prime and the residue n modulo p.
    It also returns the of primes numbers in the `factor_base` which are
    close to 1000 and 5000.

    Parameters
    ==========

    prime_bound : upper prime bound of the factor_base
    n : integer to be factored
    

## _initialize_first_polynomial {doc}
This step is the initialization of the 1st sieve polynomial.
    Here `a` is selected as a product of several primes of the factor_base
    such that `a` is about to ``sqrt(2*N) / M``. Other initial values of
    factor_base elem are also intialized which includes a_inv, b_ainv, soln1,
    soln2 which are used when the sieve polynomial is changed. The b_ainv
    is required for fast polynomial change as we don't have to calculate
    `2*b*mod_inverse(a, prime)` every time.
    We also ensure that the `factor_base` primes which make `a` are between
    1000 and 5000.

    Parameters
    ==========

    N : Number to be factored
    M : sieve interval
    factor_base : factor_base primes
    idx_1000 : index of prime numbe in the factor_base near 1000
    idx_5000 : index of primenumber in the factor_base near to 5000
    seed : Generate pseudoprime numbers
    

## _initialize_first_polynomial#assign:best_a, best_q, best_ratio {lead}
`a` is a parameter of the sieve polynomial and `q` is the prime factors of `a`
randomly search for a combination of primes whose multiplication is close to approx_val
This multiplication of primes will be `a` and the primes will be `q`
`best_a` denotes that `a` is close to approx_val in the random search of combination

## _initialize_ith_poly {doc}
Initialization stage of ith poly. After we finish sieving 1`st polynomial
    here we quickly change to the next polynomial from which we will again
    start sieving. Suppose we generated ith sieve polynomial and now we
    want to generate (i + 1)th polynomial, where ``1 <= i <= 2**(j - 1) - 1``
    where `j` is the number of prime factors of the coefficient `a`
    then this function can be used to go to the next polynomial. If
    ``i = 2**(j - 1) - 1`` then go to _initialize_first_polynomial stage.

    Parameters
    ==========

    N : number to be factored
    factor_base : factor_base primes
    i : integer denoting ith polynomial
    g : (i - 1)th polynomial
    B : array that stores a//q_l*gamma
    

## _gen_sieve_array {doc}
Sieve Stage of the Quadratic Sieve. For every prime in the factor_base
    that doesn't divide the coefficient `a` we add log_p over the sieve_array
    such that ``-M <= soln1 + i*p <=  M`` and ``-M <= soln2 + i*p <=  M`` where `i`
    is an integer. When p = 2 then log_p is only added using
    ``-M <= soln1 + i*p <=  M``.

    Parameters
    ==========

    M : sieve interval
    factor_base : factor_base primes
    

## _gen_sieve_array#for:factor in factor_base/if:factor.soln1 is None {trail}
The prime does not divides a

## _gen_sieve_array#for:factor in factor_base/for:idx in range((M + factor.soln2) % factor.prime, 2*M, factor.prime) {lead}
if prime is 2 then sieve only with soln_1_p

## _check_smoothness {doc}
Here we check that if `num` is a smooth number or not. If `a` is a smooth
    number then it returns a vector of prime exponents modulo 2. For example
    if a = 2 * 5**2 * 7**3 and the factor base contains {2, 3, 5, 7} then
    `a` is a smooth number and this function returns ([1, 0, 0, 1], True). If
    `a` is a partial relation which means that `a` a has one prime factor
    greater than the `factor_base` then it returns `(a, False)` which denotes `a`
    is a partial relation.

    Parameters
    ==========

    a : integer whose smootheness is to be checked
    factor_base : factor_base primes
    

## _check_smoothness#if:num < 0/else {post}
-1 is not included in factor_base add -1 in vector

## _trial_division_stage {doc}
Trial division stage. Here we trial divide the values generetated
    by sieve_poly in the sieve interval and if it is a smooth number then
    it is stored in `smooth_relations`. Moreover, if we find two partial relations
    with same large prime then they are combined to form a smooth relation.
    First we iterate over sieve array and look for values which are greater
    than accumulated_val, as these values have a high chance of being smooth
    number. Then using these values we find smooth relations.
    In general, let ``t**2 = u*p modN`` and ``r**2 = v*p modN`` be two partial relations
    with the same large prime p. Then they can be combined ``(t*r/p)**2 = u*v modN``
    to form a smooth relation.

    Parameters
    ==========

    N : Number to be factored
    M : sieve interval
    factor_base : factor_base primes
    sieve_array : stores log_p values
    sieve_poly : polynomial from which we find smooth relations
    partial_relations : stores partial relations with one large prime
    ERROR_TERM : error term for accumulated_val
    

## _trial_division_stage#for:idx, val in enumerate(sieve_array)/if:is_smooth is None {trail}
Neither smooth nor partial

## _trial_division_stage#for:idx, val in enumerate(sieve_array)/if:is_smooth is False {lead}
Update the partial relation
If 2 partial relation with same large prime is found then generate smooth relation

## _trial_division_stage#for:idx, val in enumerate(sieve_array)/if:is_smooth is False {trail}
partial relation found

## _trial_division_stage#for:idx, val in enumerate(sieve_array)/if:is_smooth is False/if:large_prime > partial_relation_upper_bound {lead}
Consider the large_primes under 128*F

## _trial_division_stage#for:idx, val in enumerate(sieve_array)/if:is_smooth is False/if:large_prime not in partial_relations/else/try/except:ValueError {trail}
if large_prine divides N

## _trial_division_stage#for:idx, val in enumerate(sieve_array)/call:smooth_relations.append {lead}
assert u*u % N == v % N

## _build_matrix {lead}
LINEAR ALGEBRA STAGE

## _build_matrix {doc}
Build a 2D matrix from smooth relations.

    Parameters
    ==========

    smooth_relations : Stores smooth relations
    

## _find_factor {doc}
Finds proper factor of N. Here, transform the dependent rows as a
    combination of independent rows of the gauss_matrix to form the desired
    relation of the form ``X**2 = Y**2 modN``. After obtaining the desired relation
    we obtain a proper factor of N by `gcd(X - Y, N)`.

    Parameters
    ==========

    dependent_rows : denoted dependent rows in the reduced matrix form
    mark : boolean array to denoted dependent and independent rows
    gauss_matrix : Reduced form of the smooth relations matrix
    index : denoted the index of the dependent_rows
    smooth_relations : Smooth relations vectors matrix
    N : Number to be factored
    

## _find_factor#assign:v~2 {lead}
assert u**2 % N == v % N

## qs#while:True/if:ith_poly >= 2**(len(B_array) - 1) {trail}
time to start with a new sieve polynomial
