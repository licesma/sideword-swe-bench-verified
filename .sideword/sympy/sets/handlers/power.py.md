---
style: plain
---

## _set_pow~5 {doc}

    Powers in interval arithmetic
    https://en.wikipedia.org/wiki/Interval_arithmetic
    

## _set_pow~5#if:((s2 > s1) if exponent > 0 else (x.end > -x.start)) == True/assign:sleft {lead}
TODO: handle unevaluated condition.

## _set_pow~5#if:((s2 > s1) if exponent > 0 else (x.end > -x.start)) == True/else/assign:left_open {lead}
TODO: `s2 > s1` could be unevaluated.

## _set_pow~5#if:exponent.is_odd {lead}
Case where x.start < 0 and x.end > 0:

## _set_pow~6#if:b.start.is_nonnegative {lead}
TODO: add logic for open intervals?
