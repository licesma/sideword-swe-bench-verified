---
style: plain
---

## <module> {doc}
Logic for applying operators to states.

Todo:
* Sometimes the final result needs to be expanded, we should do this by hand.


## qapply {lead}
-----------------------------------------------------------------------------
Main code
-----------------------------------------------------------------------------

## qapply#assign:e {lead}
This may be a bit aggressive but ensures that everything gets expanded
to its simplest form before trying to apply operators. This includes
things like (A+B+C)*|a> and A*(|a>+|b>) and all Commutators and
TensorProducts. The only problem with this is that if we can't apply
all the Operators, we have just expanded everything.
TODO: don't expand the scalars in front of each Mul.

## qapply#if:isinstance(e, KetBase) {lead}
If we just have a raw ket, return it.

## qapply#if:isinstance(e, KetBase)/elif:isinstance(e, Add) {lead}
We have an Add(a, b, c, ...) and compute
Add(qapply(a), qapply(b), ...)

## qapply#if:isinstance(e, KetBase)/elif:isinstance(e, Density) {lead}
For a Density operator call qapply on its state

## qapply#if:isinstance(e, KetBase)/elif:isinstance(e, TensorProduct) {lead}
For a raw TensorProduct, call qapply on its args.

## qapply#if:isinstance(e, KetBase)/elif:isinstance(e, Pow) {lead}
For a Pow, call qapply on its base.

## qapply#if:isinstance(e, KetBase)/elif:isinstance(e, Mul) {lead}
We have a Mul where there might be actual operators to apply to kets.

## qapply#if:isinstance(e, KetBase)/else {lead}
In all other cases (State, Operator, Pow, Commutator, InnerProduct,
OuterProduct) we won't ever have operators to apply to kets.

## qapply_Mul#if:len(args) <= 1 or not isinstance(e, Mul) {lead}
If we only have 0 or 1 args, we have nothing to do and return.

## qapply_Mul#if:(sympify(rhs).is_commutative and not isinstance(rhs, Wavefunction)) or (sympify(lhs).is_commutative and not isinstance(lhs, Wavefunction)) {lead}
Make sure we have two non-commutative objects before proceeding.

## qapply_Mul#if:isinstance(lhs, Pow) and lhs.exp.is_Integer {lead}
For a Pow with an integer exponent, apply one of them and reduce the
exponent by one.

## qapply_Mul#if:isinstance(lhs, OuterProduct) {lead}
Pull OuterProduct apart

## qapply_Mul#if:isinstance(lhs, (Commutator, AntiCommutator)) {lead}
Call .doit() on Commutator/AntiCommutator.

## qapply_Mul#if:isinstance(lhs, TensorProduct) and all([isinstance(arg, (Operator, State, Mul, Pow)) or arg == 1 for arg in lhs.args]) and isinstance(rhs, TensorProduct) and all([isinstance(arg, (Operator, State, Mul, Pow)) or arg == 1 for arg in rhs.args]) and len(lhs.args) == len(rhs.args) {lead}
Apply tensor products of operators to states

## qapply_Mul#try {lead}
Now try to actually apply the operator and build an inner product.

## qapply_Mul#if:result == 0 {lead}
TODO: I may need to expand before returning the final result.

## qapply_Mul#if:result == 0/elif:result is None/if:len(args) == 0/return {lead}
We had two args to begin with so args=[].

## qapply_Mul#if:result == 0/else {trail}
result is a scalar times a Mul, Add or TensorProduct
