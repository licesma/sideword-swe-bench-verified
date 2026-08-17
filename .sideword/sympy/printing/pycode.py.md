---
style: plain
---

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

## PythonCodePrinter.modules {trail}
initialized to a set in __init__

## MpmathPrinter {doc}

    Lambda printer for mpmath which maintains precision for floats
    

## MpmathPrinter._print_Float#param:self {post}
XXX: This does not handle setting mpmath.mp.dps. It is assumed that
the caller of the lambdified function will have set it to sufficient
precision to match the Floats in the expression.

## MpmathPrinter._print_Float#assign:args {lead}
Remove 'mpz' if gmpy is installed.

## MpmathPrinter._print_uppergamma {trail}
printer for the uppergamma function

## MpmathPrinter._print_lowergamma {trail}
printer for the lowergamma functioin

## NumPyPrinter {doc}

    Numpy printer which handles vectorized piecewise functions,
    logical operators, etc.
    

## NumPyPrinter._print_seq {doc}
General sequence printer: converts to tuple

## NumPyPrinter._print_seq#return {lead}
Print tuples here instead of lists because numba supports
    tuples in nopython mode.

## NumPyPrinter._print_MatMul {doc}
Matrix multiplication printer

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
