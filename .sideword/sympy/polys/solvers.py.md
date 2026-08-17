---
style: plain
---

## <module> {doc}
Low-level linear systems solver. 

## eqs_to_matrix {doc}
Transform from equations to matrix form. 

## solve_lin_sys {doc}
Solve a system of linear equations.

    If ``_raw`` is False, the keys and values in the returned dictionary
    will be of type Expr (and the unit of the field will be removed from
    the keys) otherwise the low-level polys types will be returned, e.g.
    PolyElement: PythonRational.
    

## solve_lin_sys#assign:matrix {lead}
transform from equations to matrix form

## solve_lin_sys#assign:echelon, pivots {lead}
solve by row-reduction

## solve_lin_sys#assign:keys {lead}
construct the returnable form of the solutions
