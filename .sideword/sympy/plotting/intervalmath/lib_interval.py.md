---
style: plain
---

## <module> {doc}
 The module contains implemented functions for interval arithmetic.

## exp {lead}
Monotonic

## exp {doc}
evaluates the exponential of an interval

## log {lead}
Monotonic

## log {doc}
evaluates the natural logarithm of an interval

## log10 {lead}
Monotonic

## log10 {doc}
evaluates the logarithm to the base 10 of an interval

## atan {lead}
Monotonic

## atan {doc}
evaluates the tan inverse of an interval

## sin {lead}
periodic

## sin {doc}
evaluates the sine of an interval

## sin#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:nb - na > 4/else/if:(na - 1) // 4 != (nb - 1) // 4/assign:end {lead}
sin has max

## sin#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:nb - na > 4/else/if:(na - 3) // 4 != (nb - 3) // 4/assign:start {lead}
sin has min

## cos {lead}
periodic

## cos {doc}
Evaluates the cos of an interval

## cos#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:nb - na > 4/return {lead}
differ more than 2*pi

## cos#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:nb - na > 4/elif:na == nb/return {lead}
in the same quadarant

## cos#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:nb - na > 4/else/if:(na) // 4 != (nb) // 4/assign:end {lead}
cos has max

## cos#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:nb - na > 4/else/if:(na - 2) // 4 != (nb - 2) // 4/assign:start {lead}
cos has min

## tan {doc}
Evaluates the tan of an interval

## sqrt {lead}
Monotonic

## sqrt {doc}
Evaluates the square root of an interval

## sqrt#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.end < 0 {lead}
Outside the domain

## sqrt#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.end < 0/elif:x.start < 0 {lead}
Partially outside the domain

## imin {doc}
Evaluates the minimum of a list of intervals

## imax {doc}
Evaluates the maximum of a list of intervals

## sinh {lead}
Monotonic

## sinh {doc}
Evaluates the hyperbolic sine of an interval

## cosh {doc}
Evaluates the hyperbolic cos of an interval

## cosh#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.start < 0 and x.end > 0 {lead}
both signs

## cosh#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.start < 0 and x.end > 0/else/assign:start {lead}
Monotonic

## tanh {lead}
Monotonic

## tanh {doc}
Evaluates the hyperbolic tan of an interval

## asin {doc}
Evaluates the inverse sine of an interval

## asin#if:isinstance(x, (int, float))/if:abs(x) > 1 {lead}
Outside the domain

## asin#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False or x.start > 1 or x.end < -1 {lead}
Outside the domain

## asin#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False or x.start > 1 or x.end < -1/elif:x.start < -1 or x.end > 1 {lead}
Partially outside the domain

## acos {doc}
Evaluates the inverse cos of an interval

## acos#if:isinstance(x, (int, float))/if:abs(x) > 1/return {lead}
Outside the domain

## acos#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False or x.start > 1 or x.end < -1 {lead}
Outside the domain

## acos#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False or x.start > 1 or x.end < -1/elif:x.start < -1 or x.end > 1 {lead}
Partially outside the domain

## ceil {doc}
Evaluates the ceiling of an interval

## ceil#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False/else/if:start == end {lead}
Continuous over the interval

## ceil#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False/else/if:start == end/else/return {lead}
Not continuous over the interval

## floor {doc}
Evaluates the floor of an interval

## floor#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False/else/if:start == end {lead}
continuous over the argument

## floor#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False/else/if:start == end/else/return {lead}
not continuous over the interval

## acosh {doc}
Evaluates the inverse hyperbolic cosine of an interval

## acosh#if:isinstance(x, (int, float))/if:x < 1 {lead}
Outside the domain

## acosh#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.end < 1 {lead}
Outside the domain

## acosh#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.end < 1/elif:x.start < 1 {lead}
Partly outside the domain

## asinh {lead}
Monotonic

## asinh {doc}
Evaluates the inverse hyperbolic sine of an interval

## atanh {doc}
Evaluates the inverse hyperbolic tangent of an interval

## atanh#if:isinstance(x, (int, float))/if:abs(x) >= 1 {lead}
Outside the domain

## atanh#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False or x.start >= 1 or x.end <= -1 {lead}
outside the domain

## atanh#if:isinstance(x, (int, float))/elif:isinstance(x, interval)/if:x.is_valid is False or x.start >= 1 or x.end <= -1/elif:x.start <= -1 or x.end >= 1 {lead}
partly outside the domain

## And {lead}
Three valued logic for interval plotting.

## And {doc}
Defines the three valued ``And`` behaviour for a 2-tuple of
     three valued logic values

## Or {doc}
Defines the three valued ``Or`` behaviour for a 2-tuple of
     three valued logic values
