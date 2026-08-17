---
style: plain
---

## Vector {doc}

    Super class for all Vector classes.
    Ideally, neither this class nor any of its subclasses should be
    instantiated by the user.
    

## Vector.components#return {lead}
The '_components' attribute is defined according to the
subclass of Vector the instance belongs to.

## Vector.magnitude {doc}

        Returns the magnitude of this vector.
        

## Vector.normalize {doc}

        Returns the normalized version of this vector.
        

## Vector.dot#if:isinstance(other, Dyadic) {lead}
Check special cases

## Vector.dot#if:isinstance(other, Del) {lead}
Check if the other is a del operator

## Vector.cross#if:isinstance(other, Dyadic) {lead}
Check special cases

## Vector.outer#if:not isinstance(other, Vector) {lead}
Handle the special cases

## Vector.outer#assign:args {lead}
Iterate over components of both the vectors to generate
the required Dyadic instance

## Vector._div_helper {doc}
 Helper for division involving vectors. 

## BaseVector {doc}

    Class to denote a base vector.

    Unicode pretty forms in Python 2 should use the prefix ``u``.

    

## BaseVector.__new__#if:index not in range(0, 3) {lead}
Verify arguments

## BaseVector.__new__#assign:obj {lead}
Initialize an object

## BaseVector.__new__#assign:obj._base_instance {lead}
Assign important attributes

## BaseVector.__new__#assign:obj._id {lead}
The _id is used for printing purposes

## BaseVector.__new__#assign:obj._sys {lead}
This attr is used for re-expression to one of the systems
involved in the definition of the Vector. Applies to
VectorMul and VectorAdd too.

## VectorAdd {doc}

    Class to denote sum of Vector instances.
    

## VectorMul {doc}

    Class to denote products of scalars and BaseVectors.
    

## VectorMul.base_vector {doc}
 The BaseVector involved in the product. 

## VectorMul.measure_number {doc}
 The scalar expression involved in the definition of
        this VectorMul.
        

## VectorZero {doc}

    Class to denote a zero vector
    
