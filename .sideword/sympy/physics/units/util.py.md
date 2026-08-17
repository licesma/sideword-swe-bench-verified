---
style: plain
---

## <module> {doc}

Several methods to simplify expressions involving unit objects.


## quantity_simplify#assign:p {lead}
replace all prefixes with numerical values

## quantity_simplify#assign:d {lead}
replace all quantities of given dimension with a canonical
quantity, chosen from those in the expression

## quantity_simplify#if:across_dimensions/if:unit_system is None {lead}
combine quantities of different dimensions into a single
quantity that is equivalent to the original expression

## quantity_simplify#if:across_dimensions/if:target_dimension is None/return {lead}
if we can't find a target dimension, we can't do anything. unsure how to handle this case.

## check_dimensions {doc}
Return expr if units in addends have the same
    base dimensions, else raise a ValueError.

## check_dimensions#param:expr {post}
the case of adding a number to a dimensional quantity
is ignored for the sake of SymPy core routines, so this
function will raise an error now if such an addend is
found.
Also, when doing substitutions, multiplicative constants
might be introduced, so remove those now

## check_dimensions.addDict {doc}
Merge dictionaries by adding values of common keys and
        removing keys with value of 0.

## check_dimensions#assign:reps {lead}
clear multiplicative constants on Dimensions which may be
left after substitution
