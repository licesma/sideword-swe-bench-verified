---
style: plain
---

## RoundFunction {lead}
\##############################################################################
\######################## FLOOR and CEILING FUNCTIONS #########################
\##############################################################################

## RoundFunction {doc}
Abstract base class for rounding functions.

## RoundFunction.eval#assign:ipart {lead}
Integral, numerical, symbolic part

## RoundFunction.eval#assign:terms {lead}
Extract integral (or complex integral) terms

## RoundFunction.eval#if:npart and ( not spart or npart.is_real and (spart.is_imaginary or (S.ImaginaryUnit*spart).is_real) or npart.is_imaginary and spart.is_real) {lead}
Evaluate npart numerically if independent of spart

## frac.eval#for:t in terms/if:t.is_imaginary or (S.ImaginaryUnit*t).is_real {lead}
Two checks are needed for complex arguments
see issue-7649 for details

## frac.__ge__#if:self.is_extended_real/if:other.is_extended_nonpositive {lead}
Check if other <= 0

## frac.__ge__#if:self.is_extended_real/assign:res {lead}
Check if other >= 1

## frac.__gt__#if:self.is_extended_real/assign:res {lead}
Check if other < 0

## frac.__gt__#if:self.is_extended_real/if:other.is_extended_negative {lead}
Check if other >= 1

## frac.__le__#if:self.is_extended_real/if:other.is_extended_negative {lead}
Check if other < 0

## frac.__le__#if:self.is_extended_real/assign:res {lead}
Check if other >= 1

## frac.__lt__#if:self.is_extended_real/if:other.is_extended_nonpositive {lead}
Check if other <= 0

## frac.__lt__#if:self.is_extended_real/assign:res {lead}
Check if other >= 1

## _eval_is_eq~3#if:rhs.is_extended_negative {lead}
Check if other < 0

## _eval_is_eq~3#assign:res {lead}
Check if other >= 1
