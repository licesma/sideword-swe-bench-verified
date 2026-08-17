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

## zeta {lead}
\##############################################################################
\##################### HURWITZ GENERALIZED ZETA FUNCTION ######################
\##############################################################################

## zeta.eval#if:a.is_Number/if:a is S.NaN/elif:a is S.One and a_ is not None {post}
TODO Should a == 0 return S.NaN as well?
