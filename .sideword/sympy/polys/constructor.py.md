---
style: plain
---

## <module> {doc}
Tools for constructing domains for expressions. 

## _construct_simple {doc}
Handle simple domains, e.g.: ZZ, QQ, RR and algebraic domains. 

## _construct_simple#for:coeff in coeffs {lead}
XXX: add support for a + b*I coefficients

## _construct_simple#for:coeff in coeffs/if:coeff.is_Rational/elif:coeff.is_Float/if:not algebraics/else/return {lead}
there are both reals and algebraics -> EX

## _construct_simple#for:coeff in coeffs/if:coeff.is_Rational/elif:is_algebraic(coeff)/if:not reals/else/return {lead}
there are both algebraics and reals -> EX

## _construct_simple#for:coeff in coeffs/if:coeff.is_Rational/else/return {lead}
this is a composite domain, e.g. ZZ[X], EX

## _construct_simple#if:algebraics/else/if:reals/assign:max_prec {lead}
Use the maximum precision of all coefficients for the RR's
precision

## _construct_algebraic {doc}
We know that coefficients are algebraic so construct the extension. 

## _construct_composite {doc}
Handle composite domains, e.g.: ZZ[X], QQ[X], ZZ(X), QQ(X). 

## _construct_composite#assign:polys, gens/arg:numers + denoms {trail}
XXX: sorting

## _construct_composite#if:opt.composite is None/if:any(gen.is_number and gen.is_algebraic for gen in gens)/return {trail}
generators are number-like so lets better use EX

## _construct_composite#if:opt.composite is None/for:gen in gens/if:all_symbols & symbols/return {trail}
there could be algebraic relations between generators

## _construct_expression {doc}
The last resort case, i.e. use the expression domain. 

## construct_domain {doc}
Construct a minimal domain for the list of coefficients. 
