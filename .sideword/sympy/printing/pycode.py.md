---
style: plain
---

## <module> {doc}

Python code printers

This module contains python code printers for plain python as well as NumPy & SciPy enabled code.


## _kw_py2and3#item:'with' {trail}
'None' is actually not in Python 2's keyword.kwlist

## _known_functions_math {trail}
Not used from ``math``: [copysign isclose isfinite isinf isnan ldexp frexp pow modf

## _known_constants_math {lead~1}
radians trunc fmod fsum gcd degrees fabs]

## _known_constants_math {lead~2}
Only in python >= 3.5:
'Infinity': 'inf',
'NaN': 'nan'

## AbstractPythonCodePrinter.modules {trail}
initialized to a set in __init__

## AbstractPythonCodePrinter.__init__#assign:std {lead}
Python standard handler

## AbstractPythonCodePrinter.known_functions {lead}
Known functions and constants handler

## AbstractPythonCodePrinter._expand_fold_binary_op {doc}

        This method expands a fold on binary operations.

        ``functools.reduce`` is an example of a folded operation.

        For example, the expression

        `A + B + C + D`

        is folded into

        `((A + B) + C) + D`
        

## AbstractPythonCodePrinter._expand_reduce_binary_op {doc}

        This method expands a reductin on binary operations.

        Notice: this is NOT the same as ``functools.reduce``.

        For example, the expression

        `A + B + C + D`

        is reduced into:

        `(A + B) + (C + D)`
        

## AbstractPythonCodePrinter._print_Relational {doc}
Relational printer for Equality and Unequality

## AbstractPythonCodePrinter._print_Print#if:prnt.format_string != None {trail}
Must be '!= None', cannot be 'is not None'

## AbstractPythonCodePrinter._print_Print#if:prnt.file != None {trail}
Must be '!= None', cannot be 'is not None'

## _unpack_integral_limits {doc}
 helper function for _print_Integral that
        - accepts an Integral expression
        - returns a tuple of
           - a list variables of integration
           - a list of tuples of the upper and lower limits of integration
    

## MpmathPrinter {doc}

    Lambda printer for mpmath which maintains precision for floats
    

## MpmathPrinter._print_Float#param:self {post}
XXX: This does not handle setting mpmath.mp.dps. It is assumed that
the caller of the lambdified function will have set it to sufficient
precision to match the Floats in the expression.

## MpmathPrinter._print_Float#assign:args {lead}
Remove 'mpz' if gmpy is installed.

## NumPyPrinter {doc}

    Numpy printer which handles vectorized piecewise functions,
    logical operators, etc.
    

## NumPyPrinter._print_seq {doc}
General sequence printer: converts to tuple

## NumPyPrinter._print_seq#assign:delimiter {lead}
Print tuples here instead of lists because numba supports
    tuples in nopython mode.

## NumPyPrinter._print_MatMul {doc}
Matrix multiplication printer

## NumPyPrinter._print_MatPow {doc}
Matrix power printer

## NumPyPrinter._print_Inverse {doc}
Matrix inverse printer

## NumPyPrinter._print_DotProduct#assign:arg1, arg2 {lead}
DotProduct allows any shape order, but numpy.dot does matrix
multiplication, so we have to make sure it gets 1 x n by n x 1.

## NumPyPrinter._print_Piecewise {doc}
Piecewise function printer

## NumPyPrinter._print_Piecewise#return {lead}
If [default_value, True] is a (expr, cond) sequence in a Piecewise object
    it will behave the same as passing the 'default' kwarg to select()
    *as long as* it is the last element in expr.args.
If this is not the case, it may be triggered prematurely.

## NumPyPrinter._print_Relational {doc}
Relational printer for Equality and Unequality

## NumPyPrinter._print_And {doc}
Logical And printer

## NumPyPrinter._print_And#return {lead}
We have to override LambdaPrinter because it uses Python 'and' keyword.
If LambdaPrinter didn't define it, we could use StrPrinter's
version of the function and add 'logical_and' to NUMPY_TRANSLATIONS.

## NumPyPrinter._print_Or {doc}
Logical Or printer

## NumPyPrinter._print_Or#return {lead}
We have to override LambdaPrinter because it uses Python 'or' keyword.
If LambdaPrinter didn't define it, we could use StrPrinter's
version of the function and add 'logical_or' to NUMPY_TRANSLATIONS.

## NumPyPrinter._print_Not {doc}
Logical Not printer

## NumPyPrinter._print_Not#return {lead}
We have to override LambdaPrinter because it uses Python 'not' keyword.
If LambdaPrinter didn't define it, we would still have to define our
    own because StrPrinter doesn't define it.

## NumPyPrinter._print_Pow#import:sympy.core.power {lead}
XXX Workaround for negative integer power error

## NumPyPrinter._print_CodegenArrayDiagonal#if:len(diagonal_indices) > 1/raise:NotImplementedError {lead}
TODO: this should be handled in sympy.codegen.array_utils,
possibly by creating the possibility of unfolding the
CodegenArrayDiagonal object into nested ones. Same reasoning for
the array contraction.

## SciPyPrinter._print_assoc_legendre {lead}
SciPy's lpmv has a different order of arguments from assoc_legendre

## SciPyPrinter._print_Integral#if:len(limits) == 1/assign:module_str {lead}
nicer (but not necessary) to prefer quad over nquad for 1D case
