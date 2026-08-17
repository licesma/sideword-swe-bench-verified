---
style: plain
---

## <module> {doc}

Physical quantities.


## Quantity {doc}

    Physical quantity: can be a unit of measure, a constant or a generic quantity.
    

## Quantity.__new__#if:not isinstance(abbrev, string_types) and not isinstance(abbrev, Symbol) {lead}
For Quantity(name, dim, scale, abbrev) to work like in the
old version of Sympy:

## Quantity.__new__#if:dimension is not None~2/call:obj.set_dimension {lead}
TODO: remove after deprecation:

## Quantity.__new__#if:scale_factor is not None~2/call:obj.set_scale_factor {lead}
TODO: remove after deprecation:

## Quantity.SI_quantity_dimension_map {lead~1}
\## Currently only SI is supported: ###

## Quantity.SI_quantity_dimension_map {lead~2}
Dimensional representations for the SI units:

## Quantity.SI_quantity_scale_factors {lead}
Scale factors in SI units:

## Quantity.set_dimension#if:unit_system != "SI"/raise:NotImplementedError {lead}
TODO: add support for more units and dimension systems:

## Quantity.set_scale_factor#if:unit_system != "SI"/raise:NotImplementedError {lead}
TODO: add support for more units and dimension systems:

## Quantity.set_scale_factor#assign:scale_factor~2 {lead}
replace all prefixes by their ratio to canonical units:

## Quantity.set_scale_factor#assign:scale_factor~3 {lead}
replace all quantities by their ratio to canonical units:

## Quantity.dimension#return {lead}
TODO: add support for units other than SI:

## Quantity.abbrev {doc}

        Symbol representing the unit name.

        Prepend the abbreviation with the prefix symbol if it is defines.
        

## Quantity.scale_factor {doc}

        Overall magnitude of the quantity as compared to the canonical units.
        

## Quantity._collect_factor_and_dimension {doc}
Return tuple with factor expression and dimension expression.

## Quantity.free_symbols {doc}
Return free symbols from quantity.
