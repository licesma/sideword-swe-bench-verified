---
style: plain
---

## recurrence_memo {doc}

    Memo decorator for sequences defined by recurrence

    See usage examples e.g. in the specfun/combinatorial module
    

## assoc_recurrence_memo {doc}

    Memo decorator for associated sequences defined by recurrence starting from base

    base_seq(n) -- callable to get base sequence elements

    XXX works only for Pn0 = base_seq(0) cases
    XXX works only for m <= n cases
    

## assoc_recurrence_memo.decorator.g#for:i in range(L, n + 1)/assign:F_i0 {lead}
get base sequence

## assoc_recurrence_memo.decorator.g#for:i in range(L, n + 1)/for:j in range(1, i + 1) {lead}
XXX only works for m <= n cases
generate assoc sequence
