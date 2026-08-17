---
style: plain
---

## _symbols_cache {lead}
name -> [] of symbols

## _symbols {lead}
NB @cacheit is not convenient here

## _symbols {doc}
get vector of symbols local to this module

## heurisch_wrapper#assign:slns~1 {lead}
We consider each denominator in the expression, and try to find
cases where one or more symbolic denominator might be zero. The
conditions for these cases are stored in the list slns.

Since denoms returns a set we use ordered. This is important because the
ordering of slns determines the order of the resulting Piecewise so we
need a deterministic order here to make the output deterministic.

## heurisch_wrapper#assign:slns0 {lead}
Remove the solutions corresponding to poles in the original expression.

## heurisch_wrapper#assign:pairs {lead}
For each case listed in the list slns, we reevaluate the integral.

## heurisch_wrapper#if:len(pairs) == 1 {lead}
If there is one condition, put the generic case first. Otherwise,
doing so may lead to longer Piecewise formulas

## BesselTable {doc}

    Derivatives of Bessel functions of orders n and n-1
    in terms of each other.

    See the docstring of DiffCache.
    

## DiffCache {doc}

    Store for derivatives of expressions.

    Explanation
    ===========

    The standard form of the derivative of a Bessel function of order n
    contains two Bessel functions of orders n-1 and n+1, respectively.
    Such forms cannot be used in parallel Risch algorithm, because
    there is a linear recurrence relation between the three functions
    while the algorithm expects that functions and derivatives are
    represented in terms of algebraically independent transcendentals.

    The solution is to take two of the functions, e.g., those of orders
    n and n-1, and to express the derivatives in terms of the pair.
    To guarantee that the proper form is used the two derivatives are
    cached as soon as one is encountered.

    Derivatives of other functions are also cached at no extra cost.
    All derivatives are with respect to the same variable `x`.
    

## heurisch#if:_try_heurisch is not True {lead}
There are some functions that Heurisch cannot currently handle,
so do not even try.
Set _try_heurisch=True to skip this check

## heurisch#if:hints is not None/if:not hints/for:g in set(terms) {trail}
using copy of terms

## heurisch#if:hints is not None/if:not hints/for:g in set(terms)/if:g.is_Function/if:isinstance(g, li)/if:M is not None/call:terms.add/arg:x*(li(M[a]*x**M[b]) - (M[a]*x**M[b])**(-1/M[b])*Ei((M[b]+1)*log(M[a]*x**M[b])/M[b])) {post}
terms.add( x*(li(M[a]*x**M[b]) - (x**M[b])**(-1/M[b])*Ei((M[b]+1)*log(M[a]*x**M[b])/M[b])) )
terms.add( x*(li(M[a]*x**M[b]) - x*Ei((M[b]+1)*log(M[a]*x**M[b])/M[b])) )
terms.add( li(M[a]*x**M[b]) - Ei((M[b]+1)*log(M[a]*x**M[b])/M[b]) )

## heurisch#if:hints is not None/if:not hints/for:g in set(terms)/if:g.is_Function/if:isinstance(g, li)/elif:isinstance(g, exp)/if:M is not None~1/if:M[a].is_positive/else {trail}
M[a].is_negative or unknown

## heurisch#if:hints is not None/if:not hints/for:g in set(terms)/if:g.is_Function/elif:g.is_Pow/if:g.exp.is_Rational and g.exp.q == 2/if:M is not None and M[b].is_positive~2/if:M[a].is_positive/assign:dcache.cache[F] {trail}
hack: F.diff(x) doesn't automatically simplify to f

## heurisch#for:g in set(terms) {trail}
using copy of terms

## heurisch#assign:V {lead~1}
XXX: The commented line below makes heurisch more deterministic wrt
PYTHONHASHSEED and the iteration order of sets. There are other places
where sets are iterated over but this one is possibly the most important.
Theoretically the order here should not matter but different orderings
can expose potential bugs in the different code paths so potentially it
is better to keep the non-determinism.

terms = list(ordered(terms))

## heurisch#assign:V {lead~2}
TODO: caching is significant factor for why permutations work at all. Change this.

## heurisch#assign:mapping {lead~1}
sort mapping expressions from largest to smallest (last is always x).

## heurisch#assign:mapping {lead~2}


## heurisch#assign:mapping/arg:reversed(list(zip(*ordered( [(a[0].as_independent(x)[1], a) for a in zip(terms, V)])))[1])/arg:list(zip(*ordered( [(a[0].as_independent(x)[1], a) for a in zip(terms, V)])))[1]/arg:zip(*ordered( [(a[0].as_independent(x)[1], a) for a in zip(terms, V)]))/arg:*ordered( [(a[0].as_independent(x)[1], a) for a in zip(terms, V)])/arg:[(a[0].as_independent(x)[1], a) for a in zip(terms, V)] {trail}


## heurisch#assign:rev_mapping {trail}


## heurisch#if:mappings is None {trail}


## heurisch#if:mappings is None/assert:mapping[-1][0] == x {lead}
optimizing the number of permutations of mapping              #

## heurisch#if:mappings is None/assert:mapping[-1][0] == x {trail}
if not, find it and correct this comment

## heurisch#assign:a, b, c {lead}
--- definitions for _integrate

## heurisch._integrate#for:poly in ordered(irreducibles)/if:y/if:x.has(I) or y.has(I)/continue {trail}
nontrivial x + I*y

## heurisch._integrate#while:pairs/if:(x, -y) in pairs/if:y.could_extract_minus_sign() {lead}
Choosing b with no minus sign

## heurisch._integrate#for:poly, b in reversed(list(zip(ordered(irreducibles), B))) {lead}
Note: the ordering matters here

## heurisch._integrate#assign:candidate {lead}
TODO: Currently it's better to use symbolic expressions here instead
of rational functions, because it's simpler and FracElement doesn't
give big speed improvement yet. This is because cancellation is slow
due to slow polynomial GCD algorithms. If this gets improved then
revise this code.

## heurisch._integrate#assign:syms {lead}
Rewrite raw_numer as a polynomial in K[coeffs][V] where K is a field
that we have to determine. We can't use simply atoms() because log(3),
sqrt(y) and similar expressions can appear, leading to non-trivial
domains.

## heurisch._integrate.find_non_syms#if:expr.is_Integer or expr.is_Rational/pass {trail}
ignore trivial numbers

## heurisch._integrate.find_non_syms#if:expr.is_Integer or expr.is_Rational/elif:expr in syms/pass {trail}
ignore variables

## heurisch._integrate.find_non_syms#if:expr.is_Integer or expr.is_Rational/else/raise:PolynomialError {lead}
TODO: Non-polynomial expression. This should have been
filtered out at an earlier stage.

## heurisch#if:not more_free/assign:solution {lead}
all free generators are identified in V
