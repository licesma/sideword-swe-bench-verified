---
style: plain
---

## NumPyPrinter {doc}

    Numpy printer which handles vectorized piecewise functions,
    logical operators, etc.
    

## NumPyPrinter.__init__ {doc}

        `settings` is passed to CodePrinter.__init__()
        `module` specifies the array module to use, currently 'NumPy', 'CuPy'
        or 'JAX'.
        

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

## NumPyPrinter._print_Piecewise.print_cond {doc}
 Problem having an ITE in the cond. 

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

## NumPyPrinter._print_Pow#if:expr.exp.is_integer and expr.exp.is_negative {lead}
XXX Workaround for negative integer power error

## NumPyPrinter._print_NDimArray#return {lead}
Should be possible to extend to more dimensions

## SciPyPrinter._print_assoc_legendre {lead}
SciPy's lpmv has a different order of arguments from assoc_legendre

## SciPyPrinter._print_Integral#if:len(limits) == 1/assign:module_str {lead}
nicer (but not necessary) to prefer quad over nquad for 1D case

## CuPyPrinter {doc}

    CuPy printer which handles vectorized piecewise functions,
    logical operators, etc.
    

## JaxPrinter {doc}

    JAX printer which handles vectorized piecewise functions,
    logical operators, etc.
    

## JaxPrinter._print_And {lead}
These need specific override to allow for the lack of "jax.numpy.reduce"

## JaxPrinter._print_And {doc}
Logical And printer

## JaxPrinter._print_Or {doc}
Logical Or printer
