---
style: plain
---

## Product._eval_is_zero#return {lead}
a Product is zero only if its term is zero.

## Product._eval_product#if:dif.is_Integer/elif:term.is_Add/if:q.is_Number/assign:p {lead}
There is expression, which couldn't change by
as_numer_denom(). E.g. n**(2/3) + 1 --> (n**(2/3) + 1, 1).
We have to catch this case.
