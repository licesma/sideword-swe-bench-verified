---
style: plain
---

## <module> {doc}

Physical quantities.


## Quantity {doc}

    Physical quantity: can be a unit of measure, a constant or a generic quantity.
    

## Quantity.__new__#if:not isinstance(abbrev, str) and not isinstance(abbrev, Symbol) {lead}
For Quantity(name, dim, scale, abbrev) to work like in the
old version of SymPy:

## Quantity.__new__#assign:cls._is_prefixed {lead}
HACK: These are here purely for type checking. They actually get assigned below.

## Quantity.__new__#if:dimension is not None~2/with:ignore_warnings(SymPyDeprecationWarning) {lead}
TODO: remove after deprecation:

## Quantity.__new__#if:scale_factor is not None~2/with:ignore_warnings(SymPyDeprecationWarning) {lead}
TODO: remove after deprecation:

## Quantity.set_global_relative_scale_factor {doc}

        Setting a scale factor that is valid across all unit system.
        

## Quantity.set_global_relative_scale_factor#assign:scale_factor~2 {lead}
replace all prefixes by their ratio to canonical units:

## Quantity.abbrev {doc}

        Symbol representing the unit name.

        Prepend the abbreviation with the prefix symbol if it is defines.
        

## Quantity.scale_factor {doc}

        Overall magnitude of the quantity as compared to the canonical units.
        

## Quantity._collect_factor_and_dimension {doc}
Return tuple with scale factor expression and dimension expression.

## Quantity.free_symbols {doc}
Return free symbols from quantity.

## Quantity.is_prefixed {doc}
Whether or not the quantity is prefixed. Eg. `kilogram` is prefixed, but `gram` is not.

## PhysicalConstant {doc}
Represents a physical constant, eg. `speed_of_light` or `avogadro_constant`.
