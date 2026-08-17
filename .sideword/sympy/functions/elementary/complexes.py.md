---
style: plain
---

## re {lead}
\##############################################################################
\######################## REAL and IMAGINARY PARTS ############################
\##############################################################################

## re.unbranched {trail}
implicitly works on the projection to C

## re.eval#if:arg is S.NaN/else/for:term in args/if:coeff is not None/else/assign:real_imag {lead}
Try to do some advanced expansion.  If
impossible, don't try to do re(arg) again
(because this is what we are trying to do now).

## re.as_real_imag {doc}

        Returns the real number with a zero imaginary part.
        

## re._eval_is_zero#return {lead}
is_imaginary implies nonzero

## im.unbranched {trail}
implicitly works on the projection to C

## im.eval#if:arg is S.NaN/else/for:term in args/if:coeff is not None/elif:term.has(S.ImaginaryUnit) or not term.is_real/assign:real_imag {lead}
Try to do some advanced expansion.  If
impossible, don't try to do im(arg) again
(because this is what we are trying to do now).

## sign {lead}
\##############################################################################
\############## SIGN, ABSOLUTE VALUE, ARGUMENT and CONJUGATION ################
\##############################################################################

## sign.eval#if:arg.is_Mul {lead}
handle what we can

## sign.eval#if:arg.is_Mul/for:a in args/if:a.is_negative/else/if:a.is_imaginary and ai.is_comparable {trail}
i.e. a = I*real

## sign.eval#if:arg.is_Mul/for:a in args/if:a.is_negative/else/if:a.is_imaginary and ai.is_comparable/if:ai.is_negative/assign:s {lead}
can't use sign(ai) here since ai might not be
a Number

## sign.eval#if:arg.is_zero {trail}
it may be an Expr that is zero

## sign.eval#if:arg.is_imaginary/if:arg.is_Pow and arg.exp is S.Half/return {lead}
we catch this because non-trivial sqrt args are not expanded
e.g. sqrt(1-sqrt(2)) --x-->  to I*sqrt(sqrt(2) - 1)

## Abs.eval#assign:arg {lead}
handle what we can

## Abs.eval#if:arg.is_Pow/if:base.is_real/elif:not base.has(Symbol) {trail}
complex base

## Abs.eval#if:arg.is_Pow/if:base.is_real/elif:not base.has(Symbol)/assign:a, b {lead}
express base**exponent as exp(exponent*log(base))

## Abs.eval#assign:conj {lead}
reject result if all new conjugates are just wrappers around
an expression that was already in the arg

## Abs._eval_rewrite_as_Heaviside#import:sympy.functions.special.delta_functions {lead}
Note this only holds for real arg (since Heaviside is not defined
for complex arguments).

## transpose {doc}

    Linear map transposition.
    

## adjoint {doc}

    Conjugate transpose or Hermite conjugation.
    

## polar_lift {lead}
\##############################################################################
\############## HANDLING OF POLAR NUMBERS #####################################
\##############################################################################

## polar_lift.is_comparable {trail}
Cannot be evalf'd.

## polar_lift.eval#if:arg.is_number/if:ar in (0, pi/2, -pi/2, pi) {lead}
In general we want to affirm that something is known,
e.g. `not ar.has(argument) and not ar.has(atan)`
but for now we will just be more restrictive and
see that it has evaluated to one of the known values.

## polar_lift._eval_evalf {doc}
 Careful! any evalf of polar numbers is flaky 

## periodic_argument.eval#if:not period.is_positive {lead}
Our strategy is to evaluate the argument on the Riemann surface of the
logarithm, and then reduce.
NOTE evidently this means it is a rather bad idea to use this with
period != 2*pi and non-polar numbers.

## principal_branch.is_comparable {trail}
cannot always be evalf'd

## principal_branch.eval#if:ub != barg and not ub.has(periodic_argument) and not barg.has(periodic_argument)/assign:ub {lead}
Recompute unbranched argument

## principal_branch._eval_evalf#if:abs(p) > pi or p == -pi/return {trail}
Cannot evalf for this argument.

## _polarify#if:isinstance(eq, Symbol) and not pause and lift/elif:isinstance(eq, Integral)/assign:func {lead}
Don't lift the integration variable

## unpolarify#return {lead}
Finally, replacing Exp(0) by 1 is always correct.
So is polar_lift(0) -> 0.

## <module>#import:sympy.core~2 {lead}
/cyclic/
