---
style: plain
---

## <module> {doc}
 Tools for doing common subexpression elimination.


## basic_optimizations {lead}
(preprocessor, postprocessor) pairs which are commonly useful. They should
each take a SymPy expression and return a possibly transformed expression.
When used in the function ``cse()``, the target expressions will be transformed
by each of the preprocessor functions in order. After the common
subexpressions are eliminated, each resulting expression will have the
postprocessor functions transform them in *reverse* order in order to undo the
transformation if necessary. This allows the algorithm to operate on
a representation of the expressions that allows for more optimization
opportunities.
``None`` can be used to specify no transformation for either the preprocessor or
postprocessor.

## reps_toposort {lead}
sometimes we want the output in a different format; non-trivial
transformations can be put here for users
===============================================================

## cse_release_variables#assign:e {lead}
sort e so those with most sub-expressions appear first

## cse_release_variables#while:i >= 0/if:c {trail}
sorting for canonical results

## preprocess_for_cse {lead}
====end of cse postprocess idioms===========================

## preprocess_for_cse {doc}
 Preprocess an expression to optimize for common subexpression
    elimination.

    Parameters
    ==========

    expr : SymPy expression
        The target expression to optimize.
    optimizations : list of (callable, callable) pairs
        The (preprocessor, postprocessor) pairs.

    Returns
    =======

    expr : SymPy expression
        The transformed expression.
    

## postprocess_for_cse {doc}
Postprocess an expression after common subexpression elimination to
    return the expression to canonical SymPy form.

    Parameters
    ==========

    expr : SymPy expression
        The target expression to transform.
    optimizations : list of (callable, callable) pairs, optional
        The (preprocessor, postprocessor) pairs.  The postprocessors will be
        applied in reversed order to undo the effects of the preprocessors
        correctly.

    Returns
    =======

    expr : SymPy expression
        The transformed expression.
    

## FuncArgTracker {doc}

    A class which manages a mapping from functions to arguments and an inverse
    mapping from arguments to functions.
    

## FuncArgTracker.value_numbers {lead}
To minimize the number of symbolic comparisons, all function arguments
get assigned a value number.

## FuncArgTracker.arg_to_funcset {lead}
Both of these maps use integer indices for arguments / functions.

## FuncArgTracker.get_args_in_value_order {doc}

        Return the list of arguments in sorted order according to their value
        numbers.
        

## FuncArgTracker.get_or_add_value_number {doc}

        Return the value number for the given argument.
        

## FuncArgTracker.stop_arg_tracking {doc}

        Remove the function func_i from the argument to function mapping.
        

## FuncArgTracker.get_common_arg_candidates {doc}
Return a dict whose keys are function numbers. The entries of the dict are
        the number of arguments said function has in common with
        ``argset``. Entries have at least 2 items in common.  All keys have
        value at least ``min_func_i``.
        

## FuncArgTracker.get_common_arg_candidates#assign:largest_funcset {lead}
As an optimization below, we handle the largest funcset separately from
the others.

## FuncArgTracker.get_common_arg_candidates#assign:(smaller_funcs_container, larger_funcs_container) {lead}
We pick the smaller of the two containers (count_map, largest_funcset)
to iterate over to reduce the number of iterations needed.

## FuncArgTracker.get_common_arg_candidates#for:func_i in smaller_funcs_container/if:count_map[func_i] < 1 {lead}
Not already in count_map? It can't possibly be in the output, so
skip it.

## FuncArgTracker.get_subset_candidates {doc}

        Return a set of functions each of which whose argument list contains
        ``argset``, optionally filtered only to contain functions in
        ``restrict_to_funcset``.
        

## FuncArgTracker.update_func_argset {doc}

        Update a function with a new set of arguments.
        

## match_common_args {doc}

    Recognize and extract common subexpressions of function arguments within a
    set of function calls. For instance, for the following function calls::

        x + z + y
        sin(x + y)

    this will extract a common subexpression of `x + y`::

        w = x + y
        w + z
        sin(w)

    The function we work with is assumed to be associative and commutative.

    Parameters
    ==========

    func_class: class
        The function class (e.g. Add, Mul)
    funcs: list of functions
        A list of function calls.
    opt_subs: dict
        A dictionary of substitutions which this function may update.
    

## match_common_args#assign:funcs {lead}
Sort to ensure that whole-function subexpressions come before the items
that use them.

## match_common_args#for:i in range(len(funcs))/assign:common_arg_candidates {lead}
Sort the candidates in order of match size.
This makes us try combining smaller matches first.

## match_common_args#for:i in range(len(funcs))/while:common_arg_candidates/if:len(com_args) <= 1/continue {lead}
This may happen if a set of common arguments was already
combined in a previous iteration.

## match_common_args#for:i in range(len(funcs))/while:common_arg_candidates/assign:diff_i {lead}
For all sets, replace the common symbols by the function
over them, to allow recursive matches.

## match_common_args#for:i in range(len(funcs))/while:common_arg_candidates/if:diff_i/assign:com_func {lead}
com_func needs to be unevaluated to allow for recursive matches.

## match_common_args#for:i in range(len(funcs))/while:common_arg_candidates/if:diff_i/else/assign:com_func_number {lead}
Treat the whole expression as a CSE.

The reason this needs to be done is somewhat subtle. Within
tree_cse(), to_eliminate only contains expressions that are
seen more than once. The problem is unevaluated expressions
do not compare equal to the evaluated equivalent. So
tree_cse() won't mark funcs[i] as a CSE if we use an
unevaluated version.

## opt_cse#assign:commutative_muls {lead}
split muls into commutative

## tree_cse {doc}
Perform raw CSE on expression tree, taking opt_subs into account.

    Parameters
    ==========

    exprs : list of SymPy expressions
        The expressions to reduce.
    symbols : infinite iterator yielding unique Symbols
        The symbols used to label the common subexpressions which are pulled
        out.
    opt_subs : dictionary of expression substitutions
        The expressions to be substituted before any CSE action is performed.
    order : string, 'none' or 'canonical'
        The order by which Mul and Add arguments are processed. For large
        expressions where speed is a concern, use the setting order='none'.
    ignore : iterable of Symbols
        Substitutions containing any Symbol from ``ignore`` will be ignored.
    

## tree_cse#assign:to_eliminate {lead}
\# Find repeated sub-expressions

## tree_cse#assign:symbols {lead~1}
\# Rebuild tree

## tree_cse#assign:symbols {lead~2}
Remove symbols from the generator that conflict with names in the expressions.

## tree_cse._rebuild#if:order != 'none' {lead}
If enabled, parse Muls and Adds arguments by order to ensure
replacement order independent from hashes

## cse#if:isinstance(exprs, (Basic, MatrixBase)) {lead}
Handle the case if just one expression was passed.

## cse#assign:reduced_exprs~1 {lead}
Preprocess the expressions to give us better optimization opportunities.

## cse#if:symbols is None/else/assign:symbols {lead}
In case we get passed an iterable with an __iter__ method instead of
an actual iterator.

## cse#assign:opt_subs {lead}
Find other optimization opportunities.

## cse#assign:replacements, reduced_exprs {lead}
Main CSE algorithm.

## cse#assign:exprs~2 {lead}
Postprocess the expressions to return the expressions to canonical form.

## cse#for:i, e in enumerate(exprs) {lead}
Get the matrices back

## _cse_homogeneous#if:isinstance(exprs, dict)/assign:keys/arg:exprs.keys() {trail}
In order to guarantee the order of the elements.

## _cse_homogeneous#try/except:TypeError {trail}
For example 'mpf' objects
