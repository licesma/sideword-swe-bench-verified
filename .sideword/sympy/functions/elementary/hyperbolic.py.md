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
    

## sinh {doc}

    The hyperbolic sine function, `\frac{e^x - e^{-x}}{2}`.

    * sinh(x) -> Returns the hyperbolic sine of x

    See Also
    ========

    cosh, tanh, asinh
    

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

## cosh {doc}

    The hyperbolic cosine function, `\frac{e^x + e^{-x}}{2}`.

    * cosh(x) -> Returns the hyperbolic cosine of x

    See Also
    ========

    sinh, tanh, acosh
    

## cosh._eval_expand_trig#if:arg.is_Add {trail}
TODO, implement more if deep stuff here

## tanh {doc}

    The hyperbolic tangent function, `\frac{\sinh(x)}{\cosh(x)}`.

    * tanh(x) -> Returns the hyperbolic tangent of x

    See Also
    ========

    sinh, cosh, atanh
    

## tanh.inverse {doc}

        Returns the inverse of this function.
        

## tanh.eval#if:arg.is_Number/else/if:arg.is_Add/if:m/if:tanhm is S.ComplexInfinity/else {trail}
tanhm == 0

## coth {doc}

    The hyperbolic cotangent function, `\frac{\cosh(x)}{\sinh(x)}`.

    * coth(x) -> Returns the hyperbolic cotangent of x
    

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

## csch {doc}

    The hyperbolic cosecant function, `\frac{2}{e^x - e^{-x}}`

    * csch(x) -> Returns the hyperbolic cosecant of x

    See Also
    ========

    sinh, cosh, tanh, sech, asinh, acosh
    

## csch.fdiff {doc}

        Returns the first derivative of this function
        

## csch.taylor_term {doc}

        Returns the next term in the Taylor series expansion
        

## sech {doc}

    The hyperbolic secant function, `\frac{2}{e^x + e^{-x}}`

    * sech(x) -> Returns the hyperbolic secant of x

    See Also
    ========

    sinh, cosh, tanh, coth, csch, asinh, acosh
    

## InverseHyperbolicFunction {lead}
\##############################################################################
\############################ HYPERBOLIC INVERSES #############################
\##############################################################################

## InverseHyperbolicFunction {doc}
Base class for inverse hyperbolic functions.

## asinh {doc}

    The inverse hyperbolic sine function.

    * asinh(x) -> Returns the inverse hyperbolic sine of x

    See Also
    ========

    acosh, atanh, sinh
    

## asinh.inverse {doc}

        Returns the inverse of this function.
        

## acosh {doc}

    The inverse hyperbolic cosine function.

    * acosh(x) -> Returns the inverse hyperbolic cosine of x

    See Also
    ========

    asinh, atanh, cosh
    

## acosh.inverse {doc}

        Returns the inverse of this function.
        

## atanh {doc}

    The inverse hyperbolic tangent function.

    * atanh(x) -> Returns the inverse hyperbolic tangent of x

    See Also
    ========

    asinh, acosh, tanh
    

## atanh.inverse {doc}

        Returns the inverse of this function.
        

## acoth {doc}

    The inverse hyperbolic cotangent function.

    * acoth(x) -> Returns the inverse hyperbolic cotangent of x
    

## acoth.inverse {doc}

        Returns the inverse of this function.
        

## asech.inverse {doc}

        Returns the inverse of this function.
        

## acsch.inverse {doc}

        Returns the inverse of this function.
        
