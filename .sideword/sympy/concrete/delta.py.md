---
style: plain
---

## <module> {doc}

This module implements sums and products containing the Kronecker Delta function.

References
==========

.. [1] http://mathworld.wolfram.com/KroneckerDelta.html



## _expand_delta {doc}

    Expand the first Add containing a simple KroneckerDelta.
    

## _has_simple_delta {doc}

    Returns True if ``expr`` is an expression that contains a KroneckerDelta
    that is simple in the index ``index``, meaning that this KroneckerDelta
    is nonzero for a single value of the index ``index``.
    

## _is_simple_delta {doc}

    Returns True if ``delta`` is a KroneckerDelta and is nonzero for a single
    value of the index ``index``.
    

## _remove_multiple_delta {doc}

    Evaluate products of KroneckerDelta's.
    

## _simplify_delta {doc}

    Rewrite a KroneckerDelta's indices in its simplest form.
    

## deltaproduct {doc}

    Handle products containing a KroneckerDelta.

    See Also
    ========

    deltasummation
    sympy.functions.special.tensor_functions.KroneckerDelta
    sympy.concrete.products.product
    

## deltaproduct#if:f.is_Add/assign:delta {lead}
Identify the term in the Add that has a simple KroneckerDelta

## deltasummation#assign:delta, expr {lead}
try to extract a simple KroneckerDelta term
