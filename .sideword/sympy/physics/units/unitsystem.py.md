---
style: plain
---

## <module> {doc}

Unit system for physical quantities; include definition of constants.


## UnitSystem {doc}

    UnitSystem represents a coherent set of units.

    A unit system is basically a dimension system with notions of scales. Many
    of the methods are defined in the same way.

    It is much better if all base units have a symbol.
    

## UnitSystem.__str__ {doc}

        Return the name of the system.

        If it does not exist, then it makes a list of symbols (or names) of
        the base dimensions.
        

## UnitSystem.extend {doc}
Extend the current system into a new one.

        Take the base and normal units of the current system to merge
        them to the base and normal units given in argument.
        If not provided, name and description are overridden by empty strings.
        

## UnitSystem.dim {doc}

        Give the dimension of the system.

        That is return the number of units forming the basis.
        

## UnitSystem.is_consistent {doc}

        Check if the underlying dimension system is consistent.
        

## UnitSystem.is_consistent#return {lead}
test is performed in DimensionSystem

## UnitSystem._collect_factor_and_dimension {doc}

        Return tuple with scale factor expression and dimension expression.
        

## UnitSystem.get_units_non_prefixed {doc}

        Return the units of the system that do not have a prefix.
        
