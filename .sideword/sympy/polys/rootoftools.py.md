---
style: numpy
---

## <module> {doc}
Implementation of RootOf class and related tools. 

## rootof {doc}
An indexed root of a univariate polynomial.

    Returns either a ``ComplexRootOf`` object or an explicit
    expression involving radicals.

    Parameters
    ----------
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

## ComplexRootOf {doc}
Represents an indexed complex root of a polynomial.

    Roots of a univariate polynomial separated into disjoint
    real or complex intervals and indexed in a fixed order.
    Currently only rational coefficients are allowed.
    Can be imported as ``CRootOf``.
    

## ComplexRootOf.__new__ {doc}
 Construct an indexed complex root of a polynomial.

        See ``rootof`` for the parameters.

        The default value of ``radicals`` is ``False`` to satisfy
        ``eval(srepr(expr) == expr``.
        

## ComplexRootOf._new {doc}
Construct new ``CRootOf`` object from raw data. 

## ComplexRootOf.free_symbols#return {lead}
CRootOf currently only works with univariate expressions and although
the poly attribute is often a PurePoly, sometimes it is a Poly. In
either case no free symbols should be reported.

## ComplexRootOf._eval_is_real {doc}
Return ``True`` if the root is real. 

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

## ComplexRootOf._separate_imaginary_from_complex.is_imag {doc}

            return True if all roots are imaginary (ax**2 + b)
            return False if no roots are imaginary
            return None if 2 roots are imaginary (ax**N

## ComplexRootOf._separate_imaginary_from_complex.is_imag#if:f.length() == 2/if:deg == 2/return {trail}
both imag

## ComplexRootOf._separate_imaginary_from_complex.is_imag#if:f.length() == 2/if:deg == 2/elif:_ispow2(deg)/if:f.LC()*f.TC() < 0/return {trail}
2 are imag

## ComplexRootOf._separate_imaginary_from_complex.is_imag#return {trail}
none are imag

## ComplexRootOf._separate_imaginary_from_complex#assign:sifted {lead}
separate according to the function

## ComplexRootOf._separate_imaginary_from_complex#for:f in sifted/while:True/assign:i {lead}
the non-imaginary ones will be on one side or the other
of the y-axis

## ComplexRootOf._separate_imaginary_from_complex#for:f in sifted/while:True/for:i, (u, f, k) in enumerate(mixed) {lead}
refine

## ComplexRootOf._refine_complexes {doc}
return complexes such that no bounding rectangles of non-conjugate
        roots would intersect if slid horizontally or vertically/
        

## ComplexRootOf._refine_complexes#while:complexes {trail}
break when all are distinct

## ComplexRootOf._refine_complexes#while:complexes/for:i, (u, f, k) in enumerate(complexes) {lead}
get the intervals pairwise-disjoint.
If rectangles were drawn around the coordinates of the bounding
rectangles, no rectangles would intersect after this procedure.

## ComplexRootOf._refine_complexes#while:complexes/assign:N {lead}
Although there are no intersecting rectangles, a given rectangle
might intersect another when slid horizontally. We have to refine
intervals until this is not true so we can sort the roots
unambiguously. Since complex roots come in conjugate pairs, we
will always have 2 rectangles above each other but we should not
have more than that.

## ComplexRootOf._refine_complexes#while:complexes/assign:uu {lead}
check x (real) parts: there must be N + 1 disjoint x ranges, i.e.
the first one must be different from N others

## ComplexRootOf._refine_complexes#while:complexes/if:sum([u[1] <= v[0] or v[1] <= u[0] for v in uu]) < N/for:i, (u, f, k) in enumerate(complexes) {lead}
refine

## ComplexRootOf._refine_complexes#while:complexes/if:sum([u[1] <= v[0] or v[1] <= u[0] for v in uu]) < N/else/break {lead}
intervals with identical x-values have disjoint y-values or
else they would not be disjoint so there is no need for
further checks

## ComplexRootOf._complexes_sorted {doc}
Make complex isolating intervals disjoint and sort roots. 

## ComplexRootOf._complexes_sorted#assign:imag, complexes {lead}
imaginary roots can cause a problem in terms of sorting since
their x-intervals will never refine as distinct from others
so we handle them separately

## ComplexRootOf._complexes_sorted.key {lead}
sort imaginary roots

## ComplexRootOf._complexes_sorted.key {doc}
return, for ax**n+b, +/-root(abs(b/a), b) according to the
            apparent sign of the imaginary interval, e.g. if the interval
            were (0, 3) the positive root would be returned.
            

## ComplexRootOf._complexes_sorted#if:complexes {lead}
sort complexes and combine with imag

## ComplexRootOf._complexes_sorted#if:complexes/assign:complexes~1 {lead}
key is (x1, y1) e.g. (1, 2)x(3, 4) -> (1,3)

## ComplexRootOf._complexes_sorted#if:complexes/for:i, c in enumerate(reversed(complexes)) {lead}
find insertion point for imaginary

## ComplexRootOf._complexes_sorted#for:root, factor, _ in complexes {lead}
update cache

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

## ComplexRootOf._real_roots {doc}
Get real roots of a composite polynomial. 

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

## ComplexRootOf._get_interval {doc}
Internal function for retrieving isolation interval from cache. 

## ComplexRootOf._set_interval {doc}
Internal function for updating isolation interval in cache. 

## ComplexRootOf._eval_subs#return {lead}
don't allow subs to change anything

## ComplexRootOf._eval_evalf {doc}
Evaluate this complex root to the given precision. 

## ComplexRootOf._eval_evalf#with:workprec(prec)/if:not self.is_real/assign:ay {lead}
For complex intervals, we need to keep refining until the
imaginary interval is disjunct with other roots, that is,
until both ends get refined.

## ComplexRootOf._eval_evalf#with:workprec(prec)/while:True/if:self.is_real/else/if:ax == bx and ay == by/assign:deg {lead}
the sign of the imaginary part will be assigned
according to the desired index using the fact that
roots are sorted with negative imag parts coming
before positive (and all imag roots coming after real
roots)

## ComplexRootOf._eval_evalf#with:workprec(prec)/while:True/if:self.is_real/else/if:ax == bx and ay == by/assign:i {trail}
a positive attribute after creation

## ComplexRootOf._eval_evalf#with:workprec(prec)/while:True/try/if:self.is_real {lead}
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

## ComplexRootOf._eval_Eq#if:type(self) == type(other) {lead}
CRootOf represents a Root, so if other is that root, it should set
the expression to zero *and* it should be in the interval of the
CRootOf instance. It must also be a number that agrees with the
is_real value of the CRootOf instance.

## ComplexRootOf._eval_Eq#if:z is False {trail}
all roots will make z True but we don't know

## ComplexRootOf._eval_Eq#assign:z~1/arg:self.expr.free_symbols.pop() {post}
whether this is the right root if z is True

## ComplexRootOf._eval_Eq#while:any(need) {lead}
make sure it would be distinct from others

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
Check if a lambda is areational function. 

## RootSum._rational_case {doc}
Handle the rational function case. 

## bisect#while:b - a > tol/if:fc == 0/return {trail}
We need to make sure f(c) is not zero below
