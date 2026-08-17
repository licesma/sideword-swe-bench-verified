---
style: plain
---

## <module> {doc}

Handlers related to order relations: positive, negative, etc.


## _NegativePredicate_number {lead}
NegativePredicate

## _NegativePredicate_number#if:not i {lead}
If the imaginary part can symbolically be shown to be zero then
we just evaluate the real part; otherwise we evaluate the imaginary
part to see if it actually evaluates to zero and if it does then
we make the comparison between the real part and zero.

## _~3 {doc}

    Positive + Positive -> Positive,
    Negative + Negative -> Negative
    

## _~5 {doc}

    Real ** Even -> NonNegative
    Real ** Odd  -> same_as_base
    NonNegative ** Positive -> NonNegative
    

## _~5#if:expr.base == E/if:ask(Q.real(expr.exp), assumptions) {lead}
Exponential is always positive:

## _~8#decorator:NonNegativePredicate.register {lead}
NonNegativePredicate

## _~10#decorator:NonZeroPredicate.register {lead}
NonZeroPredicate

## _~11#if:expr.is_number/assign:i {lead}
if there are no symbols just evalf

## _~17#decorator:ZeroPredicate.register {lead}
ZeroPredicate

## _~19#return {lead}
TODO: This should be deducible from the nonzero handler

## _~20#decorator:NonPositivePredicate.register {lead}
NonPositivePredicate

## _PositivePredicate_number {lead}
PositivePredicate

## _PositivePredicate_number#if:not i {lead}
If the imaginary part can symbolically be shown to be zero then
we just evaluate the real part; otherwise we evaluate the imaginary
part to see if it actually evaluates to zero and if it does then
we make the comparison between the real part and zero.

## _~40#decorator:ExtendedNegativePredicate.register {lead}
ExtendedNegativePredicate

## _~41#decorator:ExtendedPositivePredicate.register {lead}
ExtendedPositivePredicate

## _~42#decorator:ExtendedNonZeroPredicate.register {lead}
ExtendedNonZeroPredicate

## _~43#decorator:ExtendedNonPositivePredicate.register {lead}
ExtendedNonPositivePredicate

## _~44#decorator:ExtendedNonNegativePredicate.register {lead}
ExtendedNonNegativePredicate
