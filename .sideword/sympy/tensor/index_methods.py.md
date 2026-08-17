---
style: plain
---

## <module> {doc}
Module with functions operating on IndexedBase, Indexed and Idx objects

    - Check shape conformance
    - Determine indices in resulting expression

    etc.

    Methods in this module could be implemented by calling methods on Expr
    objects instead.  When things stabilize this could be a useful
    refactoring.


## _get_indices_Pow#assign:symmetries {lead}
FIXME: symmetries from power needs to check special cases, else nothing

## _get_indices_Add#assign:non_scalars {lead}
allow broadcast of scalars

## _get_indices_Add#if:not reduce(lambda x, y: x != y or y, syms)/else/assign:symmetries {lead}
FIXME: search for symmetries

## get_indices#if:isinstance(expr, Indexed) {lead~1}
We call ourself recursively to determine indices of sub expressions.

## get_indices#if:isinstance(expr, Indexed) {lead~2}
break recursion

## get_indices#if:isinstance(expr, Indexed)/else {lead}
recurse via specialized functions

## get_indices#if:isinstance(expr, Indexed)/else/if:expr.is_Mul/elif:isinstance(expr, Piecewise)/return {lead}
FIXME:  No support for Piecewise yet

## get_indices#if:isinstance(expr, Indexed)/else/if:expr.is_Mul/elif:isinstance(expr, Function)/assign:ind0 {lead}
Support ufunc like behaviour by returning indices from arguments.
Functions do not interpret repeated indices across argumnts
as summation

## get_indices#if:isinstance(expr, Indexed)/else/if:expr.is_Mul/elif:not expr.has(Indexed) {lead}
this test is expensive, so it should be at the end

## get_contraction_structure#if:isinstance(expr, Indexed) {lead}
We call ourself recursively to inspect sub expressions.

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:expr.is_Mul/assign:nested {lead}
recurse on every factor

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:expr.is_Pow or isinstance(expr, exp)/assign:b, e {lead}
recurse in base and exp separately.  If either has internal
contractions we must include ourselves as a key in the returned dict

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:expr.is_Add/assign:result {lead}
Note: we just collect all terms with identical summation indices, We
do nothing to identify equivalent terms here, as this would require
substitutions or pattern matching in expressions of unknown
complexity.

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:expr.is_Add/for:term in expr.args/assign:d {lead}
recurse on every term

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:isinstance(expr, Piecewise)/return {lead}
FIXME:  No support for Piecewise yet

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:isinstance(expr, Function)/assign:deeplist {lead}
Collect non-trivial contraction structures in each argument
We do not report repeated indices in separate arguments as a
contraction

## get_contraction_structure#if:isinstance(expr, Indexed)/elif:not expr.has(Indexed) {lead}
this test is expensive, so it should be at the end
