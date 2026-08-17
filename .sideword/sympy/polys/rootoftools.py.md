---
style: plain
---

## <module> {doc}
Implementation of RootOf class and related tools. 

## _imag_count_of_factor {doc}
Return the number of imaginary roots for irreducible
    univariate polynomial ``f``.
    

## _imag_count_of_factor#assign:even~1 {lead}
update signs

## rootof {doc}
An indexed root of a univariate polynomial.

    Returns either a :obj:`ComplexRootOf` object or an explicit
    expression involving radicals.

    Parameters
    ==========

    f : Expr
        Univariate polynomial.
    x : Symbol, optional
        Generator for ``f``.
    index : int or Integer
    radicals : bool
               Return a radical expression if possible.
    expand : bool
             Expand ``f``.
    

## RootOf {doc}
Represents a root of a univariate polynomial.

    Base class for roots of different kinds of polynomials.
    Only complex roots are currently supported.
    

## RootOf.__new__ {doc}
Construct a new ``CRootOf`` object for ``k``-th root of ``f``.

## ComplexRootOf.__new__ {doc}
 Construct an indexed complex root of a polynomial.

        See ``rootof`` for the parameters.

        The default value of ``radicals`` is ``False`` to satisfy
        ``eval(srepr(expr) == expr``.
        

## ComplexRootOf.__new__#if:not poly.gen.is_Symbol/raise:PolynomialError {lead}
PurePoly(sin(x) + 1) == PurePoly(x + 1) but the roots of
x for each are not the same: issue 8617

## ComplexRootOf._new {doc}
Construct new ``CRootOf`` object from raw data. 

## ComplexRootOf.free_symbols#return {lead}
CRootOf currently only works with univariate expressions
whose poly attribute should be a PurePoly with no free
symbols

## ComplexRootOf._eval_is_real {doc}
Return ``True`` if the root is real. 

## ComplexRootOf._eval_is_imaginary {doc}
Return ``True`` if the root is imaginary. 

## ComplexRootOf._eval_is_imaginary#if:self.index >= len(_reals_cache[self.poly])/return {trail}
all others are on one side or the other

## ComplexRootOf._eval_is_imaginary#return {trail}
XXX is this necessary?

## ComplexRootOf.real_roots {doc}
Get real roots of a polynomial. 

## ComplexRootOf.all_roots {doc}
Get real and complex roots of a polynomial. 

## ComplexRootOf._get_reals_sqf {doc}
Get real root isolating intervals for a square-free factor.

## ComplexRootOf._get_complexes_sqf {doc}
Get complex root isolating intervals for a square-free factor.

## ComplexRootOf._get_reals {doc}
Compute real root isolating intervals for a list of factors. 

## ComplexRootOf._get_complexes {doc}
Compute complex root isolating intervals for a list of factors. 

## ComplexRootOf._reals_sorted {doc}
Make real isolating intervals disjoint and sort roots. 

## ComplexRootOf._refine_imaginary#for:f in ordered(sifted)/if:nimag == 0/for:u, f, k in sifted[f] {lead}
refine until xbounds are neg or pos

## ComplexRootOf._refine_imaginary#for:f in ordered(sifted)/if:nimag == 0/else/assign:potential_imag {lead}
refine until all but nimag xbounds are neg or pos

## ComplexRootOf._refine_complexes {doc}
return complexes such that no bounding rectangles of non-conjugate
        roots would intersect. In addition, assure that neither ay nor by is
        0 to guarantee that non-real roots are distinct from real roots in
        terms of the y-bounds.
        

## ComplexRootOf._refine_complexes#for:i, (u, f, k) in enumerate(complexes)~1 {lead}
get the intervals pairwise-disjoint.
If rectangles were drawn around the coordinates of the bounding
rectangles, no rectangles would intersect after this procedure.

## ComplexRootOf._refine_complexes#assign:complexes {lead}
refine until the x-bounds are unambiguously positive or negative
for non-imaginary roots

## ComplexRootOf._refine_complexes#for:i, (u, f, k) in enumerate(complexes)~2 {lead}
make sure that all y bounds are off the real axis
and on the same side of the axis

## ComplexRootOf._complexes_sorted {doc}
Make complex isolating intervals disjoint and sort roots. 

## ComplexRootOf._complexes_sorted#assign:C, F {lead}
XXX don't sort until you are sure that it is compatible
with the indexing method but assert that the desired state
is not broken

## ComplexRootOf._complexes_sorted#assign:C, F/item:0 {trail}
location of ComplexInterval and factor

## ComplexRootOf._complexes_sorted#for:i in range(1, len(complexes))/if:complexes[i][F] != complexes[i - 1][F]/call:fs.remove {lead}
if this fails the factors of a root were not
contiguous because a discontinuity should only
happen once

## ComplexRootOf._complexes_sorted#for:i, cmplx in enumerate(complexes)/assert:cmplx[C].conj is (i % 2 == 0) {lead}
negative im part (conj=True) comes before
positive im part (conj=False)

## ComplexRootOf._complexes_sorted#assign:cache {lead}
update cache

## ComplexRootOf._complexes_sorted#for:root, currentfactor, _ in complexes {lead}
-- collate

## ComplexRootOf._complexes_sorted#for:currentfactor, root in cache.items() {lead}
-- store

## ComplexRootOf._reals_index {doc}

        Map initial real root index to an index in a factor where
        the root belongs.
        

## ComplexRootOf._complexes_index {doc}

        Map initial complex root index to an index in a factor where
        the root belongs.
        

## ComplexRootOf._count_roots {doc}
Count the number of real or complex roots with multiplicities.

## ComplexRootOf._indexed_root {doc}
Get a root of a composite polynomial by index. 

## ComplexRootOf._indexed_root#if:lazy and len(factors) == 1 and factors[0][1] == 1 {lead}
If the given poly is already irreducible, then the index does not
need to be adjusted, and we can postpone the heavy lifting of
computing and refining isolating intervals until that is needed.

## ComplexRootOf._ensure_reals_init {doc}
Ensure that our poly has entries in the reals cache. 

## ComplexRootOf._ensure_complexes_init {doc}
Ensure that our poly has entries in the complexes cache. 

## ComplexRootOf._real_roots {doc}
Get real roots of a composite polynomial. 

## ComplexRootOf._reset {doc}

        Reset all intervals
        

## ComplexRootOf._all_roots {doc}
Get real and complex roots of a composite polynomial. 

## ComplexRootOf._roots_trivial {doc}
Compute roots in linear, quadratic and binomial cases. 

## ComplexRootOf._preprocess_roots {doc}
Take heroic measures to make ``poly`` compatible with ``CRootOf``.

## ComplexRootOf._postprocess_root {doc}
Return the root if it is trivial or a ``CRootOf`` object. 

## ComplexRootOf._get_roots {doc}
Return postprocessed roots of specified kind. 

## ComplexRootOf._get_roots#assign:d {lead}
get rid of gen and it's free symbol

## ComplexRootOf._get_roots#assign:free_names {lead}
see what others are left and select x or a numbered x
that doesn't clash

## ComplexRootOf.clear_cache {doc}
Reset cache for reals and complexes.

        The intervals used to approximate a root instance are updated
        as needed. When a request is made to see the intervals, the
        most current values are shown. `clear_cache` will reset all
        CRootOf instances back to their original state.

        See Also
        ========

        _reset
        

## ComplexRootOf._get_interval {doc}
Internal function for retrieving isolation interval from cache. 

## ComplexRootOf._set_interval {doc}
Internal function for updating isolation interval in cache. 

## ComplexRootOf._eval_subs#return {lead}
don't allow subs to change anything

## ComplexRootOf.eval_approx {doc}
Evaluate this complex root to the given precision.

        This uses secant method and root bounds are used to both
        generate an initial guess and to check that the root
        returned is valid. If ever the method converges outside the
        root bounds, the bounds will be made smaller and updated.
        

## ComplexRootOf.eval_approx#with:workprec(prec)/while:True/try/assign:root {lead}
without a tolerance, this will return when (to within
the given precision) x_i == x_{i-1}

## ComplexRootOf.eval_approx#with:workprec(prec)/while:True/try/if:self.is_real or self.is_imaginary {lead}
If the (real or complex) root is not in the 'interval',
then keep refining the interval. This happens if findroot
accidentally finds a different root outside of this
interval because our initial estimate 'x0' was not close
enough. It is also possible that the secant method will
get trapped by a max/min in the interval; the root
verification by findroot will raise a ValueError in this
case and the interval will then be tightened -- and
eventually the root will be found.

It is also possible that findroot will not have any
successful iterations to process (in which case it
will fail to initialize a variable that is tested
after the iterations and raise an UnboundLocalError).

## ComplexRootOf.eval_approx#call:self._set_interval {lead}
update the interval so we at least (for this precision or
less) don't have much work to do to recompute the root

## ComplexRootOf._eval_evalf {doc}
Evaluate this complex root to the given precision.

## ComplexRootOf._eval_evalf#return {lead}
all kwargs are ignored

## ComplexRootOf.eval_rational#if:dx/else/assign:rtol {lead}
5 binary (or 2 decimal) digits are needed to ensure that
a given digit is correctly rounded
prec_to_dps(dps_to_prec(n) + 5) - n <= 2 (tested for
n in range(1000000)

## ComplexRootOf.eval_rational#if:dx/else/assign:rtol {trail}
+2 for guard digits

## ComplexRootOf.eval_rational#call:self._set_interval {lead}
update the interval so we at least (for this precision or
less) don't have much work to do to recompute the root

## _eval_is_eq~1#return {lead}
if we use is_eq to check here, we get infinite recurion

## _eval_is_eq~2#if:not rhs.is_number {lead}
CRootOf represents a Root, so if rhs is that root, it should set
the expression to zero *and* it should be in the interval of the
CRootOf instance. It must also be a number that agrees with the
is_real value of the CRootOf instance.

## _eval_is_eq~2#if:z is False {trail}
all roots will make z True but we don't know

## _eval_is_eq~2#if:z is False/return {lead}
whether this is the right root if z is True

## _eval_is_eq~2#assert:None not in s {trail}
this is part of initial refinement

## RootSum {doc}
Represents a sum of all roots of a univariate polynomial. 

## RootSum.__new__ {doc}
Construct a new ``RootSum`` instance of roots of a polynomial.

## RootSum._new {doc}
Construct new raw ``RootSum`` instance. 

## RootSum.new {doc}
Construct new ``RootSum`` instance. 

## RootSum._transform {doc}
Transform an expression to a polynomial. 

## RootSum._is_func_rational {doc}
Check if a lambda is a rational function. 

## RootSum._rational_case {doc}
Handle the rational function case. 
