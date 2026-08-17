---
style: plain
---

## <module> {doc}

Python code printers

This module contains Python code printers for plain Python as well as NumPy & SciPy enabled code.


## _kw_py2and3#item:'with' {trail}
'None' is actually not in Python 2's keyword.kwlist

## _known_functions_math {trail}
Not used from ``math``: [copysign isclose isfinite isinf isnan ldexp frexp pow modf

## _known_constants_math {lead~1}
radians trunc fmod fsum gcd degrees fabs]

## _known_constants_math {lead~2}
Only in Python >= 3.5:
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

## PythonCodePrinter._print_Symbol#if:name in self.reserved_words/elif:'{' in name {trail}
Remove curly braces from subscripted variables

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
