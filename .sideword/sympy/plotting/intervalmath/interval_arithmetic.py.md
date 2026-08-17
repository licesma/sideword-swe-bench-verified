---
style: plain
---

## <module> {doc}

Interval Arithmetic for plotting.
This module does not implement interval arithmetic accurately and
hence cannot be used for purposes other than plotting. If you want
to use interval arithmetic, use mpmath's interval arithmetic.

The module implements interval arithmetic using numpy and
python floating points. The rounding up and down is not handled
and hence this is not an accurate implementation of interval
arithmetic.

The module uses numpy for speed which cannot be achieved with mpmath.


## <module> {lead~1}
Q: Why use numpy? Why not simply use mpmath's interval arithmetic?
A: mpmath's interval arithmetic simulates a floating point unit
and hence is slow, while numpy evaluations are orders of magnitude
faster.

## <module> {lead~2}
Q: Why create a separate class for intervals? Why not use SymPy's
Interval Sets?
A: The functionalities that will be required for plotting is quite
different from what Interval Sets implement.

## <module>#import:sympy.core.logic {lead~1}
Q: Why is rounding up and down according to IEEE754 not handled?
A: It is not possible to do it in both numpy and python. An external
library has to used, which defeats the whole purpose i.e., speed. Also
rounding is handled for very few functions in those libraries.

## <module>#import:sympy.core.logic {lead~2}
Q Will my plots be affected?
A It will not affect most of the plots. The interval arithmetic
module based suffers the same problems as that of floating point
arithmetic.

## interval {doc}
 Represents an interval containing floating points as start and
    end of the interval
    The is_valid variable tracks whether the interval obtained as the
    result of the function is in the domain and is continuous.
    - True: Represents the interval result of a function is continuous and
            in the domain of the function.
    - False: The interval argument of the function was not in the domain of
             the function, hence the is_valid of the result interval is False
    - None: The function was not continuous over the interval or
            the function's argument interval is partly in the domain of the
            function

    A comparison between an interval and a real number, or a
    comparison between two intervals may return ``intervalMembership``
    of two 3-valued logic values.
    

## interval.__truediv__#if:not self.is_valid {lead}
Both None and False are handled

## interval.__truediv__#if:not self.is_valid/return {lead}
Don't divide as the value is not valid

## interval.__truediv__#if:isinstance(other, (int, float))/if:other == 0/return {lead}
Divide by zero encountered. valid nowhere

## interval.__truediv__#if:isinstance(other, (int, float))/elif:isinstance(other, interval)/if:other.is_valid is False or self.is_valid is False/else/if:0 in other {lead}
denominator contains both signs, i.e. being divided by zero
return the whole real line with is_valid = None

## interval.__truediv__#if:isinstance(other, (int, float))/elif:isinstance(other, interval)/if:other.is_valid is False or self.is_valid is False/else/assign:this {lead}
denominator negative

## interval.__truediv__#if:isinstance(other, (int, float))/elif:isinstance(other, interval)/if:other.is_valid is False or self.is_valid is False/else/assign:inters {lead}
denominator positive

## interval.__pow__#import:.lib_interval {lead}
Implements only power to an integer.

## interval.__rpow__#if:isinstance(other, (float, int))/if:not self.is_valid/return {lead}
Don't do anything

## _pow_float {doc}
Evaluates an interval raised to a floating point.

## _pow_int {doc}
Evaluates an interval raised to an integer power
