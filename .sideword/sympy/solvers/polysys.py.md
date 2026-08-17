---
style: plain
---

## <module> {doc}
Solvers of systems of polynomial equations. 

## SolveFailed {doc}
Raised when solver's conditions were not met. 

## solve_biquadratic#if:not p.gcd(q).is_ground/raise:SolveFailed {lead}
not 0-dimensional

## solve_generic._is_univariate {doc}
Returns True if 'f' is univariate in its last variable. 

## solve_generic._subs_root {doc}
Replace generator with a root so that the result is nice. 

## solve_generic._solve_reduced_system {doc}
Recursively solves reduced polynomial systems. 

## solve_generic._solve_reduced_system#if:len(system) == len(gens) == 1/assign:zeros {lead}
the below line will produce UnsolvableFactorError if
strict=True and the produced by roots is incomplete

## solve_generic._solve_reduced_system#assign:zeros {lead}
the below line will produce UnsolvableFactorError if
strict=True and the produced by roots is incomplete
