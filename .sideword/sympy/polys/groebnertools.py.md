---
style: plain
---

## <module> {doc}
Groebner bases algorithms. 

## groebner {doc}

    Computes Groebner basis for a set of polynomials in `K[X]`.

    Wrapper around the (default) improved Buchberger and the other algorithms
    for computing Groebner bases. The choice of algorithm can be changed via
    ``method`` argument or :func:`setup` from :mod:`sympy.polys.polyconfig`,
    where ``method`` can be either ``buchberger`` or ``f5b``.

    

## _buchberger {doc}

    Computes Groebner basis for a set of polynomials in `K[X]`.

    Given a set of multivariate polynomials `F`, finds another
    set `G`, such that Ideal `F = Ideal G` and `G` is a reduced
    Groebner basis.

    The resulting basis is unique and has monic generators if the
    ground domains is a field. Otherwise the result is non-unique
    but Groebner bases over e.g. integers can be computed (if the
    input polynomials are monic).

    Groebner bases can be used to choose specific generators for a
    polynomial ideal. Because these bases are unique you can check
    for ideal equality by comparing the Groebner bases.  To see if
    one polynomial lies in an ideal, divide by the elements in the
    base and see if the remainder vanishes.

    They can also be used to solve systems of polynomial equations
    as,  by choosing lexicographic ordering,  you can eliminate one
    variable at a time, provided that the ideal is zero-dimensional
    (finite number of solutions).

    Notes
    =====

    Algorithm used: an improved version of Buchberger's algorithm
    as presented in T. Becker, V. Weispfenning, Groebner Bases: A
    Computational Approach to Commutative Algebra, Springer, 1993,
    page 232.

    References
    ==========

    .. [1] [Bose03]_
    .. [2] [Giovini91]_
    .. [3] [Ajwa95]_
    .. [4] [Cox97]_

    

## _buchberger.select#assign:pr {lead}
normal selection strategy
select the pair with minimum LCM(LM(f), LM(g))

## _buchberger.update#assign:h {lead}
update G using the set of critical pairs B and h
[BW] page 230

## _buchberger.update#assign:C {lead}
filter new pairs (h, g), g in G

## _buchberger.update#while:C/assign:ig {lead}
select a pair (h, g) by popping an element from C

## _buchberger.update.lcm_divides#assign:m {lead}
LCM(LM(h), LM(p)) divides LCM(LM(h), LM(g))

## _buchberger.update#while:C/if:monomial_mul(mh, mg) == LCMhg or ( not any(lcm_divides(ipx) for ipx in C) and not any(lcm_divides(pr[1]) for pr in D)) {lead}
HT(h) and HT(g) disjoint: mh*mg == LCMhg

## _buchberger.update#while:D/assign:ih, ig {lead}
select h, g from D (h the same as above)

## _buchberger.update#assign:B_new~1 {lead}
filter old pairs

## _buchberger.update#while:B/assign:ig1, ig2 {lead}
select g1, g2 from B (-> CP)

## _buchberger.update#while:B/if:not monomial_div(LCM12, mh) or monomial_lcm(mg1, mh) == LCM12 or monomial_lcm(mg2, mh) == LCM12 {lead}
if HT(h) does not divide lcm(HT(g1), HT(g2))

## _buchberger.update#assign:G_new {lead}
filter polynomials

## _buchberger.update#return/item:G_new {post}
end of update ################################

## _buchberger#assign:f1 {lead}
replace f with a reduced list of initial polynomials; see [BW] page 203

## _buchberger#assign:I {trail}
ip = I[p]; p = f[ip]

## _buchberger#assign:F {trail}
set of indices of polynomials

## _buchberger#assign:G {trail}
set of indices of intermediate would-be Groebner basis

## _buchberger#assign:CP {trail}
set of pairs of indices of critical pairs

## _buchberger#while:F {lead}
\####################################
algorithm GROEBNERNEWS2 in [BW] page 232

## _buchberger#while:F/assign:h {lead}
select p with minimum monomial according to the monomial ordering

## _buchberger#assign:reductions_to_zero {lead}
count the number of critical pairs which reduce to zero

## _buchberger#while:CP/assign:G1 {lead}
ordering divisors is on average more efficient [Cox] page 111

## _buchberger#assign:Gr~1 {lead}
\#####################################
now G is a Groebner basis; reduce it

## _buchberger#assign:Gr~3 {lead}
order according to the monomial ordering

## spoly {doc}

    Compute LCM(LM(p1), LM(p2))/LM(p1)*p1 - LCM(LM(p1), LM(p2))/LM(p2)*p2
    This is the S-poly provided p1 and p2 are monic
    

## Sign {lead~1}
F5B

## Sign {lead~2}
convenience functions

## sig_cmp {lead}
signature functions

## sig_cmp {doc}

    Compare two signatures by extending the term order to K[X]^n.

    u < v iff
        - the index of v is greater than the index of u
    or
        - the index of v is equal to the index of u and u[0] < v[0] w.r.t. order

    u > v otherwise
    

## sig_cmp#if:u[1] == v[1]/if:order(u[0]) < order(v[0]) {lead}
if u[0] == v[0]:
   return 0

## sig_key {doc}

    Key for comparing two signatures.

    s = (m, k), t = (n, l)

    s < t iff [k > l] or [k == l and m < n]
    s > t otherwise
    

## sig_mult {doc}

    Multiply a signature by a monomial.

    The product of a signature (m, i) and a monomial n is defined as
    (m * t, i).
    

## lbp_sub {lead}
labeled polynomial functions

## lbp_sub {doc}

    Subtract labeled polynomial g from f.

    The signature and number of the difference of f and g are signature
    and number of the maximum of f and g, w.r.t. lbp_cmp.
    

## lbp_mul_term {doc}

    Multiply a labeled polynomial with a term.

    The product of a labeled polynomial (s, p, k) by a monomial is
    defined as (m * s, m * p, k).
    

## lbp_cmp {doc}

    Compare two labeled polynomials.

    f < g iff
        - Sign(f) < Sign(g)
    or
        - Sign(f) == Sign(g) and Num(f) > Num(g)

    f > g otherwise
    

## lbp_cmp#if:Sign(f) == Sign(g)/if:Num(f) > Num(g) {post}
if Num(f) == Num(g):
   return 0

## lbp_key {doc}

    Key for comparing two labeled polynomials.
    

## critical_pair {lead}
algorithm and helper functions

## critical_pair {doc}

    Compute the critical pair corresponding to two labeled polynomials.

    A critical pair is a tuple (um, f, vm, g), where um and vm are
    terms such that um * f - vm * g is the S-polynomial of f and g (so,
    wlog assume um * f > vm * g).
    For performance sake, a critical pair is represented as a tuple
    (Sign(um * f), um, f, Sign(vm * g), vm, g), since um * f creates
    a new, relatively expensive object in memory, whereas Sign(um *
    f) and um are lightweight and f (in the tuple) is a reference to
    an already existing object in memory.
    

## critical_pair#assign:fr {lead}
The full information is not needed (now), so only the product
with the leading term is considered:

## critical_pair#if:lbp_cmp(fr, gr) == -1 {lead}
return in proper order, such that the S-polynomial is just
u_first * f_first - u_second * f_second:

## cp_cmp {doc}

    Compare two critical pairs c and d.

    c < d iff
        - lbp(c[0], _, Num(c[2]) < lbp(d[0], _, Num(d[2])) (this
        corresponds to um_c * f_c and um_d * f_d)
    or
        - lbp(c[0], _, Num(c[2]) >< lbp(d[0], _, Num(d[2])) and
        lbp(c[3], _, Num(c[5])) < lbp(d[3], _, Num(d[5])) (this
        corresponds to vm_c * g_c and vm_d * g_d)

    c > d otherwise
    

## cp_cmp#if:r == 0/if:r == -1 {post}
if r == 0:
   return 0

## cp_key {doc}

    Key for comparing critical pairs.
    

## s_poly {doc}

    Compute the S-polynomial of a critical pair.

    The S-polynomial of a critical pair cp is cp[1] * cp[2] - cp[4] * cp[5].
    

## is_rewritable_or_comparable {doc}

    Check if a labeled polynomial is redundant by checking if its
    signature and number imply rewritability or comparability.

    (sign, num) is comparable if there exists a labeled polynomial
    h in B, such that sign[1] (the index) is less than Sign(h)[1]
    and sign[0] is divisible by the leading monomial of h.

    (sign, num) is rewritable if there exists a labeled polynomial
    h in B, such thatsign[1] is equal to Sign(h)[1], num < Num(h)
    and sign[0] is divisible by Sign(h)[0].
    

## is_rewritable_or_comparable#for:h in B/if:sign[1] < Sign(h)[1] {lead}
comparable

## is_rewritable_or_comparable#for:h in B/if:sign[1] == Sign(h)[1] {lead}
rewritable

## f5_reduce#while:True/for:h in B/if:Polyn(h)/if:monomial_divides(Polyn(h).LM, Polyn(f).LM)/if:sig_cmp(sig_mult(Sign(h), t[0]), Sign(f), order) < 0/assign:hp {lead}
The following check need not be done and is in general slower than without.
if not is_rewritable_or_comparable(Sign(gp), Num(gp), B):

## _f5b {doc}

    Computes a reduced Groebner basis for the ideal generated by F.

    f5b is an implementation of the F5B algorithm by Yao Sun and
    Dingkang Wang. Similarly to Buchberger's algorithm, the algorithm
    proceeds by computing critical pairs, computing the S-polynomial,
    reducing it and adjoining the reduced S-polynomial if it is not 0.

    Unlike Buchberger's algorithm, each polynomial contains additional
    information, namely a signature and a number. The signature
    specifies the path of computation (i.e. from which polynomial in
    the original basis was it derived and how), the number says when
    the polynomial was added to the basis.  With this information it
    is (often) possible to decide if an S-polynomial will reduce to
    0 and can be discarded.

    Optimizations include: Reducing the generators before computing
    a Groebner basis, removing redundant critical pairs when a new
    polynomial enters the basis and sorting the critical pairs and
    the current basis.

    Once a Groebner basis has been found, it gets reduced.

    References
    ==========

    .. [1] Yao Sun, Dingkang Wang: "A New Proof for the Correctness of F5
           (F5-Like) Algorithm", http://arxiv.org/abs/1004.0084 (specifically
           v4)

    .. [2] Thomas Becker, Volker Weispfenning, Groebner bases: A computational
           approach to commutative algebra, 1993, p. 203, 216
    

## _f5b#assign:B~1 {lead}
reduce polynomials (like in Mario Pernici's implementation) (Becker, Weispfenning, p. 203)

## _f5b#assign:B~2 {lead}
basis

## _f5b#assign:CP {lead}
critical pairs

## _f5b#while:len(CP)/if:is_rewritable_or_comparable(cp[0], Num(cp[2]), B) {lead}
discard redundant critical pairs:

## _f5b#while:len(CP)/if:Polyn(p)/assign:indices {lead}
remove old critical pairs, that become redundant when adding p:

## _f5b#while:len(CP)/if:Polyn(p)/for:g in B {lead}
only add new critical pairs that are not made redundant by p:

## _f5b#while:len(CP)/if:Polyn(p)/call:CP.sort {lead}
sort (other sorting methods/selection strategies were not as successful)

## _f5b#while:len(CP)/if:Polyn(p)/assign:m {lead}
insert p into B:

## _f5b#while:len(CP)/if:Polyn(p)/assign:k {post}
print(len(B), len(CP), "%d critical pairs removed" % len(indices))

## _f5b#assign:H~1 {lead}
reduce Groebner basis:

## red_groebner {doc}

    Compute reduced Groebner basis, from BeckerWeispfenning93, p. 216

    Selects a subset of generators, that already generate the ideal
    and computes a reduced Groebner basis for them.
    

## red_groebner.reduction {doc}

        The actual reduction algorithm.
        

## red_groebner#return {lead}
Becker, Weispfenning, p. 217: H is Groebner basis of the ideal generated by G.

## is_groebner {doc}

    Check if G is a Groebner basis.
    

## is_minimal {doc}

    Checks if G is a minimal Groebner basis.
    

## is_reduced {doc}

    Checks if G is a reduced Groebner basis.
    

## groebner_lcm {doc}

    Computes LCM of two polynomials using Groebner bases.

    The LCM is computed as the unique generator of the intersection
    of the two ideals generated by `f` and `g`. The approach is to
    compute a Groebner basis with respect to lexicographic ordering
    of `t*f` and `(1 - t)*g`, where `t` is an unrelated variable and
    then filtering out the solution that doesn't contain `t`.

    References
    ==========

    .. [1] [Cox97]_

    

## groebner_gcd {doc}
Computes GCD of two polynomials using Groebner bases. 
