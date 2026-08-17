---
style: plain
---

## <module> {doc}
Polynomial factorization routines in characteristic zero. 

## dup_trial_division {doc}

    Determine multiplicities of factors for a univariate polynomial
    using trial division.
    

## dmp_trial_division {doc}

    Determine multiplicities of factors for a multivariate polynomial
    using trial division.
    

## dup_zz_mignotte_bound#assign:eucl_norm {lead}
euclidean-norm

## dup_zz_mignotte_bound#assign:t1 {lead}
biggest values of binomial coefficients (p. 538 of reference)

## dup_zz_mignotte_bound#assign:lc/arg:dup_LC(f, K)/arg:f {trail}
leading coefficient

## dup_zz_mignotte_bound#assign:bound~1 {trail}
(p. 538 of reference)

## dup_zz_mignotte_bound#assign:bound~2/arg:f {trail}
add max coeff for irreducible polys

## dup_zz_mignotte_bound#assign:bound~3 {trail}
round up to even integer

## dmp_zz_mignotte_bound {doc}
Mignotte bound for multivariate polynomials in `K[X]`. 

## dup_zz_hensel_step {doc}

    One step in Hensel lifting in `Z[x]`.

    Given positive integer `m` and `Z[x]` polynomials `f`, `g`, `h`, `s`
    and `t` such that::

        f = g*h (mod m)
        s*g + t*h = 1 (mod m)

        lc(f) is not a zero divisor (mod m)
        lc(h) = 1

        deg(f) = deg(g) + deg(h)
        deg(s) < deg(h)
        deg(t) < deg(g)

    returns polynomials `G`, `H`, `S` and `T`, such that::

        f = G*H (mod m**2)
        S*G + T*H = 1 (mod m**2)

    References
    ==========

    .. [1] [Gathen99]_

    

## dup_zz_hensel_lift {doc}

    Multifactor Hensel lifting in `Z[x]`.

    Given a prime `p`, polynomial `f` over `Z[x]` such that `lc(f)`
    is a unit modulo `p`, monic pair-wise coprime polynomials `f_i`
    over `Z[x]` satisfying::

        f = lc(f) f_1 ... f_r (mod p)

    and a positive integer `l`, returns a list of monic polynomials
    `F_1,\ F_2,\ \dots,\ F_r` satisfying::

       f = lc(f) F_1 ... F_r (mod p**l)

       F_i = f_i (mod p), i = 1..r

    References
    ==========

    .. [1] [Gathen99]_

    

## dup_zz_zassenhaus {doc}
Factor primitive square-free polynomials in `Z[x]`. 

## dup_zz_zassenhaus#for:px in range(3, bound + 1) {lead}
choose a prime number `p` such that `f` be square free in Z_p
if there are many factors in Z_p, choose among a few different `p`
the one with fewer factors

## dup_zz_zassenhaus#while:2*s <= len(T)/for:S in subsets(sorted_T, s)/if:b == 1~1 {lead}
lift the constant coefficient of the product `G` of the factors
in the subset `S`; if it is does not divide `fc`, `G` does
not divide the input polynomial

## dup_zz_irreducible_p {doc}
Test irreducibility using Eisenstein's criterion. 

## dup_zz_cyclotomic_poly {doc}
Efficiently generate n-th cyclotomic polynomial. 

## dup_zz_cyclotomic_factor {doc}

    Efficiently factor polynomials `x**n - 1` and `x**n + 1` in `Z[x]`.

    Given a univariate polynomial `f` in `Z[x]` returns a list of factors
    of `f`, provided that `f` is in the form `x**n - 1` or `x**n + 1` for
    `n >= 1`. Otherwise returns None.

    Factorization is performed using cyclotomic decomposition of `f`,
    which makes this method much faster that any other direct factorization
    approach (e.g. Zassenhaus's).

    References
    ==========

    .. [1] [Weisstein09]_

    

## dup_zz_factor_sqf {doc}
Factor square-free (non-primitive) polynomials in `Z[x]`. 

## dmp_zz_wang_non_divisors {doc}
Wang/EEZ: Compute a set of valid divisors.  

## dmp_zz_wang_test_points {doc}
Wang/EEZ: Test evaluation points for suitability. 

## dmp_zz_wang_lead_coeffs {doc}
Wang/EEZ: Compute correct leading coefficients. 

## dup_zz_diophantine {doc}
Wang/EEZ: Solve univariate Diophantine equations. 

## dmp_zz_diophantine {doc}
Wang/EEZ: Solve multivariate Diophantine equations. 

## dmp_zz_wang_hensel_lifting {doc}
Wang/EEZ: Parallel Hensel lifting algorithm. 

## dmp_zz_wang {doc}

    Factor primitive square-free polynomials in `Z[X]`.

    Given a multivariate polynomial `f` in `Z[x_1,...,x_n]`, which is
    primitive and square-free in `x_1`, computes factorization of `f` into
    irreducibles over integers.

    The procedure is based on Wang's Enhanced Extended Zassenhaus
    algorithm. The algorithm works by viewing `f` as a univariate polynomial
    in `Z[x_2,...,x_n][x_1]`, for which an evaluation mapping is computed::

                      x_2 -> a_2, ..., x_n -> a_n

    where `a_i`, for `i = 2, \dots, n`, are carefully chosen integers.  The
    mapping is used to transform `f` into a univariate polynomial in `Z[x_1]`,
    which can be factored efficiently using Zassenhaus algorithm. The last
    step is to lift univariate factors to obtain true multivariate
    factors. For this purpose a parallel Hensel lifting procedure is used.

    The parameter ``seed`` is passed to _randint and can be used to seed randint
    (when an integer) or (for testing purposes) can be a sequence of numbers.

    References
    ==========

    .. [1] [Wang78]_
    .. [2] [Geddes92]_

    

## dup_qq_i_factor {doc}
Factor univariate polynomials into irreducibles in `QQ_I[x]`. 

## dup_qq_i_factor#assign:K1 {lead}
Factor in QQ<I>

## dup_zz_i_factor {doc}
Factor univariate polynomials into irreducibles in `ZZ_I[x]`. 

## dup_zz_i_factor#assign:K1 {lead}
First factor in QQ_I

## dup_zz_i_factor#for:fac, i in factors/assign:fac_denom, fac_num {lead}
Extract content

## dmp_qq_i_factor {doc}
Factor multivariate polynomials into irreducibles in `QQ_I[X]`. 

## dmp_qq_i_factor#assign:K1 {lead}
Factor in QQ<I>

## dmp_zz_i_factor {doc}
Factor multivariate polynomials into irreducibles in `ZZ_I[X]`. 

## dmp_zz_i_factor#assign:K1 {lead}
First factor in QQ_I

## dmp_zz_i_factor#for:fac, i in factors/assign:fac_denom, fac_num {lead}
Extract content

## dup_ext_factor {doc}
Factor univariate polynomials over algebraic number fields. 

## dmp_ext_factor {doc}
Factor multivariate polynomials over algebraic number fields. 

## dup_gf_factor {doc}
Factor univariate polynomials over finite fields. 

## dmp_gf_factor {doc}
Factor multivariate polynomials over finite fields. 

## dup_factor_list {doc}
Factor univariate polynomials into irreducibles in `K[x]`. 

## dup_factor_list_include {doc}
Factor univariate polynomials into irreducibles in `K[x]`. 

## dmp_factor_list {doc}
Factor multivariate polynomials into irreducibles in `K[X]`. 

## dmp_factor_list_include {doc}
Factor multivariate polynomials into irreducibles in `K[X]`. 

## dup_irreducible_p {doc}

    Returns ``True`` if a univariate polynomial ``f`` has no factors
    over its domain.
    

## dmp_irreducible_p {doc}

    Returns ``True`` if a multivariate polynomial ``f`` has no factors
    over its domain.
    
