---
style: plain
---

## <module> {doc}
 This module contains various functions that are special cases
    of incomplete gamma functions. It should probably be renamed. 

## real_to_real_as_real_imag {lead~1}
TODO series expansions
TODO see the "Note:" in Ei

## real_to_real_as_real_imag {lead~2}
Helper function

## erf {lead}
\##############################################################################
\############################### ERROR FUNCTION ###############################
\##############################################################################

## erf.inverse {doc}

        Returns the inverse of this function.

        

## erf.eval#if:isinstance(arg, erf2inv) and arg.args[0].is_zero {lead}
Only happens with unevaluated erf2inv

## erf.eval#assign:t {lead}
Try to pull out factors of I

## erf.eval#if:arg.could_extract_minus_sign() {lead}
Try to pull out factors of -1

## erf._eval_aseries#if:point in [S.Infinity, S.NegativeInfinity]/assign:ex {trail}
as x->1/x for aseries

## erfc.inverse {doc}

        Returns the inverse of this function.

        

## erfc.eval#assign:t {lead}
Try to pull out factors of I

## erfc.eval#if:arg.could_extract_minus_sign() {lead}
Try to pull out factors of -1

## erfi.eval#if:z.could_extract_minus_sign() {lead}
Try to pull out factors of -1

## erfi.eval#assign:nz {lead}
Try to pull out factors of I

## erfi.eval#if:nz is not None/if:isinstance(nz, erf2inv) and nz.args[0].is_zero {lead}
Only happens with unevaluated erf2inv

## erf2.eval#assign:sign_x {lead}
Try to pull out -1 factor

## erfinv.inverse {doc}

        Returns the inverse of this function.

        

## erfinv.eval#assign:nz {lead}
Try to pull out factors of -1

## erfcinv.inverse {doc}

        Returns the inverse of this function.

        

## Ei {lead}
\##############################################################################
\################### EXPONENTIAL INTEGRALS ####################################
\##############################################################################

## Ei._eval_rewrite_as_uppergamma#return {lead}
XXX this does not currently work usefully because uppergamma
    immediately turns into expint

## Ei._eval_rewrite_as_li#return {lead}
TODO:
Actually it only holds that:
 Ei(z) = li(exp(z))
for -pi < imag(z) <= pi

## expint.eval#assign:z, n {lead}
Extract branching information. This can be deduced from what is
explained in lowergamma.eval().

## expint._eval_rewrite_as_Ei#if:nu == 1/elif:nu.is_Integer and nu > 1/assign:x {lead}
DLMF, 8.19.7

## li._eval_conjugate#if:not z.is_extended_negative {lead}
Exclude values on the branch cut (-oo, 0)

## TrigonometricIntegral {lead}
\##############################################################################
\################### TRIGONOMETRIC INTEGRALS ##################################
\##############################################################################

## TrigonometricIntegral {doc}
 Base class for trigonometric integrals. 

## TrigonometricIntegral._eval_nseries#assign:n {lead}
NOTE this is fairly inefficient

## Si._eval_rewrite_as_expint#return {lead}
XXX should we polarify z?

## Si._eval_aseries#if:point is S.Infinity {lead}
Expansion at oo

## Si._eval_aseries#return {lead}
All other points are not handled

## Ci._eval_aseries#if:point is S.Infinity {lead}
Expansion at oo

## Ci._eval_aseries#return {lead}
All other points are not handled

## Shi._eval_rewrite_as_expint#return {lead}
XXX should we polarify z?

## FresnelIntegral {lead}
\##############################################################################
\################### FRESNEL INTEGRALS ########################################
\##############################################################################

## FresnelIntegral {doc}
 Base class for the Fresnel integrals.

## FresnelIntegral.eval#if:z is S.Infinity {lead}
Values at positive infinities signs
if any were extracted automatically

## FresnelIntegral.eval#if:z.is_zero {lead}
Value at zero

## FresnelIntegral.eval#assign:prefact {lead}
Try to pull out factors of -1 and I

## fresnels._eval_aseries#if:point in [S.Infinity, -S.Infinity] {lead}
Expansion at oo and -oo

## fresnels._eval_aseries#if:point in [S.Infinity, -S.Infinity]/assign:p~1 {lead}
expansion of S(x) = S1(x*sqrt(pi/2)), see reference[5] page 1-8
as only real infinities are dealt with, sin and cos are O(1)

## fresnels._eval_aseries#if:point in [S.Infinity, -S.Infinity]/return {lead}
The expansion at oo is 1/2 + some odd powers of z
To get the expansion at -oo, replace z by -z and flip the sign
The result -1/2 + the same odd powers of z as before.

## fresnels._eval_aseries#return {lead}
All other points are not handled

## fresnelc._eval_aseries#if:point in [S.Infinity, -S.Infinity] {lead}
Expansion at oo

## fresnelc._eval_aseries#if:point in [S.Infinity, -S.Infinity]/assign:p~1 {lead}
expansion of C(x) = C1(x*sqrt(pi/2)), see reference[5] page 1-8
as only real infinities are dealt with, sin and cos are O(1)

## fresnelc._eval_aseries#if:point in [S.Infinity, -S.Infinity]/return {lead}
The expansion at oo is 1/2 + some odd powers of z
To get the expansion at -oo, replace z by -z and flip the sign
The result -1/2 + the same odd powers of z as before.

## fresnelc._eval_aseries#return {lead}
All other points are not handled

## _erfs {lead}
\##############################################################################
\################### HELPER FUNCTIONS #########################################
\##############################################################################

## _erfs {doc}

    Helper function to make the $\\mathrm{erf}(z)$ function
    tractable for the Gruntz algorithm.

    

## _erfs._eval_aseries#if:point is S.Infinity {lead}
Expansion at oo

## _erfs._eval_aseries#if:point is S.Infinity/return {lead}
It is very inefficient to first add the order and then do the nseries

## _erfs._eval_aseries#assign:t {lead}
Expansion at I*oo

## _erfs._eval_aseries#if:t is S.Infinity/assign:l {lead}
TODO: is the series really correct?

## _erfs._eval_aseries#if:t is S.Infinity/return {lead}
It is very inefficient to first add the order and then do the nseries

## _erfs._eval_aseries#return {lead}
All other points are not handled

## _eis {doc}

    Helper function to make the $\\mathrm{Ei}(z)$ and $\\mathrm{li}(z)$
    functions tractable for the Gruntz algorithm.

    

## _eis._eval_aseries#return {lead}
It is very inefficient to first add the order and then do the nseries
