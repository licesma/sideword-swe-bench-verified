---
style: plain
---

## RigidBody.inertia~2#import:sympy.physics.mechanics.functions {lead}
have I S/O, want I S/S*
I S/O = I S/S* + I S*/O; I S/S* = I S/O - I S*/O
I_S/S* = I_S/O - I_S*/O

## RigidBody.central_inertia {doc}
The body's central inertia dyadic.

## RigidBody.parallel_axis {lead}
XXX: To be consistent with the parallel_axis method in Particle this
should have a frame argument...

## RigidBody.parallel_axis {doc}
Returns the inertia dyadic of the body with respect to another
        point.

        Parameters
        ==========

        point : sympy.physics.vector.Point
            The point to express the inertia dyadic about.

        Returns
        =======

        inertia : sympy.physics.vector.Dyadic
            The inertia dyadic of the rigid body expressed about the provided
            point.

        

## RigidBody.parallel_axis#import:sympy.physics.mechanics.functions {lead}
circular import issue
