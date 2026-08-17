---
style: plain
---

## <module> {doc}
Hilbert spaces for quantum mechanics.

Authors:
* Brian Granger
* Matt Curry


## HilbertSpaceError {lead}
-----------------------------------------------------------------------------
Main objects
-----------------------------------------------------------------------------

## HilbertSpace {lead}
-----------------------------------------------------------------------------
Main objects
-----------------------------------------------------------------------------

## HilbertSpace.dimension {doc}
Return the Hilbert dimension of the space.

## HilbertSpace.__contains__ {doc}
Is the operator or state in this Hilbert space.

        This is checked by comparing the classes of the Hilbert spaces, not
        the instances. This is to allow Hilbert Spaces with symbolic
        dimensions.
        

## TensorProductHilbertSpace.eval {doc}
Evaluates the direct product.

## TensorProductHilbertSpace.eval#for:arg in args {lead}
flatten arguments

## TensorProductHilbertSpace.eval#assign:comb_args {lead}
combine like arguments into direct powers

## TensorProductHilbertSpace.spaces {doc}
A tuple of the Hilbert spaces in this tensor product.

## DirectSumHilbertSpace.eval {doc}
Evaluates the direct product.

## DirectSumHilbertSpace.eval#for:arg in args {lead}
flatten arguments

## DirectSumHilbertSpace.spaces {doc}
A tuple of the Hilbert spaces in this direct sum.

## TensorPowerHilbertSpace.eval#if:exp is S.One {lead}
simplify hs**1 -> hs

## TensorPowerHilbertSpace.eval#if:exp is S.Zero {lead}
simplify hs**0 -> 1

## TensorPowerHilbertSpace.eval#if:len(exp.atoms()) == 1 {lead}
check (and allow) for hs**(x+42+y...) case
