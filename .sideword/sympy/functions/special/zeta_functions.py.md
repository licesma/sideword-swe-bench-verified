---
style: plain
---

## <module> {doc}
 Riemann zeta and related function. 

## lerchphi {lead}
\##############################################################################
\##################### LERCH TRANSCENDENT #####################################
\##############################################################################

## lerchphi._eval_expand_func#if:a.is_Rational/assign:add {lead}
See section 18 of
  Kelly B. Roach.  Hypergeometric Function Representations.
  In: Proceedings of the 1997 International Symposium on Symbolic and
  Algebraic Computation, pages 205-211, New York, 1997. ACM.
TODO should something be polarified here?

## lerchphi._eval_expand_func#if:a.is_Rational/if:a > 1 {lead}
First reduce a to the interaval (0, 1]

## lerchphi._eval_expand_func#if:isinstance(z, exp) and (z.args[0]/(pi*I)).is_Rational or z in [-1, I, -I] {lead}
TODO use minpoly instead of ad-hoc methods when issue 5888 is fixed

## lerchphi._eval_expand_func#if:isinstance(z, exp) and (z.args[0]/(pi*I)).is_Rational or z in [-1, I, -I]/if:z == -1 {lead}
TODO reference?

## polylog {lead}
\##############################################################################
\##################### POLYLOGARITHM ##########################################
\##############################################################################

## polylog.eval#assign:zone {lead}
Make an effort to determine if z is 1 to avoid replacing into
expression with singularity

## polylog.eval#if:zone/elif:zone is False/if:s is S.Zero {lead}
For s = 0 or -1 use explicit formulas to evaluate, but
automatically expanding polylog(1, z) to -log(1-z) seems
undesirable for summation methods based on hypergeometric
functions

## polylog.eval#if:z.has(exp_polar, polar_lift) and (zone or (Abs(z) <= S.One) == True) {lead}
polylog is branched, but not over the unit disk

## polylog._eval_nseries#if:z0.is_zero/try {lead}
In case of powers less than 1, number of terms need to be computed
separately to avoid repeated callings of _eval_nseries with wrong n

## zeta {lead}
\##############################################################################
\##################### HURWITZ GENERALIZED ZETA FUNCTION ######################
\##############################################################################

## zeta.eval#if:a.is_Number/if:a is S.NaN/elif:a is S.One and a_ is not None {post}
TODO Should a == 0 return S.NaN as well?
