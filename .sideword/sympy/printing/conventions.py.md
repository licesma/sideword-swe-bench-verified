---
style: plain
---

## <module> {doc}

A few practical conventions common to all printers.


## split_super_sub#assign:m {lead}
Make a little exception when a name ends with digits, i.e. treat them
as a subscript too.

## requires_partial {doc}
Return whether a partial derivative symbol is required for printing

    This requires checking how many free variables there are,
    filtering out the ones that are integers. Some expressions do not have
    free variables. In that case, check its variable list explicitly to
    get the context of the expression.
    
