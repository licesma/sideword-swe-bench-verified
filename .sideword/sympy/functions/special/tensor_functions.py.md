---
style: plain
---

## Eijk {lead}
\##############################################################################
\##################### Kronecker Delta, Levi-Civita etc. ######################
\##############################################################################

## Eijk {doc}

    Represent the Levi-Civita symbol.

    This is just compatibility wrapper to ``LeviCivita()``.

    See Also
    ========

    LeviCivita

    

## eval_levicivita {doc}
Evaluate Levi-Civita symbol.

## eval_levicivita#return {post}
converting factorial(i) to int is slightly faster

## KroneckerDelta.eval#if:i is not min(i, j, key=default_sort_key) {lead}
to make KroneckerDelta canonical
following lines will check if inputs are in order
if not, will return KroneckerDelta with correct order

## KroneckerDelta.indices_contain_equal_information#return {lead}
if both indices are general we are True, else false

## KroneckerDelta._get_preferred_index {doc}

        Returns the index which is preferred to keep in the final expression.

        The preferred index is the index with more information regarding fermi
        level.  If indices contain same information, index 0 is returned.
        
