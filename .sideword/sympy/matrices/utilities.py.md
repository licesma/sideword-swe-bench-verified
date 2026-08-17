---
style: plain
---

## _dotprodsimp {doc}
Wrapper for simplify.dotprodsimp to avoid circular imports.

## _get_intermediate_simp {doc}
Support function for controlling intermediate simplification. Returns a
    simplification function according to the global setting of dotprodsimp
    operation.

    ``deffunc``     - Function to be used by default.
    ``offfunc``     - Function to be used if dotprodsimp has been turned off.
    ``onfunc``      - Function to be used if dotprodsimp has been turned on.
    ``dotprodsimp`` - True, False or None. Will be overridden by global
                      _dotprodsimp_state.state if that is not None.
    

## _get_intermediate_simp#return {trail}
None, None

## _get_intermediate_simp_bool {doc}
Same as ``_get_intermediate_simp`` but returns bools instead of functions
    by default.

## _iszero {doc}
Returns True if x is zero.

## _is_zero_after_expand_mul {doc}
Tests by expand_mul only, suitable for polynomials and rational
    functions.

## _simplify {doc}
 Wrapper to avoid circular imports. 
