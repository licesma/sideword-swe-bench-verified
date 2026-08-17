---
style: plain
---

## <module> {doc}
Low-level linear systems solver. 

## PolyNonlinearError {doc}
Raised by solve_lin_sys for nonlinear equations

## sympy_eqs_to_ring#try/except:NotInvertible/assign:K, eqs_K {lead}
https://github.com/sympy/sympy/issues/18874

## solve_lin_sys#if:result is not None and as_expr/assign:result {lead}
Remove 1.0x

## _solve_lin_sys_component#assign:matrix {lead}
transform from equations to matrix form

## _solve_lin_sys_component#if:not matrix.domain.is_Field {lead}
convert to a field for rref

## _solve_lin_sys_component#assign:echelon, pivots {lead}
solve by row-reduction

## _solve_lin_sys_component#assign:keys {lead}
construct the returnable form of the solutions

## _solve_lin_sys_component#if:len(pivots) == len(keys)/else/if:hasattr(ring, 'ring') {lead}
Extract ground domain coefficients and convert to the ring:
