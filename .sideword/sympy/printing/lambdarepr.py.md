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
    
