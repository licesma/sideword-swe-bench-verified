---
style: plain
---

## betainc_mpmath_fix {lead}
See mpmath #569 and SymPy #20569

## beta {lead}
\##############################################################################
\########################### COMPLETE BETA  FUNCTION ##########################
\##############################################################################

## beta.fdiff#if:argindex == 1/return {lead}
Diff wrt x

## beta.fdiff#if:argindex == 1/elif:argindex == 2/return {lead}
Diff wrt y

## betainc {lead}
\##############################################################################
\######################### INCOMPLETE BETA FUNCTION ###########################
\##############################################################################

## betainc.fdiff#if:argindex == 3/return {lead}
Diff wrt x1

## betainc.fdiff#if:argindex == 3/elif:argindex == 4/return {lead}
Diff wrt x2

## betainc_regularized {lead}
\##############################################################################
\################### REGULARIZED INCOMPLETE BETA FUNCTION #####################
\##############################################################################

## betainc_regularized.fdiff#if:argindex == 3/return {lead}
Diff wrt x1

## betainc_regularized.fdiff#if:argindex == 3/elif:argindex == 4/return {lead}
Diff wrt x2
