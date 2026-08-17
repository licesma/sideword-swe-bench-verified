---
style: plain
---

## <module> {doc}

AskHandlers related to order relations: positive, negative, etc.


## AskNegativeHandler._number#if:not i {lead}
If the imaginary part can symbolically be shown to be zero then
we just evaluate the real part; otherwise we evaluate the imaginary
part to see if it actually evaluates to zero and if it does then
we make the comparison between the real part and zero.

## AskNegativeHandler.Add {doc}

        Positive + Positive -> Positive,
        Negative + Negative -> Negative
        

## AskNegativeHandler.Pow {doc}

        Real ** Even -> NonNegative
        Real ** Odd  -> same_as_base
        NonNegative ** Positive -> NonNegative
        

## AskNonZeroHandler {doc}

    Handler for key 'zero'
    Test that an expression is not identically zero
    

## AskNonZeroHandler.Basic#if:expr.is_number/assign:i {lead}
if there are no symbols just evalf

## AskZeroHandler.Mul#return {lead}
TODO: This should be deducible from the nonzero handler

## AskPositiveHandler {doc}

    Handler for key 'positive'
    Test that an expression is greater (strict) than zero
    

## AskPositiveHandler._number#if:not i {lead}
If the imaginary part can symbolically be shown to be zero then
we just evaluate the real part; otherwise we evaluate the imaginary
part to see if it actually evaluates to zero and if it does then
we make the comparison between the real part and zero.
