---
style: plain
---

## heuristics {doc}
Computes the limit of an expression term-wise.
    Parameters are the same as for the ``limit`` function.
    Works with the arguments of expression ``e`` one by one, computing
    the limit of each and then combining the results. This approach
    works only for simple limits, but it is fast.
    

## heuristics#if:abs(z0) is S.Infinity/elif:e.is_Mul or e.is_Add or e.is_Pow or e.is_Function/for:a in e.args/if:l.has(S.Infinity) and l.is_finite is None/if:isinstance(e, Add)/if:not isinstance(m, Mul)~1 {trail}
try together

## heuristics#if:abs(z0) is S.Infinity/elif:e.is_Mul or e.is_Add or e.is_Pow or e.is_Function/for:a in e.args/if:l.has(S.Infinity) and l.is_finite is None/if:isinstance(e, Add)/if:not isinstance(m, Mul)~2 {trail}
try factor if the previous methods failed

## Limit.doit {doc}
Evaluates the limit.

        Parameters
        ==========

        deep : bool, optional (default: True)
            Invoke the ``doit`` method of the expressions involved before
            taking the limit.

        hints : optional keyword arguments
            To be passed to ``doit`` methods; only used if deep is True.
        

## Limit.doit#if:e.has(Float)/import:sympy.simplify.simplify {lead}
Convert floats like 0.5 to exact SymPy numbers like S.Half, to
prevent rounding errors which can lead to unexpected execution
of conditional blocks that work on comparisons
Also see comments in https://github.com/sympy/sympy/issues/19453

## Limit.doit#if:e.is_meromorphic(z, z0)/if:abs(z0) is S.Infinity/assign:cdir {lead}
cdir changes sign as oo- should become 0+

## Limit.doit#if:abs(z0) is S.Infinity/assign:cdir {lead}
cdir changes sign as oo- should become 0+

## Limit.doit#try~1/except:(ValueError, NotImplementedError, PoleError)/import:sympy.simplify.powsimp {lead}
The NotImplementedError catching is for custom functions

## Limit.doit#if:z0.is_extended_positive {lead}
gruntz fails on factorials but works with the gamma function
If no factorial term is present, e should remain unchanged.
factorial is defined to be zero for negative inputs (which
differs from gamma) so only rewrite for positive z0.
