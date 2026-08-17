---
style: plain
---

## <module> {doc}
Tools for manipulating of large commutative expressions. 

## _monotonic_sign#assign:free {lead}
univariate polynomial

## _monotonic_sign#assign:c, a {lead}
multivariate

## _monotonic_sign#if:not a.is_polynomial()/assign:n, d {lead}
F/A or A/F where A is a number and F is a signed, rational monomial

## _monotonic_sign#if:not a.is_polynomial()/elif:c/if:not any(p for p in a.atoms(Pow) if not p.is_number) and (a.is_nonpositive or a.is_nonnegative) {lead}
signed linear expression

## decompose_power#if:exp.is_Number/else/if:exp is S.NegativeOne/elif:exp is not S.One/assign:tail {lead}
todo: after dropping python 3.7 support, use overload and Literal
 in as_coeff_Mul to make exp Rational, and remove these 2 ignores

## decompose_power_rat {doc}

    Decompose power into symbolic base and rational exponent.

    

## Factors {doc}
Efficient representation of ``f_1*f_2*...*f_n``.

## Factors.__init__ {trail}
Factors

## Factors.__init__#if:isinstance(factors, Factors)/elif:isinstance(factors, Number)/if:n is not S.One/if:n.is_Float or n.is_Integer or n is S.Infinity/elif:n.is_Rational/if:n.p != 1 {lead}
since we're processing Numbers, the denominator is
stored with a negative exponent; all other factors
are left .

## Factors.__init__#if:isinstance(factors, Factors)/elif:isinstance(factors, Expr)/for:f in list(factors.keys()) {lead}
Handle all rational Coefficients

## Factors.__init__#if:isinstance(factors, Factors)/else/assign:factors {trail}
/!\ should be dict-like

## Factors.__init__#if:isinstance(factors, Factors)/else/assign:handle {lead}
tidy up -/+1 and I exponents if Rational

## Factors.__init__#if:isinstance(factors, Factors)/else/if:handle/if:i1 is not S.One/for:a in i1.args if i1.is_Mul else [i1] {trail}
at worst, -1.0*I*(-1)**e

## Factors.__hash__ {trail}
Factors

## Factors.__repr__ {trail}
Factors

## Factors.is_zero {trail}
Factors

## Factors.is_one {trail}
Factors

## Factors.as_expr {trail}
Factors

## Factors.mul {trail}
Factors

## Factors.normal {doc}
Return ``self`` and ``other`` with ``gcd`` removed from each.
        The only differences between this and method ``div`` is that this
        is 1) optimized for the case when there are few factors in common and
        2) this does not raise an error if ``other`` is zero.

        See Also
        ========
        div

        

## Factors.normal#for:factor, self_exp in self.factors.items()/if:not exp/else/if:r is not None/if:r/else {trail}
should be handled already

## Factors.div {trail}
Factors

## Factors.div#for:factor, exp in other.factors.items()/if:factor in quo/if:_isnumber(d)/else/if:r is not None/if:r/else {trail}
should be handled already

## Factors.quo {trail}
Factors

## Factors.rem {trail}
Factors

## Factors.pow {trail}
Factors

## Factors.gcd {trail}
Factors

## Factors.lcm {trail}
Factors

## Factors.__mul__ {trail}
Factors

## Factors.__divmod__ {trail}
Factors

## Factors.__truediv__ {trail}
Factors

## Factors.__mod__ {trail}
Factors

## Factors.__pow__ {trail}
Factors

## Factors.__eq__ {trail}
Factors

## Factors.__ne__ {trail}
Factors

## Term {doc}
Efficient representation of ``coeff*(numer/denom)``. 

## Term.__init__ {trail}
Term

## Term.__hash__ {trail}
Term

## Term.__repr__ {trail}
Term

## Term.as_expr {trail}
Term

## Term.mul {trail}
Term

## Term.inv {trail}
Term

## Term.quo {trail}
Term

## Term.pow {trail}
Term

## Term.gcd {trail}
Term

## Term.lcm {trail}
Term

## Term.__mul__ {trail}
Term

## Term.__truediv__ {trail}
Term

## Term.__pow__ {trail}
Term

## Term.__eq__ {trail}
Term

## Term.__ne__ {trail}
Term

## _gcd_terms {doc}
Helper function for :func:`gcd_terms`.

    Parameters
    ==========

    isprimitive : boolean, optional
        If ``isprimitive`` is True then the call to primitive
        for an Add will be skipped. This is useful when the
        content has already been extrated.

    fraction : boolean, optional
        If ``fraction`` is True then the expression will appear over a common
        denominator, the lcm of all term denominators.
    

## _gcd_terms#if:len(terms) == 0 {lead}
there is some simplification that may happen if we leave this
here rather than duplicate it before the mapping of Term onto
the terms

## gcd_terms.mask {doc}
replace nc portions of each term with a unique Dummy symbols
        and return the replacements to restore them

## gcd_terms#if:addlike/if:isadd {trail}
i.e. an Add

## gcd_terms.handle#if:not isinstance(a, Expr) {lead}
don't treat internal args like terms of an Add

## _factor_sum_int#assign:wrt {lead}
get the wrt variables

## _factor_sum_int#assign:f {lead}
factor out any common terms that are independent of wrt

## factor_terms.do#if:p.is_Add/if:not any(a.as_coeff_Mul()[0].extract_multiplicatively(-1) is None for a in list_args) {lead}
get a common negative (if there) which gcd_terms does not remove

## factor_terms.do#if:p.is_Add/assign:special {lead}
watch out for exp(-(x+2)) which gcd_terms will change to exp(-x-2)

## factor_terms.do#if:p.is_Add/assign:p~1 {lead}
rebuild p not worrying about the order which gcd_terms will fix

## _mask_nc#assign:name {post}
Make Dummy() append sequential numbers to the name

## _mask_nc#assign:rep {lead}
identify nc-objects; symbols and other

## _mask_nc#if:len(nc_obj) == 1 and not nc_syms {lead}
If there is only one nc symbol or object, it can be factored regularly
but polys is going to complain, so replace it with a Dummy.

## _mask_nc#assign:nc_obj~2 {lead}
Any remaining nc-objects will be replaced with an nc-Dummy and
identified as an nc-Symbol to watch out for

## factor_nc#if:rep/else/for:i, a in enumerate(args)~1 {lead}
find any commutative gcd term

## factor_nc#if:rep/else/for:i, a in enumerate(args)~2 {lead}
find any noncommutative common prefix

## factor_nc#if:rep/else/for:i, a in enumerate(args)~2/if:not n/if:not args[0][1] {lead}
is there a power that can be extracted?

## factor_nc#if:rep/else/for:i, a in enumerate(args)~3 {lead}
find any noncommutative common suffix

## factor_nc#if:rep/else/for:i, a in enumerate(args)~3/if:not n/if:not args[0][1] {lead}
is there a power that can be extracted?

## factor_nc#if:rep/else/assign:rep1 {lead}
sort the symbols so the Dummys would appear in the same
order as the original symbols, otherwise you may introduce
a factor of -1, e.g. A**2 - B**2) -- {A:y, B:x} --> y**2 - x**2
and the former factors into two terms, (A - B)*(A + B) while the
latter factors into 3 terms, (-1)*(x - y)*(x + y)

## factor_nc._pemexpand {doc}
Expand with the minimal set of hints necessary to check the result.

## factor_nc#if:rep/else/if:new_mid.is_Mul/assign:cfac {lead}
XXX TODO there should be a way to inspect what order the terms
must be in and just select the plausible ordering without
checking permutations

## factor_nc#if:rep/else/return {lead}
mid was an Add that didn't factor successfully
