---
style: plain
---

## <module> {doc}
Functions for reordering operator expressions.

## _expand_powers {doc}

    Helper function for normal_ordered_form and normal_order: Expand a
    power expression to a multiplication expression so that that the
    expression can be handled by the normal ordering functions.
    

## _normal_ordered_form_factor {doc}

    Helper function for normal_ordered_form_factor: Write multiplication
    expression with bosonic or fermionic operators on normally ordered form,
    using the bosonic and fermionic commutation relations. The resulting
    operator expression is equivalent to the argument, but will in general be
    a sum of operator products instead of a simple product.
    

## _normal_ordered_form_factor#while:n < len(factors) - 1/if:isinstance(factors[n], BosonOp)/if:not isinstance(factors[n + 1], BosonOp) {lead}
boson

## _normal_ordered_form_factor#while:n < len(factors) - 1/if:isinstance(factors[n], BosonOp)/elif:isinstance(factors[n], FermionOp)/if:not isinstance(factors[n + 1], FermionOp) {lead}
fermion

## _normal_ordered_form_terms {doc}

    Helper function for normal_ordered_form: loop through each term in an
    addition expression and call _normal_ordered_form_factor to perform the
    factor to an normally ordered expression.
    

## _normal_order_factor {doc}

    Helper function for normal_order: Normal order a multiplication expression
    with bosonic or fermionic operators. In general the resulting operator
    expression will not be equivalent to original product.
    

## _normal_order_factor#while:n < len(factors) - 1/if:isinstance(factors[n], BosonOp) and factors[n].is_annihilation/if:not isinstance(factors[n + 1], BosonOp) {lead}
boson

## _normal_order_factor#while:n < len(factors) - 1/if:isinstance(factors[n], BosonOp) and factors[n].is_annihilation/elif:isinstance(factors[n], FermionOp) and factors[n].is_annihilation/if:not isinstance(factors[n + 1], FermionOp) {lead}
fermion

## _normal_order_terms {doc}

    Helper function for normal_order: look through each term in an addition
    expression and call _normal_order_factor to perform the normal ordering
    on the factors.
    
