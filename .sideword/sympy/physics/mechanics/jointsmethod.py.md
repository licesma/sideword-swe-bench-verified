---
style: plain
---

## JointsMethod.bodies {doc}
List of bodies in they system.

## JointsMethod.loads {doc}
List of loads on the system.

## JointsMethod.q {doc}
List of the generalized coordinates.

## JointsMethod.u {doc}
List of the generalized speeds.

## JointsMethod.kdes {doc}
List of the generalized coordinates.

## JointsMethod.forcing_full {doc}
The "forcing vector" for the u's and q's.

## JointsMethod.mass_matrix_full {doc}
The "mass matrix" for the u's and q's.

## JointsMethod.mass_matrix {doc}
The system's mass matrix.

## JointsMethod.forcing {doc}
The system's forcing vector.

## JointsMethod.method {doc}
Object of method used to form equations of systems.

## JointsMethod._convert_bodies#assign:bodylist {lead}
Convert `Body` to `Particle` and `RigidBody`

## JointsMethod.form_eoms#if:issubclass(method, LagrangesMethod) {trail}
LagrangesMethod or similar

## JointsMethod.form_eoms#if:issubclass(method, LagrangesMethod)/else {trail}
KanesMethod or similar

## JointsMethod.rhs {doc}
Returns equations that can be solved numerically.

        Parameters
        ==========

        inv_method : str
            The specific sympy inverse matrix calculation method to use. For a
            list of valid methods, see
            :meth:`~sympy.matrices.matrices.MatrixBase.inv`

        Returns
        ========

        Matrix
            Numerically solveable equations.

        See Also
        ========

        sympy.physics.mechanics.kane.KanesMethod.rhs():
            KanesMethod's rhs function.
        sympy.physics.mechanics.lagrange.LagrangesMethod.rhs():
            LagrangesMethod's rhs function.

        
