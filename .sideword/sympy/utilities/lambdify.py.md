---
style: plain
---

## <module> {doc}

This module provides convenient functions to transform SymPy expressions to
lambda functions which can be used to calculate numerical values very fast.


## <module>#import:sympy.external {lead}
Required despite static analysis claiming it is not used

## MATH_DEFAULT {lead}
Default namespaces, letting us define translations that can't be defined
by simple variable maps, like I => 1j

## MATH {lead}
These are the namespaces the lambda functions will use.
These are separate from the names above because they are modified
throughout this file, whereas the defaults should remain unmodified.

## MATH_TRANSLATIONS {lead}
Mappings between SymPy and other modules function names.

## MPMATH_TRANSLATIONS {lead}
NOTE: This dictionary is reused in Function._eval_evalf to allow subclasses
of Function to automatically evalf.

## MPMATH_TRANSLATIONS#key:oo {lead}
"lowergamma":"lower_gamma",

## MPMATH_TRANSLATIONS#key:LambertW {lead}
"uppergamma":"upper_gamma",

## MODULES {lead}
Available modules:

## _import {doc}

    Creates a global translation dictionary for module.

    The argument module has to be one of the following strings: "math",
    "mpmath", "numpy", "sympy", "tensorflow", "jax".
    These dictionaries map names of Python functions to their equivalent in
    other modules.
    

## _import#if:namespace != namespace_default {lead}
Clear namespace or exit

## _import#if:namespace != namespace_default/if:reload {lead}
The namespace was already generated, don't do it again if not forced.

## _import#for:sympyname, translation in translations.items() {lead}
Add translated names to namespace

## _import#if:'Abs' not in namespace {lead}
For computing the modulus of a SymPy expression we use the builtin abs
function, instead of the previously used fabs function for all
translation modules. This is because the fabs function in the math
module does not accept complex valued arguments. (see issue 9474). The
only exception, where we don't use the builtin abs function is the
mpmath translation module, because mpmath.fabs returns mpf objects in
contrast to abs().

## _lambdify_generated_counter {lead}
Used for dynamically generated filenames that are inserted into the
linecache.

## lambdify#if:modules is None {lead}
If the user hasn't specified any modules, use what is available.

## lambdify#if:modules is None/try/except:ImportError/try/except:ImportError/assign:modules {lead}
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

## lambdify#assign:iterable_args {lead}
Get the names of the args, for creating a docstring

## lambdify#assign:callers_local_vars {lead}
Grab the callers frame, for getting the names by inspection (if needed)

## lambdify#for:n, var in enumerate(iterable_args)/if:hasattr(var, 'name')/else/assign:name_list {lead}
It's an iterable. Try to get name by inspection of calling frame.

## lambdify#for:n, var in enumerate(iterable_args)/if:hasattr(var, 'name')/else/if:len(name_list) == 1/else/call:names.append {lead}
Cannot infer name with certainty. arg_# will have to do.

## lambdify#assign:funcname {lead}
Create the function definition code and execute it

## lambdify#assign:imp_mod_lines {lead}
Collect the module imports from the code printers.

## lambdify#for:mod, keys in (getattr(printer, 'module_imports', None) or {}).items()/for:k in keys/if:k not in namespace/try/except:ImportError/assign:ln {lead}
Tensorflow 2.0 has issues with importing a specific
function from its submodule.
https://github.com/tensorflow/tensorflow/issues/33022

## lambdify#call:namespace.update {lead}
Provide lambda expression with builtins, and compatible implementation of range

## lambdify#assign:linecache.cache[filename] {lead}
mtime has to be None or else linecache.checkcache will remove it

## lambdify#assign:sig~1 {lead}
Apply the docstring

## _get_namespace {doc}

    This is used by _lambdify to parse its arguments.
    

## _recursive_to_string {doc}
Functions in lambdify accept both SymPy types and non-SymPy types such as python
    lists and tuples. This method ensures that we only call the doprint method of the
    printer with SymPy types (so that the printer safely can use SymPy-methods).

## lambdastr#import:sympy.matrices {lead}
Transforming everything to strings.

## lambdastr#if:printer is not None/else/import:sympy.printing.lambdarepr {lead}
XXX: This has to be done here because of circular imports

## lambdastr.sub_args#if:isinstance(args, str)/else/if:isinstance(args, (Function, Symbol, Derivative)) {lead}
replace these with Dummy symbols

## lambdastr.sub_expr#if:isinstance(expr, Basic) {lead}
dict/tuple are sympified to Basic

## lambdastr.sub_expr#if:isinstance(expr, Basic)/elif:isinstance(expr, list) {lead}
list is not sympified to Basic

## lambdastr.isiter {lead}
Transform args

## lambdastr#if:dummify~2 {lead}
Transform expr

## _EvaluatorPrinter.__init__#import:sympy.printing.lambdarepr {lead}
XXX: This has to be done here because of circular imports

## _EvaluatorPrinter.__init__#if:inspect.isfunction(printer)/else/assign:self._exprrepr {post~1}
if hasattr(printer, '_print_Symbol'):
   symbolrepr = printer._print_Symbol

## _EvaluatorPrinter.__init__#if:inspect.isfunction(printer)/else/assign:self._exprrepr {post~2}
if hasattr(printer, '_print_Dummy'):
   dummyrepr = printer._print_Dummy

## _EvaluatorPrinter._argrepr {lead}
Used to print the generated function arguments in a standard way

## _EvaluatorPrinter.doprint {doc}

        Returns the function definition code as a string.
        

## _EvaluatorPrinter.doprint#assign:funcargs {lead}
Generate argument unpacking and final argument list

## _EvaluatorPrinter.doprint#call:funcbody.extend~1 {lead}
Wrap input arguments before unpacking

## _EvaluatorPrinter._preprocess {doc}
Preprocess args, expr to replace arguments that do not map
        to valid Python identifiers.

        Returns string form of args, and updated expr.
        

## _EvaluatorPrinter._preprocess#assign:dummify {lead}
Args of type Dummy can cause name collisions with args
of type Symbol.  Force dummify of everything in this
situation.

## _EvaluatorPrinter._print_funcargwrapping {doc}
Generate argument wrapping code.

        args is the argument list of the generated function (strings).

        Return value is a list of lines of code that will be inserted  at
        the beginning of the function definition.
        

## _EvaluatorPrinter._print_unpacking {doc}
Generate argument unpacking code.

        arg is the function argument to be unpacked (a string), and
        unpackto is a list or nested lists of the variable names (strings) to
        unpack to.
        

## _TensorflowEvaluatorPrinter._print_unpacking {doc}
Generate argument unpacking code.

        This method is used when the input value is not interable,
        but can be indexed (see issue #14655).
        

## _imp_namespace#import:sympy.core.function {lead}
Delayed import to avoid circular imports

## _imp_namespace#if:is_sequence(expr) {lead}
tuples, lists, dicts are valid expressions

## _imp_namespace#if:is_sequence(expr)/elif:isinstance(expr, dict)/for:key, val in expr.items()/call:_imp_namespace~1 {lead}
functions can be in dictionary keys

## _imp_namespace#assign:func {lead}
SymPy expressions may be Functions themselves

## _imp_namespace#if:hasattr(expr, 'args') {lead}
and / or they may take Functions as arguments

## implemented_function#import:sympy.core.function {lead}
Delayed import to avoid circular imports

## implemented_function#assign:kwargs {lead}
if name, create function to hold implementation

## implemented_function#if:isinstance(symfunc, str)/assign:symfunc {lead}
Keyword arguments to UndefinedFunction are added as attributes to
the created class.
