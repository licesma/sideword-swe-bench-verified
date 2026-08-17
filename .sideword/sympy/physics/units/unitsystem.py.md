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
    

## UnitSystem.__init__#assign:base_dims {lead}
construct the associated dimension system

## UnitSystem.__init__#assign:base_dict {lead}
create a dict linkin
this is possible since we have already verified that the base units
form a coherent system

## UnitSystem._base_units {lead}
order the base units in the same order than the dimensions in the
associated system, in order to ensure that we get always the same

## UnitSystem.__str__ {doc}

        Return the name of the system.

        If it does not exist, then it makes a list of symbols (or names) of
        the base dimensions.
        

## UnitSystem.extend {doc}
Extend the current system into a new one.

        Take the base and normal units of the current system to merge
        them to the base and normal units given in argument.
        If not provided, name and description are overridden by empty strings.
        

## UnitSystem.print_unit_base {doc}

        Useless method.

        DO NOT USE, use instead ``convert_to``.

        Give the string expression of a unit in term of the basis.

        Units are displayed by decreasing power.
        

## UnitSystem.dim {doc}

        Give the dimension of the system.

        That is return the number of units forming the basis.
        

## UnitSystem.is_consistent {doc}

        Check if the underlying dimension system is consistent.
        

## UnitSystem.is_consistent#return {lead}
test is performed in DimensionSystem
