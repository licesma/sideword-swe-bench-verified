---
style: plain
---

## <module> {doc}

Several methods to simplify expressions involving unit objects.


## dim_simplify {doc}

    NOTE: this function could be deprecated in the future.

    Simplify expression by recursively evaluating the dimension arguments.

    This function proceeds to a very rough dimensional analysis. It tries to
    simplify expression with dimensions, and it deletes all what multiplies a
    dimension without being a dimension. This is necessary to avoid strange
    behavior when Add(L, L) be transformed into Mul(2, L).
    

## quantity_simplify#assign:p {lead}
replace all prefixes with numerical values

## quantity_simplify#assign:d {lead}
replace all quantities of given dimension with a canonical
quantity, chosen from those in the expression

## check_dimensions {doc}
Return expr if there are not unitless values added to
    dimensional quantities, else raise a ValueError.

## check_dimensions#assign:adds {lead}
the case of adding a number to a dimensional quantity
is ignored for the sake of SymPy core routines, so this
function will raise an error now if such an addend is
found.
Also, when doing substitutions, multiplicative constants
might be introduced, so remove those now

## check_dimensions#assign:reps {lead}
clear multiplicative constants on Dimensions which may be
left after substitution
