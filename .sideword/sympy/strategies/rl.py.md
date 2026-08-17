---
style: plain
---

## <module> {doc}
 Generic Rules for SymPy

This file assumes knowledge of Basic and little else.


## rm_id {lead}
Functions that create rules

## rm_id.ident_remove {doc}
 Remove identities 

## rm_id.ident_remove#if:sum(ids) == 0 {trail}
No identities. Common case

## rm_id.ident_remove#if:sum(ids) == 0/elif:sum(ids) != len(ids) {trail}
there is at least one non-identity

## glom.conglomerate {doc}
 Conglomerate together identical args x + x -> 2x 

## subs {doc}
 Replace expressions exactly 

## unpack {lead}
Functions that are rules

## flatten {doc}
 Flatten T(a, b, T(c, d), T2(e)) to T(a, b, c, d, T2(e)) 

## rebuild {doc}
 Rebuild a SymPy tree.

    Explanation
    ===========

    This function recursively calls constructors in the expression tree.
    This forces canonicalization and removes ugliness introduced by the use of
    Basic.__new__
    
