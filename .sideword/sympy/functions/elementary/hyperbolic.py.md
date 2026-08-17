---
style: plain
---

## HyperbolicFunction {lead}
\##############################################################################
\########################## HYPERBOLIC FUNCTIONS ##############################
\##############################################################################

## HyperbolicFunction {doc}

    Base class for hyperbolic functions.

    See Also
    ========

    sinh, cosh, tanh, coth
    

## sinh.fdiff {doc}

        Returns the first derivative of this function.
        

## sinh.inverse {doc}

        Returns the inverse of this function.
        

## sinh.taylor_term {doc}

        Returns the next term in the Taylor series expansion.
        

## sinh.as_real_imag {doc}

        Returns this function as a complex coordinate.
        

## sinh._eval_expand_trig#if:arg.is_Add {trail}
TODO, implement more if deep stuff here

## sinh._eval_is_real#assign:re, im {lead}
if `im` is of the form n*pi
else, check if it is a number

## cosh._eval_expand_trig#if:arg.is_Add {trail}
TODO, implement more if deep stuff here

## cosh._eval_is_real#if:arg.is_real or arg.is_imaginary {lead}
`cosh(x)` is real for real OR purely imaginary `x`

## cosh._eval_is_real#assign:re, im {lead}
cosh(a+ib) = cos(b)*cosh(a) + i*sin(b)*sinh(a)
the imaginary part can be an expression like n*pi
if not, check if the imaginary part is a number

## cosh._eval_is_positive#assign:z {lead}
cosh(x+I*y) = cos(y)*cosh(x) + I*sin(y)*sinh(x)
cosh(z) is positive iff it is real and the real part is positive.
So we need sin(y)*sinh(x) = 0 which gives x=0 or y=n*pi
Case 1 (y=n*pi): cosh(z) = (-1)**n * cosh(x) -> positive for n even
Case 2 (x=0): cosh(z) = cos(y) -> positive when cos(y) is positive

## cosh._eval_is_positive#if:yzero {lead}
shortcut if ymod is zero

## cosh._eval_is_positive#if:xzero is False {lead}
shortcut x is not zero

## cosh._eval_is_positive#return/arg:[ yzero, fuzzy_and([ xzero, fuzzy_or([ymod < pi/2, ymod > 3*pi/2]) ]) ]/item:yzero {lead}
Case 1:

## cosh._eval_is_positive#return/arg:[ yzero, fuzzy_and([ xzero, fuzzy_or([ymod < pi/2, ymod > 3*pi/2]) ]) ]/item:fuzzy_and([ xzero, fuzzy_or([ymod < pi/2, ymod > 3*pi/2]) ]) {lead}
Case 2:

## cosh._eval_is_nonnegative#if:yzero {lead}
shortcut if ymod is zero

## cosh._eval_is_nonnegative#if:xzero is False {lead}
shortcut x is not zero

## cosh._eval_is_nonnegative#return/arg:[ yzero, fuzzy_and([ xzero, fuzzy_or([ymod <= pi/2, ymod >= 3*pi/2]) ]) ]/item:yzero {lead}
Case 1:

## cosh._eval_is_nonnegative#return/arg:[ yzero, fuzzy_and([ xzero, fuzzy_or([ymod <= pi/2, ymod >= 3*pi/2]) ]) ]/item:fuzzy_and([ xzero, fuzzy_or([ymod <= pi/2, ymod >= 3*pi/2]) ]) {lead}
Case 2:

## tanh.inverse {doc}

        Returns the inverse of this function.
        

## tanh.eval#if:arg.is_Number/else/if:arg.is_Add/if:m/if:tanhm is S.ComplexInfinity/else {trail}
tanhm == 0

## tanh._eval_expand_trig#if:arg.is_Add/assign:p/item:0~1 {trail}
[den, num]

## tanh._eval_is_real#if:re == 0 and im % pi == pi/2 {lead}
if denom = 0, tanh(arg) = zoo

## tanh._eval_is_real#return {lead}
check if im is of the form n*pi/2 to make sin(2*im) = 0
if not, im could be a number, return False in that case

## coth.inverse {doc}

        Returns the inverse of this function.
        

## coth.eval#if:arg.is_Number/else/if:arg.is_Add/if:m/if:cothm is S.ComplexInfinity/else {trail}
cothm == 0

## ReciprocalHyperbolicFunction {doc}
Base class for reciprocal functions of hyperbolic functions. 

## ReciprocalHyperbolicFunction._reciprocal_of {lead}
To be defined in class

## ReciprocalHyperbolicFunction._call_reciprocal#assign:o {lead}
Calls method_name on _reciprocal_of

## ReciprocalHyperbolicFunction._calculate_reciprocal#assign:t {lead}
If calling method_name on _reciprocal_of returns a value != None
then return the reciprocal of that value

## ReciprocalHyperbolicFunction._rewrite_reciprocal#assign:t {lead}
Special handling for rewrite functions. If reciprocal rewrite returns
unmodified expression, then return None

## csch.fdiff {doc}

        Returns the first derivative of this function
        

## csch.taylor_term {doc}

        Returns the next term in the Taylor series expansion
        

## InverseHyperbolicFunction {lead}
\##############################################################################
\############################ HYPERBOLIC INVERSES #############################
\##############################################################################

## InverseHyperbolicFunction {doc}
Base class for inverse hyperbolic functions.

## asinh._eval_as_leading_term {trail}
asinh

## asinh._eval_as_leading_term#if:x0 in (-S.ImaginaryUnit, S.ImaginaryUnit, S.ComplexInfinity) {lead}
Handling branch points

## asinh._eval_as_leading_term#if:(1 + x0**2).is_negative {lead}
Handling points lying on branch cuts (-I*oo, -I) U (I, I*oo)

## asinh.inverse {doc}

        Returns the inverse of this function.
        

## acosh._eval_as_leading_term {trail}
acosh

## acosh._eval_as_leading_term#if:x0 in (-S.One, S.Zero, S.One, S.ComplexInfinity) {lead}
Handling branch points

## acosh._eval_as_leading_term#if:(x0 - 1).is_negative {lead}
Handling points lying on branch cuts (-oo, 1)

## acosh.inverse {doc}

        Returns the inverse of this function.
        

## atanh._eval_as_leading_term {trail}
atanh

## atanh._eval_as_leading_term#if:x0 in (-S.One, S.One, S.ComplexInfinity) {lead}
Handling branch points

## atanh._eval_as_leading_term#if:(1 - x0**2).is_negative {lead}
Handling points lying on branch cuts (-oo, -1] U [1, oo)

## atanh.inverse {doc}

        Returns the inverse of this function.
        

## acoth._eval_as_leading_term {trail}
acoth

## acoth._eval_as_leading_term#if:x0 in (-S.One, S.One, S.Zero) {lead}
Handling branch points

## acoth._eval_as_leading_term#if:x0.is_real and (1 - x0**2).is_positive {lead}
Handling points lying on branch cuts [-1, 1]

## acoth.inverse {doc}

        Returns the inverse of this function.
        

## asech._eval_as_leading_term {trail}
asech

## asech._eval_as_leading_term#if:x0 in (-S.One, S.Zero, S.One, S.ComplexInfinity) {lead}
Handling branch points

## asech._eval_as_leading_term#if:x0.is_negative or (1 - x0).is_negative {lead}
Handling points lying on branch cuts (-oo, 0] U (1, oo)

## asech.inverse {doc}

        Returns the inverse of this function.
        

## acsch._eval_as_leading_term {trail}
acsch

## acsch._eval_as_leading_term#if:x0 in (-S.ImaginaryUnit, S.ImaginaryUnit, S.Zero) {lead}
Handling branch points

## acsch._eval_as_leading_term#if:x0.is_imaginary and (1 + x0**2).is_positive {lead}
Handling points lying on branch cuts (-I, I)

## acsch.inverse {doc}

        Returns the inverse of this function.
        
