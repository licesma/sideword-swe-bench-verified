---
style: plain
---

## Particle.mass~1 {doc}
Mass of the particle.

## Particle.point~1 {doc}
Point of the particle.

## Particle.parallel_axis {doc}
Returns an inertia dyadic of the particle with respect to another
        point and frame.

        Parameters
        ==========

        point : sympy.physics.vector.Point
            The point to express the inertia dyadic about.
        frame : sympy.physics.vector.ReferenceFrame
            The reference frame used to construct the dyadic.

        Returns
        =======

        inertia : sympy.physics.vector.Dyadic
            The inertia dyadic of the particle expressed about the provided
            point and frame.

        

## Particle.parallel_axis#import:sympy.physics.mechanics {lead}
circular import issue
