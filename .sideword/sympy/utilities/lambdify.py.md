---
style: plain
---

## <module> {doc}

This module provides convenient functions to transform sympy expressions to
lambda functions which can be used to calculate numerical values very fast.


## MATH {lead}
These are the namespaces the lambda functions will use.

## MATH_DEFAULT {lead}
Default namespaces, letting us define translations that can't be defined
by simple variable maps, like I => 1j
These are separate from the names above because the above names are modified
throughout this file, whereas these should remain unmodified.

## MATH_TRANSLATIONS {lead}
Mappings between sympy and other modules function names.

## MPMATH_TRANSLATIONS#key:oo {lead}
"lowergamma":"lower_gamma",

## MPMATH_TRANSLATIONS#key:LambertW {lead}
"uppergamma":"upper_gamma",

## MODULES {lead}
Available modules:

## _import {doc}

    Creates a global translation dictionary for module.

    The argument module has to be one of the following strings: "math",
    "mpmath", "numpy", "sympy", "tensorflow".
    These dictionaries map names of python functions to their equivalent in
    other modules.
    

## _import#if:namespace != namespace_default {lead}
Clear namespace or exit

## _import#if:namespace != namespace_default/if:reload {lead}
The namespace was already generated, don't do it again if not forced.

## _import#for:sympyname, translation in translations.items() {lead}
Add translated names to namespace

## _import#if:'Abs' not in namespace {lead}
For computing the modulus of a sympy expression we use the builtin abs
function, instead of the previously used fabs function for all
translation modules. This is because the fabs function in the math
module does not accept complex valued arguments. (see issue 9474). The
only exception, where we don't use the builtin abs function is the
mpmath translation module, because mpmath.fabs returns mpf objects in
contrast to abs().

## lambdify#assign:module_provided {lead}
If the user hasn't specified any modules, use what is available.

## lambdify#if:modules is None/try/except:ImportError/assign:modules {lead}
Use either numpy (if available) or python.math where possible.
XXX: This leads to different behaviour on different systems and
     might be the reason for irreproducible errors.

## lambdify#assign:namespaces {lead}
Get the needed namespaces.

## lambdify#if:use_imps {lead}
First find any function implementations

## lambdify#if:isinstance(modules, (dict, str)) or not hasattr(modules, '__iter__') {lead}
Check for dict before iterating

## lambdify#if:isinstance(modules, (dict, str)) or not hasattr(modules, '__iter__')/else/if:_module_present('numexpr', modules) and len(modules) > 1 {lead}
consistency check

## lambdify#assign:namespace {lead}
fill namespace with first having highest priority

## lambdify#if:hasattr(expr, "atoms")/assign:syms {lead}
Try if you can extract symbols from the expression.
Move on if expr.atoms in not implemented.

## lambdify#if:not iterable(args) {lead}
Get the names of the args, for creating a docstring

## lambdify#assign:callers_local_vars {lead}
Grab the callers frame, for getting the names by inspection (if needed)

## lambdify#for:n, var in enumerate(args)/if:hasattr(var, 'name')/else/assign:name_list {lead}
It's an iterable. Try to get name by inspection of calling frame.

## lambdify#for:n, var in enumerate(args)/if:hasattr(var, 'name')/else/if:len(name_list) == 1/else/call:names.append {lead}
Cannot infer name with certainty. arg_# will have to do.

## lambdify#assign:lstr {lead}
Create lambda function.

## lambdify#call:namespace.update {lead}
Provide lambda expression with builtins, and compatible implementation of range

## lambdify#if:module_provided and _module_present('numpy',namespaces) {lead}
For numpy lambdify, wrap all input arguments in arrays.
This is a fix for gh-11306.

## lambdify#assign:sig~1 {lead}
Apply the docstring

## _get_namespace {doc}

    This is used by _lambdify to parse its arguments.
    

## lambdastr#import:sympy.matrices {lead}
Transforming everything to strings.

## lambdastr#if:printer is not None/else/import:sympy.printing.lambdarepr {lead}
XXX: This has to be done here because of circular imports

## lambdastr.sub_args#if:isinstance(args, str)/else/if:isinstance(args, (Function, Symbol)) {lead}
Sub in dummy variables for functions or symbols

## lambdastr.isiter {lead}
Transform args

## lambdastr#if:dummify~2 {lead}
Transform expr

## _imp_namespace#import:sympy.core.function {lead}
Delayed import to avoid circular imports

## _imp_namespace#if:is_sequence(expr) {lead}
tuples, lists, dicts are valid expressions

## _imp_namespace#if:is_sequence(expr)/elif:isinstance(expr, dict)/for:key, val in expr.items()/call:_imp_namespace~1 {lead}
functions can be in dictionary keys

## _imp_namespace#assign:func {lead}
sympy expressions may be Functions themselves

## _imp_namespace#if:hasattr(expr, 'args') {lead}
and / or they may take Functions as arguments

## implemented_function#import:sympy.core.function {lead}
Delayed import to avoid circular imports

## implemented_function#assign:_extra_kwargs {lead}
if name, create function to hold implementation

## implemented_function#if:isinstance(symfunc, string_types)/assign:symfunc {lead}
Keyword arguments to UndefinedFunction are added as attributes to
the created class.
