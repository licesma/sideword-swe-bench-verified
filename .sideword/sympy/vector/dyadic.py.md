---
style: plain
---

## Dyadic {doc}

    Super class for all Dyadic-classes.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Dyadic_tensor
    .. [2] Kane, T., Levinson, D. Dynamics Theory and Applications. 1985
           McGraw-Hill

    

## Dyadic.components {doc}

        Returns the components of this dyadic in the form of a
        Python dictionary mapping BaseDyadic instances to the
        corresponding measure numbers.

        

## Dyadic.components#return {lead}
The '_components' attribute is defined according to the
subclass of Dyadic the instance belongs to.

## Dyadic._div_helper {doc}
 Helper for division involving dyadics 

## BaseDyadic {doc}

    Class to denote a base dyadic tensor component.
    

## BaseDyadic.__new__#if:not isinstance(vector1, (BaseVector, VectorZero)) or not isinstance(vector2, (BaseVector, VectorZero)) {lead}
Verify arguments

## BaseDyadic.__new__#if:not isinstance(vector1, (BaseVector, VectorZero)) or not isinstance(vector2, (BaseVector, VectorZero))/elif:vector1 == Vector.zero or vector2 == Vector.zero {lead}
Handle special case of zero vector

## BaseDyadic.__new__#assign:obj {lead}
Initialize instance

## DyadicMul {doc}
 Products of scalars and BaseDyadics 

## DyadicMul.base_dyadic {doc}
 The BaseDyadic involved in the product. 

## DyadicMul.measure_number {doc}
 The scalar expression involved in the definition of
        this DyadicMul.
        

## DyadicAdd {doc}
 Class to hold dyadic sums 

## DyadicZero {doc}

    Class to denote a zero dyadic
    
