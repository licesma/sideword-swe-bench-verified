---
style: plain
---

## <module> {doc}

Physical quantities.


## Quantity {doc}

    Physical quantity: can be a unit of measure, a constant or a generic quantity.
    

## Quantity.__new__#assign:scale_factor~2 {lead}
replace all prefixes by their ratio to canonical units:

## Quantity.__new__#assign:scale_factor~3 {lead}
replace all quantities by their ratio to canonical units:

## Quantity.abbrev {doc}

        Symbol representing the unit name.

        Prepend the abbreviation with the prefix symbol if it is defines.
        

## Quantity.scale_factor {doc}

        Overall magnitude of the quantity as compared to the canonical units.
        

## Quantity._eval_Abs#return {lead}
FIXME prefer usage of self.__class__ or type(self) instead

## Quantity._collect_factor_and_dimension {doc}
Return tuple with factor expression and dimension expression.

## Quantity.free_symbols {doc}
Return free symbols from quantity.

## _Quantity_constructor_postprocessor_Add#param:expr {post}
Construction postprocessor for the addition,
checks for dimension mismatches of the addends, thus preventing
expressions like `meter + second` to be created.

## _Quantity_constructor_postprocessor_Add#assign:deset {lead~1}
do not raise if there are symbols

## _Quantity_constructor_postprocessor_Add#assign:deset {lead~2}
(free symbols could contain the units corrections)

## _Quantity_constructor_postprocessor_Add#if:len(deset) > 1 {lead}
If `deset` has more than one element, then some dimensions do not
match in the sum:
