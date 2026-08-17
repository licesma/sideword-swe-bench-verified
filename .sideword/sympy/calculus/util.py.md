---
style: plain
---

## function_range#if:period == S.Zero/return {lead}
the expression is constant wrt symbol

## not_empty_in#if:len(syms) == 0 {lead}
TODO: handle piecewise defined functions
TODO: handle transcendental functions
TODO: handle multivariate functions

## not_empty_in.elm_domain {doc}
 Finds the domain of an expression in any given interval 

## not_empty_in.elm_domain#assign:expr_with_sing {lead}
domain in the interval

## periodicity._check {doc}
Return the checked period or raise an error.

## periodicity#if:isinstance(f, Abs)/if:isinstance(arg, (sec, csc, cos))/assign:arg {lead}
all but tan and cot might have a
a period that is half as large
so recast as sin

## periodicity#if:isinstance(f, Abs)/if:period is not None and isinstance(arg, sin)/assign:orig_f {lead}
the argument of Abs was a trigonometric other than
cot or tan; test to see if the half-period
is valid. Abs(arg) has behaviour equivalent to
orig_f, so use that for test:

## periodicity#if:isinstance(f, Abs)/if:period is not None and isinstance(arg, sin)/try/except:NotImplementedError {post}
else let new orig_f and period be
checked below

## periodicity#if:f.is_Pow and f.base != S.Exp1/elif:isinstance(f, Mod)/if:a == symbol/elif:a.is_polynomial(symbol) and degree(a, symbol) == 1 and symbol not in n.free_symbols {lead}
check if 'f' is linear in 'symbol'

## periodicity#if:f.is_Pow and f.base != S.Exp1/elif:isinstance(f, Piecewise)/pass {trail}
not handling Piecewise yet as the return type is not favorable

## periodicity#if:f.is_Pow and f.base != S.Exp1/elif:period is None/if:num_of_gs > 1/for:index, g in enumerate(reversed(g_s))/if:g not in (orig_f, f) {trail}
Fix for issue 12620

## _periodicity {doc}

    Helper for `periodicity` to find the period of a list of simpler
    functions.
    It uses the `lcim` method to find the least common period of
    all the functions.

    Parameters
    ==========

    args : Tuple of :py:class:`~.Symbol`
        All the symbols present in a function.

    symbol : :py:class:`~.Symbol`
        The symbol over which the function is to be evaluated.

    Returns
    =======

    period
        The least common period of the function for all the symbols
        of the function.
        ``None`` if for at least one of the symbols the function is aperiodic.

    
