---
style: plain
---

## Mod.eval.number_eval {doc}
Try to return p % q if both are numbers or +/-p is known
            to be less than or equal q.
            

## Mod.eval.number_eval#assign:r {lead}
by ratio

## Mod.eval.number_eval#assign:d {lead}
by difference
-2|q| < p < 2|q|

## Mod.eval#if:isinstance(p, cls) {lead}
denest

## Mod.eval#if:isinstance(p, cls)/if:qinner % q == 0/elif:(qinner*(q - qinner)).is_nonnegative/return {lead}
|qinner| < |q| and have same sign

## Mod.eval#if:isinstance(p, cls)/elif:isinstance(-p, cls)/if:qinner % q == 0/elif:(qinner*(q + qinner)).is_nonpositive/return {lead}
|qinner| < |q| and have different sign

## Mod.eval#if:isinstance(p, cls)/elif:isinstance(p, Add)/assign:both_l {lead}
separating into modulus and non modulus

## Mod.eval#if:isinstance(p, cls)/elif:isinstance(p, Add)/if:mod_l and all(inner.args[1] == q for inner in mod_l) {lead}
if q same for all

## Mod.eval#if:isinstance(p, cls)/elif:isinstance(p, Mul)/assign:both_l {lead}
separating into modulus and non modulus

## Mod.eval#if:isinstance(p, cls)/elif:isinstance(p, Mul)/if:mod_l and all(inner.args[1] == q for inner in mod_l)/assign:non_mod_l {lead}
finding distributive term

## Mod.eval#import:sympy.polys.polyerrors {lead}
XXX other possibilities?

## Mod.eval#try {lead}
extract gcd; any further simplification should be done by the user

## Mod.eval#try/except:PolynomialError {trail}
issue 21373

## Mod.eval#if:p.is_Add {lead}
simplify terms
(x + y + 2) % x -> Mod(y + 2, x)

## Mod.eval#if:p.is_Add/else/assign:cp, p {lead}
handle coefficients if they are not Rational
since those are not handled by factor_terms
e.g. Mod(.6*x, .3*y) -> 0.3*Mod(2*x, y)

## Mod.eval#if:p.could_extract_minus_sign() and q.could_extract_minus_sign() {lead}
simple -1 extraction

## Mod.eval#assign:rv~2 {lead}
check again to see if p and q can now be handled as numbers

## Mod.eval#if:G.is_Float and G == 1 {lead}
put 1.0 from G on inside
