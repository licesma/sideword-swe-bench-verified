---
style: plain
---

## <module> {doc}

This module implements some special functions that commonly appear in
combinatorial contexts (e.g. in power series); in particular,
sequences of rational numbers such as Bernoulli and Fibonacci numbers.

Factorials, binomial coefficients and related functions are located in
the separate 'factorials' module.


## _sym {lead}
Dummy symbol used for computing polynomial sequences

## carmichael {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Carmichael numbers                               #
                                                                           #
----------------------------------------------------------------------------#

## carmichael.is_carmichael#if:n >= 0/for:i in range(3, n // 2 + 1, 2) {lead}
get divisors

## fibonacci {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Fibonacci numbers                                #
                                                                           #
----------------------------------------------------------------------------#

## lucas {lead}
----------------------------------------------------------------------------#
                                                                           #
                              Lucas numbers                                #
                                                                           #
----------------------------------------------------------------------------#

## tribonacci {lead}
----------------------------------------------------------------------------#
                                                                           #
                            Tribonacci numbers                             #
                                                                           #
----------------------------------------------------------------------------#

## bernoulli {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Bernoulli numbers                                #
                                                                           #
----------------------------------------------------------------------------#

## bernoulli._calc_bernoulli#decorator:staticmethod {lead}
Calculates B_n for positive even n

## bernoulli._calc_bernoulli#for:j in range(1, n//6 + 1)/assign:a~1 {lead}
Avoid computing each binomial coefficient from scratch

## bernoulli._cache {lead}
We implement a specialized memoization scheme to handle each
case modulo 6 separately

## bernoulli.eval#if:n.is_Number/if:n.is_Integer and n.is_nonnegative/if:n.is_zero/elif:sym is None {lead}
Bernoulli numbers

## bernoulli.eval#if:n.is_Number/if:n.is_Integer and n.is_nonnegative/if:n.is_zero/elif:sym is None/if:n > 500 {lead}
Use mpmath for enormous Bernoulli numbers

## bernoulli.eval#if:n.is_Number/if:n.is_Integer and n.is_nonnegative/if:n.is_zero/elif:sym is None/for:i in range(highest_cached + 6, n + 6, 6) {lead}
To avoid excessive recursion when, say, bernoulli(1000) is
requested, calculate and cache the entire sequence ... B_988,
B_994, B_1000 in increasing order

## bernoulli.eval#if:n.is_Number/if:n.is_Integer and n.is_nonnegative/if:n.is_zero/else {lead}
Bernoulli polynomials

## bell {lead}
----------------------------------------------------------------------------#
                                                                           #
                               Bell numbers                                #
                                                                           #
----------------------------------------------------------------------------#

## bell._bell_incomplete_poly {doc}

        The second kind of Bell polynomials (incomplete Bell polynomials).

        Calculated by recurrence formula:

        .. math:: B_{n,k}(x_1, x_2, \dotsc, x_{n-k+1}) =
                \sum_{m=1}^{n-k+1}
                \x_m \binom{n-1}{m-1} B_{n-m,k-1}(x_1, x_2, \dotsc, x_{n-m-k})

        where
            `B_{0,0} = 1;`
            `B_{n,0} = 0; for n \ge 1`
            `B_{0,k} = 0; for k \ge 1`

        

## bell._eval_rewrite_as_Sum#if:not n.is_nonnegative {lead}
Dobinski's formula

## harmonic {lead}
----------------------------------------------------------------------------#
                                                                           #
                             Harmonic numbers                              #
                                                                           #
----------------------------------------------------------------------------#

## harmonic._functions {lead}
Generate one memoized Harmonic number-generating function for each
order and store it in a dictionary

## harmonic._eval_expand_func#if:m == S.One/if:n.is_Rational/assign:p, q {lead}
Expansions for harmonic numbers at general rational arguments (u + p/q)
Split n as u + p/q with p < q

## euler {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Euler numbers                                    #
                                                                           #
----------------------------------------------------------------------------#

## euler.eval#if:m.is_Number/if:m.is_Integer and m.is_nonnegative/if:sym is None {lead}
Euler numbers

## euler.eval#if:m.is_Number/if:m.is_Integer and m.is_nonnegative/if:sym is None/else {lead}
Euler polynomial

## euler.eval#if:m.is_Number/if:m.is_Integer and m.is_nonnegative/if:sym is None/else/if:reim and all(a.is_Float or a.is_Integer for a in reim) and any(a.is_Float for a in reim) {lead}
Evaluate polynomial numerically using mpmath

## euler.eval#if:m.is_Number/if:m.is_Integer and m.is_nonnegative/if:sym is None/else/if:reim and all(a.is_Float or a.is_Integer for a in reim) and any(a.is_Float for a in reim)/assign:prec {lead}
XXX ComplexFloat (#12192) would be nice here, above

## euler.eval#if:m.is_Number/if:m.is_Integer and m.is_nonnegative/if:sym is None/else/assign:m, result {lead}
Construct polynomial symbolically from definition

## catalan {lead}
----------------------------------------------------------------------------#
                                                                           #
                             Catalan numbers                               #
                                                                           #
----------------------------------------------------------------------------#

## catalan._eval_rewrite_as_gamma#return {lead}
The gamma function allows to generalize Catalan numbers to complex n

## genocchi {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Genocchi numbers                                 #
                                                                           #
----------------------------------------------------------------------------#

## genocchi._eval_is_prime#return {lead}
only G_6 = -3 and G_8 = 17 are prime,
but SymPy does not consider negatives as prime
so only n=8 is tested

## _npartition {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Partition numbers                                #
                                                                           #
----------------------------------------------------------------------------#

## partition._partition#for:_n in range(L, n + 1) {lead}
lengthen cache

## partition._partition#for:_n in range(L, n + 1)/while:1/assign:p {trail}
p = pentagonal number: 1, 5, 12, ...

## partition._partition#for:_n in range(L, n + 1)/while:1/assign:gp {trail}
gp = generalized pentagonal: 2, 7, 15, ...

## _MultisetHistogram {lead}
\######################################################################
\##
\## Functions for enumerating partitions, permutations and combinations
\##
\######################################################################

## _multiset_histogram {doc}
Return tuple used in permutation and combination counting. Input
    is a dictionary giving items with counts as values or a sequence of
    items (which need not be sorted).

    The data is stored in a class deriving from tuple so it is easily
    recognized and so it can be converted easily to a list.
    

## _multiset_histogram#if:isinstance(n, dict) {trail}
item: count

## _nP#if:isinstance(n, SYMPY_INTS) {trail}
n different items

## _nP#if:isinstance(n, SYMPY_INTS)/if:k is None {lead}
assert n >= 0

## _nP#if:isinstance(n, SYMPY_INTS)/if:k is None/else/return {lead}
assert k >= 0

## _nP#if:isinstance(n, SYMPY_INTS)/elif:isinstance(n, _MultisetHistogram)/if:k is None/else/assign:tot {lead}
assert k >= 0

## nC#if:isinstance(n, _MultisetHistogram)/if:k is None/elif:k in (1, N - 1) {lead}
assert k >= 0

## _eval_stirling1#if:n == k {lead}
some special values

## _stirling1#assign:row {trail}
for n = 1

## _eval_stirling2#if:n == k {lead}
some special values

## _stirling2#assign:row {trail}
for n = 1

## stirling#assign:n {lead}
TODO: make this a class like bell()

## stirling#if:d/return {lead}
assert k >= d
kind is ignored -- only kind=2 is supported

## stirling#if:d/elif:signed/return {lead}
kind is ignored -- only kind=1 is supported

## _nT {doc}
Return the partitions of ``n`` items into ``k`` parts. This
    is used by ``nT`` for the case when ``n`` is an integer.

## _nT#if:k > n or k < 0 {lead}
really quick exits

## _nT#if:k == 2 {lead}
exits that could be done below but this is quicker

## _nT#if:3*k >= n {lead}
quick exit

## _nT#if:3*k >= n {trail}
or, equivalently, 2*k >= d

## _nT#if:3*k >= n/assign:tot {lead}
all the information needed in this case
will be in the cache needed to calculate
partition(d), so...
update cache

## _nT#if:3*k >= n/if:d - k > 0 {lead}
and correct for values not needed

## _nT#assign:p {lead}
regular exit
nT(n, k) = Sum(nT(n - k, m), (m, 1, k));
calculate needed nT(i, j) values

## _nT#return {lead}
if p[0] were appended to the end of p then the last
k values of p are the nT(n, j) values for 0 < j < k in reverse
order p[-1] = nT(n, 1), p[-2] = nT(n, 2), etc.... Instead of
putting the 1 from p[0] there, however, it is simply added to
the sum below which is valid for 1 < k <= n//2

## nT#if:isinstance(n, SYMPY_INTS)/if:k is None {lead}
n identical items

## nT#if:not isinstance(n, _MultisetHistogram)/try/assign:u {lead}
if n contains hashable items there is some
quick handling that can be done

## nT#if:k == 2 or N == 2 and k is None/if:k is None/assign:rv {trail}
for k == 1

## nT#if:N == n[_ITEMS]/if:k is None {lead}
all distinct

## nT#assign:tot {lead}
MultisetPartitionTraverser does not have a range-limited count
method, so need to enumerate and count

## motzkin {lead}
-----------------------------------------------------------------------------#
                                                                            #
                         Motzkin numbers                                    #
                                                                            #
-----------------------------------------------------------------------------#

## nD#if:big == 1 {trail}
no repetition

## nD#if:big*2 == N/if:nkey == 2 and nval == 1/return {trail}
aaabbb

## nD#if:big*2 == N/if:nkey - 1 == big {trail}
one element repeated

## nD#if:big*2 == N/if:nkey - 1 == big/return/arg:big {trail}
e.g. abc part of abcddd

## nD#if:N < 9 and brute is None or brute/if:s is None {lead}
for all possibilities, this was found to be faster
