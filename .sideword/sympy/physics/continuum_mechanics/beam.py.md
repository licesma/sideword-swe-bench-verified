---
style: plain
---

## <module> {doc}

This module can be used to solve 2D beam bending problems with
singularity functions in mechanics.



## Beam.__init__ {doc}
Initializes the class.

        Parameters
        ==========
        length : Sympifyable
            A Symbol or value representing the Beam's length.
        elastic_modulus : Sympifyable
            A SymPy expression representing the Beam's Modulus of Elasticity.
            It is a measure of the stiffness of the Beam material.
        second_moment : Sympifyable
            A SymPy expression representing the Beam's Second moment of area.
            It is a geometrical property of an area which reflects how its
            points are distributed with respect to its neutral axis.
        variable : Symbol, optional
            A Symbol object that will be used as the variable along the beam
            while representing the load, shear, moment, slope and deflection
            curve. By default, it is set to ``Symbol('x')``.
        

## Beam.reaction_loads {doc}
 Returns the reaction forces in a dictionary.

## Beam.length~1 {doc}
Length of the Beam.

## Beam.elastic_modulus~1 {doc}
Young's Modulus of the Beam. 

## Beam.second_moment~1 {doc}
Second moment of area of the Beam. 
