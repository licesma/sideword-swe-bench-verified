---
style: plain
---

## RoundFunction {lead}
\##############################################################################
\######################## FLOOR and CEILING FUNCTIONS #########################
\##############################################################################

## RoundFunction {doc}
The base class for rounding functions.

## RoundFunction.eval#assign:ipart {lead}
Integral, numerical, symbolic part

## RoundFunction.eval#assign:terms {lead}
Extract integral (or complex integral) terms

## RoundFunction.eval#if:npart and ( not spart or npart.is_real and (spart.is_imaginary or (S.ImaginaryUnit*spart).is_real) or npart.is_imaginary and spart.is_real) {lead}
Evaluate npart numerically if independent of spart

## frac.eval#for:t in terms/if:t.is_imaginary or (S.ImaginaryUnit*t).is_real {lead}
Two checks are needed for complex arguments
see issue-7649 for details
