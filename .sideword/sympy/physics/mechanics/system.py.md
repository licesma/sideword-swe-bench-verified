---
style: plain
---

## SymbolicSystem.__init__ {doc}
Initializes a SymbolicSystem object

## SymbolicSystem.__init__#if:speeds is None {lead}
Extract information on speeds, coordinates and states

## SymbolicSystem.__init__#if:coordinate_derivatives is not None {lead}
Extract equations of motion form

## SymbolicSystem.__init__#if:alg_con is not None and coordinate_derivatives is not None {lead}
Set the remainder of the inputs as instance attributes

## SymbolicSystem.__init__#if:not isinstance(bodies, tuple) and bodies is not None {lead}
Change the body and loads iterables to tuples if they are not tuples
already

## SymbolicSystem.coordinates {doc}
Returns the column matrix of the generalized coordinates

## SymbolicSystem.speeds {doc}
Returns the column matrix of generalized speeds

## SymbolicSystem.states {doc}
Returns the column matrix of the state variables

## SymbolicSystem.alg_con {doc}
Returns a list with the indices of the rows containing algebraic
        constraints in the combined form of the equations of motion

## SymbolicSystem.dyn_implicit_mat {doc}
Returns the matrix, M, corresponding to the dynamic equations in
        implicit form, M x' = F, where the kinematical equations are not
        included

## SymbolicSystem.dyn_implicit_rhs {doc}
Returns the column matrix, F, corresponding to the dynamic equations
        in implicit form, M x' = F, where the kinematical equations are not
        included

## SymbolicSystem.comb_implicit_mat {doc}
Returns the matrix, M, corresponding to the equations of motion in
        implicit form (form [2]), M x' = F, where the kinematical equations are
        included

## SymbolicSystem.comb_implicit_rhs {doc}
Returns the column matrix, F, corresponding to the equations of
        motion in implicit form (form [2]), M x' = F, where the kinematical
        equations are included

## SymbolicSystem.compute_explicit_form {doc}
If the explicit right hand side of the combined equations of motion
        is to provided upon initialization, this method will calculate it. This
        calculation can potentially take awhile to compute.

## SymbolicSystem.comb_explicit_rhs {doc}
Returns the right hand side of the equations of motion in explicit
        form, x' = F, where the kinematical equations are included

## SymbolicSystem.kin_explicit_rhs {doc}
Returns the right hand side of the kinematical equations in explicit
        form, q' = G

## SymbolicSystem.dynamic_symbols {doc}
Returns a column matrix containing all of the symbols in the system
        that depend on time

## SymbolicSystem.dynamic_symbols#if:self._comb_explicit_rhs is None {lead}
Create a list of all of the expressions in the equations of motion

## SymbolicSystem.constant_symbols {doc}
Returns a column matrix containing all of the symbols in the system
        that do not depend on time

## SymbolicSystem.constant_symbols#if:self._comb_explicit_rhs is None {lead}
Create a list of all of the expressions in the equations of motion

## SymbolicSystem.bodies {doc}
Returns the bodies in the system

## SymbolicSystem.loads {doc}
Returns the loads in the system
