---
style: plain
---

## DiracDelta {lead}
\##############################################################################
\############################### DELTA FUNCTION ###############################
\##############################################################################

## DiracDelta.fdiff#if:argindex == 1/assign:k {lead}
I didn't know if there is a better way to handle default arguments

## DiracDelta.eval#if:c and c[0] is S.NegativeOne/if:k.is_odd {lead}
keep this fast and simple instead of using
could_extract_minus_sign

## DiracDelta._eval_expand_diracdelta#try/for:r, m in argroots.items()/if:r.is_real is not False and m == 1/else/assign:valid {lead}
don't handle non-real and if m != 1 then
a polynomial will have a zero in the derivative (darg)
at r

## DiracDelta._eval_rewrite_as_SingularityFunction {doc}

        Returns the DiracDelta expression written in the form of Singularity
        Functions.

        

## DiracDelta._eval_rewrite_as_SingularityFunction#if:len(free) == 1/else/raise:TypeError {lead}
I don't know how to handle the case for DiracDelta expressions
having arguments with more than one variable.

## Heaviside {lead}
\##############################################################################
\############################# HEAVISIDE FUNCTION #############################
\##############################################################################

## Heaviside.fdiff#if:argindex == 1/return {lead}
property number 1

## Heaviside._eval_rewrite_as_SingularityFunction {doc}

        Returns the Heaviside expression written in the form of Singularity
        Functions.

        

## Heaviside._eval_rewrite_as_SingularityFunction#if:len(free) == 1/return/arg:solve(args, x)[0]/arg:args {post}
TODO
((x - 5)**3*Heaviside(x - 5)).rewrite(SingularityFunction) should output
SingularityFunction(x, 5, 0) instead of (x - 5)**3*SingularityFunction(x, 5, 0)

## Heaviside._eval_rewrite_as_SingularityFunction#if:len(free) == 1/else/raise:TypeError {lead}
I don't know how to handle the case for Heaviside expressions
having arguments with more than one variable.
