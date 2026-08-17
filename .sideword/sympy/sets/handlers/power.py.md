---
style: plain
---

## _~5 {doc}

    Powers in interval arithmetic
    https://en.wikipedia.org/wiki/Interval_arithmetic
    

## _~5#if:((s2 > s1) if exponent > 0 else (x.end > -x.start)) == True/assign:sleft {lead}
TODO: handle unevaluated condition.

## _~5#if:((s2 > s1) if exponent > 0 else (x.end > -x.start)) == True/else/assign:left_open {lead}
TODO: `s2 > s1` could be unevaluated.

## _~5#if:exponent.is_odd {lead}
Case where x.start < 0 and x.end > 0:

## _~6#if:b.start.is_nonnegative {lead}
TODO: add logic for open intervals?
