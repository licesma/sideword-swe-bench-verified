---
style: plain
---

## iterargs#for:i in args/try/except:TypeError/pass {trail}
for cases like f being an arg

## iterfreeargs#for:i in args/try/except:TypeError/pass {trail}
for cases like f being an arg

## preorder_traversal._preorder_traversal#if:isinstance(node, Basic)/if:not keys and hasattr(node, '_argset')/assign:args {lead}
LatticeOp keeps args as a set. We should use this if we
don't care about the order, to prevent unnecessary sorting.

## bottom_up {doc}
Apply ``F`` to all expressions in an expression tree from the
    bottom up. If ``atoms`` is True, apply ``F`` even if there are no args;
    if ``nonbasic`` is True, try to apply ``F`` to non-Basic objects.
    
