---
style: plain
---

## divergence#if:len(coord_sys) == 0/elif:len(coord_sys) == 1/assign:coord_sys {lead}
TODO: is case of many coord systems, this gets a random one:

## _diff_conditional {doc}

    First re-expresses expr in the system that base_scalar belongs to.
    If base_scalar appears in the re-expressed form, differentiates
    it wrt base_scalar.
    Else, returns 0
    
