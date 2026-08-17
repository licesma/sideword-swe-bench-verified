---
style: plain
---

## <module> {doc}
Limits of sequences

## dominant#assign:comp/item:term0 {trail}
comparable terms

## limit_seq#assign:powers {lead}
If there is a negative term raised to a power involving n, or a
trigonometric function, then consider even and odd n separately.

## limit_seq#if:L1 is not None/else/if:expr.is_Add/elif:not expr.has(Sum) {lead}
Maybe the absolute value is easier to deal with (though not if
it has a Sum). If it tends to 0, the limit is 0.
