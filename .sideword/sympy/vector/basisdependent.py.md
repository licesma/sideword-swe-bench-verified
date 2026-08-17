---
style: plain
---

## BasisDependent {doc}

    Super class containing functionality common to vectors and
    dyadics.
    Named so because the representation of these quantities in
    sympy.vector is dependent on the basis they are expressed in.
    

## BasisDependent.evalf {doc}

        Implements the SymPy evalf routine for this quantity.

        evalf's documentation
        =====================

        

## BasisDependent.simplify {doc}

        Implements the SymPy simplify routine for this quantity.

        simplify's documentation
        ========================

        

## BasisDependent.trigsimp {doc}

        Implements the SymPy trigsimp routine, for this quantity.

        trigsimp's documentation
        ========================

        

## BasisDependent.as_numer_denom {doc}

        Returns the expression as a tuple wrt the following
        transformation -

        expression -> a/b -> a, b

        

## BasisDependent.factor {doc}

        Implements the SymPy factor routine, on the scalar parts
        of a basis-dependent expression.

        factor's documentation
        ========================

        

## BasisDependent.as_coeff_Mul {doc}
Efficiently extract the coefficient of a product. 

## BasisDependent.as_coeff_add {doc}
Efficiently extract the coefficient of a summation. 

## BasisDependent.diff {doc}

        Implements the SymPy diff routine, for vectors.

        diff's documentation
        ========================

        

## BasisDependent.doit {doc}
Calls .doit() on each term in the Dyadic

## BasisDependentAdd {doc}

    Denotes sum of basis dependent quantities such that they cannot
    be expressed as base or Mul instances.
    

## BasisDependentAdd.__new__#for:i, arg in enumerate(args) {lead}
Check each arg and simultaneously learn the components

## BasisDependentAdd.__new__#for:i, arg in enumerate(args)/if:arg == cls.zero {lead}
If argument is zero, ignore

## BasisDependentAdd.__new__#for:i, arg in enumerate(args)/if:hasattr(arg, "components") {lead}
Else, update components accordingly

## BasisDependentAdd.__new__#if:len(components) == 0 {lead}
Handle case of zero vector

## BasisDependentAdd.__new__#assign:newargs {lead}
Build object

## BasisDependentMul {doc}

    Denotes product of base- basis dependent quantity with a scalar.
    

## BasisDependentMul.__new__#for:arg in args {lead}
Determine the component and check arguments
Also keep a count to ensure two vectors aren't
being multiplied

## BasisDependentMul.__new__#if:count > 1 {lead}
Make sure incompatible types weren't multiplied

## BasisDependentMul.__new__#if:zeroflag {lead}
Handle zero vector case

## BasisDependentMul.__new__#if:isinstance(expr, cls._add_func) {lead}
If one of the args was a VectorAdd, return an
appropriate VectorAdd instance

## BasisDependentZero {doc}

    Class to denote a zero basis dependent instance.
    

## BasisDependentZero.components {lead}
XXX: Can't type the keys as BaseVector because of cyclic import
problems.

## BasisDependentZero.__new__#assign:obj._hash {lead}
Pre-compute a specific hash value for the zero vector
Use the same one always

## BasisDependentZero.normalize {doc}

        Returns the normalized version of this vector.
        
