---
style: plain
---

## gammasimp#assign:f~1 {lead}
compute_ST will be looking for Functions and we don't want
it looking for non-gamma functions: issue 22606
so we mask free, non-gamma functions

## gammasimp#assign:gammas {lead}
take out gammas

## gammasimp#if:not gammas/return {trail}
avoid side effects like factoring

## gammasimp#assign:f~3 {lead}
keep only those without bound symbols

## _gammasimp {doc}

    Helper function for gammasimp and combsimp.

    Explanation
    ===========

    Simplifies expressions written in terms of gamma function. If
    as_comb is True, it tries to preserve integer arguments. See
    docstring of gammasimp for more information. This was part of
    combsimp() in combsimp.py.
    

## _gammasimp.rule_gamma {doc}
 Simplify products of gamma functions further. 

## _gammasimp.rule_gamma.gamma_rat#assign:was {lead}
helper to simplify ratios of gammas

## _gammasimp.rule_gamma.gamma_factor#if:isinstance(x, gamma) {lead}
return True if there is a gamma factor in shallow args

## _gammasimp.rule_gamma#if:level == 0 {lead}
recursion step

## _gammasimp.rule_gamma#if:level == 1 {lead}
non-commutative step

## _gammasimp.rule_gamma#if:level == 2 {lead}
pure gamma handling, not factor absorption

## _gammasimp.rule_gamma#if:level == 2/for:ipass in range(2)/assign:nd, dd/item:dd {trail}
now process in reversed order

## _gammasimp.rule_gamma#if:level == 3 {lead}
iteration until constant

## _gammasimp.rule_gamma#if:not as_comb {lead}
=========== level 2 work: pure gamma manipulation =========

## _gammasimp.rule_gamma#if:not as_comb/for:gammas, numer, denom in [( numer_gammas, numer_others, denom_others), (denom_gammas, denom_others, numer_others)] {lead}
Try to reduce the number of gamma factors by applying the
reflection formula gamma(x)*gamma(1-x) = pi/sin(pi*x)

## _gammasimp.rule_gamma#if:not as_comb/for:gammas, numer, denom in [( numer_gammas, numer_others, denom_others), (denom_gammas, denom_others, numer_others)]/assign:gammas[:] {lead}
/!\ updating IN PLACE

## _gammasimp.rule_gamma#if:not as_comb/for:ng, dg, no, do in [(numer_gammas, denom_gammas, numer_others, denom_others), (denom_gammas, numer_gammas, denom_others, numer_others)] {lead}
Try to reduce the number of gammas by using the duplication
theorem to cancel an upper and lower: gamma(2*s)/gamma(s) =
2**(2*s + 1)/(4*sqrt(pi))*gamma(s + 1/2). Although this could
be done with higher argument ratios like gamma(3*x)/gamma(x),
this would not reduce the number of gammas as in this case.

## _gammasimp.rule_gamma._run {lead}
Try to reduce the number of gamma factors by applying the
multiplication theorem (used when n gammas with args differing
by 1/n mod 1 are encountered).

run of 2 with args differing by 1/2

>>> gammasimp(gamma(x)*gamma(x+S.Half))
2*sqrt(2)*2**(-2*x - 1/2)*sqrt(pi)*gamma(2*x)

run of 3 args differing by 1/3 (mod 1)

>>> gammasimp(gamma(x)*gamma(x+S(1)/3)*gamma(x+S(2)/3))
6*3**(-3*x - 1/2)*pi*gamma(3*x)
>>> gammasimp(gamma(x)*gamma(x+S(1)/3)*gamma(x+S(5)/3))
2*3**(-3*x - 1/2)*pi*(3*x + 2)*gamma(3*x)


## _gammasimp.rule_gamma._run#assign:u {lead}
find runs in coeffs such that the difference in terms (mod 1)
of t1, t2, ..., tn is 1/n

## _gammasimp.rule_gamma._mult_thm#param:gammas {post}
pull off and analyze the leading coefficient from each gamma arg
looking for runs in those Rationals

## _gammasimp.rule_gamma._mult_thm#assign:rats {lead}
expr -> coeff + resid -> rats[resid] = coeff

## _gammasimp.rule_gamma._mult_thm#assign:keys {lead}
look for runs in Rationals for each resid

## _gammasimp.rule_gamma._mult_thm#for:resid in keys~1/while:True/assign:n, ui, other {lead}
process the sequence that was found:
1) convert all the gamma functions to have the right
   argument (could be off by an integer)
2) append the factors corresponding to the theorem
3) append the new gamma function

## _gammasimp.rule_gamma._mult_thm#for:resid in keys~1/while:True/for:u in other {lead}
(1)

## _gammasimp.rule_gamma._mult_thm#for:resid in keys~1/while:True/assign:con {trail}
for (2) and (3)

## _gammasimp.rule_gamma._mult_thm#for:resid in keys~1/while:True/call:numer.append {lead}
(2)

## _gammasimp.rule_gamma._mult_thm#for:resid in keys~1/while:True/call:new.append {lead}
(3)

## _gammasimp.rule_gamma._mult_thm#for:resid in keys~1/assign:rats[resid] {lead}
restore resid to coeffs

## _gammasimp.rule_gamma._mult_thm#assign:g {lead}
rebuild the gamma arguments

## _gammasimp.rule_gamma._mult_thm#assign:gammas[:] {lead}
/!\ updating IN PLACE

## _gammasimp.rule_gamma#if:level >= 2 {lead}
=========== level >= 2 work: factor absorption =========

## _gammasimp.rule_gamma.find_fuzzy {lead}
Try to absorb factors into the gammas: x*gamma(x) -> gamma(x + 1)
and gamma(x)/(x - 1) -> gamma(x - 1)
This code (in particular repeated calls to find_fuzzy) can be very
slow.

## _gammasimp.rule_gamma.find_fuzzy#for:y in l/assign:a {lead}
XXX we want some simplification (e.g. cancel or
simplify) but no matter what it's slow.

## _gammasimp.rule_gamma.find_fuzzy#for:y in l/if:a == 0 and (b > 0 or c > 0) {lead}
TODO is there a better heuristic?

## _gammasimp.rule_gamma#if:level >= 2/assign:inv {lead}
We thus try to avoid expensive calls by building the following
"invariants": For every factor or gamma function argument
  - the set of free symbols S
  - the set of functional components T
We will only try to absorb if T1==T2 and (S1 intersect S2 != emptyset
or S1 == S2 == emptyset)

## _gammasimp.rule_gamma#if:level >= 2/for:gammas, numer, denom in [( numer_gammas, numer_others, denom_others), (denom_gammas, denom_others, numer_others)]/assign:gammas[:] {lead}
/!\ updating IN PLACE

## _gammasimp.rule_gamma#return {lead}
=========== rebuild expr ==================================

## _gammasimp#assign:expr~2 {lead}
(for some reason we cannot use Basic.replace in this case)
