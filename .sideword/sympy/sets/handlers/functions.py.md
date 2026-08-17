---
style: plain
---

## _set_function~3#import:sympy.series/item:limit {post}
TODO: handle functions with infinitely many solutions (eg, sin, tan)
TODO: handle multivariate functions

## _set_function~3#if:expr.is_Piecewise/for:(p_expr, p_cond) in expr.args/assign:domain_set {lead}
remove the part which has been `imaged`

## _set_function~3#if:len(sing) == 0/if:_start <= _end/if:start == _start and start not in solns {lead}
the minimum or maximum value can occur simultaneously
on both the edge of the interval and in some interior
point

## _set_function~6#if:is_function_invertible_in_set(f, x) {lead}
If the function is invertible, intersect the maps of the sets.

## _set_function~9#if:x not in expr.free_symbols or x in expr.diff(x).free_symbols {lead}
handle f that is linear in f's variable

## _set_function~9#if:self.start.is_finite/assign:F/arg:self.step*x + self.start {trail}
for i in range(len(self))

## _set_function~10#assign:c {lead}
f(x) + c and f(-x) + c cover the same integers
so choose the form that has the fewest negatives

## _set_function~10#if:match and match[a] and ( not match[a].atoms(Float) and not match[b].atoms(Float))/assign:a, b {lead}
canonical shift

## _set_function~10#if:match and match[a] and ( not match[a].atoms(Float) and not match[b].atoms(Float))/if:a in [1, -1]/assign:nonint {lead}
drop integer addends in b

## _set_function~10#if:match and match[a] and ( not match[a].atoms(Float) and not match[b].atoms(Float))/if:b.is_number and a.is_real/assign:br, bi {lead}
avoid Mod for complex numbers, #11391
