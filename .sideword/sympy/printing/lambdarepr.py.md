---
style: plain
---

## <module>#import:.pycode/item:MpmathPrinter {trail}
MpmathPrinter is imported for backward compatibility

## <module>#import:.pycode/item:NumPyPrinter {trail}
NumPyPrinter is imported for backward compatibility

## LambdaPrinter {doc}

    This printer converts expressions into strings that can be used by
    lambdify.
    

## TensorflowPrinter {doc}

    Tensorflow printer which handles vectorized piecewise functions,
    logical operators, max/min, and relational operators.
    

## TensorflowPrinter._print_And {doc}
Logical And printer

## TensorflowPrinter._print_And#return {lead}
We have to override LambdaPrinter because it uses Python 'and' keyword.
If LambdaPrinter didn't define it, we could use StrPrinter's
version of the function and add 'logical_and' to TENSORFLOW_TRANSLATIONS.

## TensorflowPrinter._print_Or {doc}
Logical Or printer

## TensorflowPrinter._print_Or#return {lead}
We have to override LambdaPrinter because it uses Python 'or' keyword.
If LambdaPrinter didn't define it, we could use StrPrinter's
version of the function and add 'logical_or' to TENSORFLOW_TRANSLATIONS.

## TensorflowPrinter._print_Not {doc}
Logical Not printer

## TensorflowPrinter._print_Not#return {lead}
We have to override LambdaPrinter because it uses Python 'not' keyword.
If LambdaPrinter didn't define it, we would still have to define our
    own because StrPrinter doesn't define it.

## TensorflowPrinter._print_Relational {doc}
Relational printer for Equality and Unequality

## NumExprPrinter {lead}
numexpr works by altering the string passed to numexpr.evaluate
rather than by populating a namespace.  Thus a special printer...

## NumExprPrinter.printmethod {lead}
key, value pairs correspond to sympy name and numexpr name
functions not appearing in this dict will raise a TypeError

## NumExprPrinter._print_seq#assign:s {lead}
simplified _print_seq taken from pretty.py

## NumExprPrinter._print_Function#if:nstr is None/if:hasattr(e, '_imp_') {lead}
check for implemented_function

## NumExprPrinter#assign:_print_SparseMatrix {lead}
blacklist all Matrix printing

## NumExprPrinter#assign:_print_list {lead}
blacklist some python expressions

## lambdarepr {doc}

    Returns a string usable for lambdifying.
    
