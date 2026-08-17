---
style: plain
---

## <module>#import:.numpy/item:NumPyPrinter {trail}
NumPyPrinter is imported for backward compatibility

## __all__#item:'MpmathPrinter' {trail}
MpmathPrinter is published for backward compatibility

## LambdaPrinter {doc}

    This printer converts expressions into strings that can be used by
    lambdify.
    

## LambdaPrinter._print_Pow#return {lead}
XXX Temporary workaround. Should Python math printer be
isolated from PythonCodePrinter?

## NumExprPrinter {lead}
numexpr works by altering the string passed to numexpr.evaluate
rather than by populating a namespace.  Thus a special printer...

## NumExprPrinter.printmethod {lead}
key, value pairs correspond to SymPy name and numexpr name
functions not appearing in this dict will raise a TypeError

## NumExprPrinter._print_seq#assign:s {lead}
simplified _print_seq taken from pretty.py

## NumExprPrinter._print_Function#if:nstr is None/if:hasattr(e, '_imp_') {lead}
check for implemented_function

## NumExprPrinter._print_Piecewise {doc}
Piecewise function printer

## NumExprPrinter._print_Piecewise#assign:ans {lead}
If [default_value, True] is a (expr, cond) sequence in a Piecewise object
    it will behave the same as passing the 'default' kwarg to select()
    *as long as* it is the last element in expr.args.
If this is not the case, it may be triggered prematurely.

## NumExprPrinter._print_Piecewise#if:not is_last_cond_True/call:ans.append {lead}
See https://github.com/pydata/numexpr/issues/298

simplest way to put a nan but raises
'RuntimeWarning: invalid value encountered in log'

There are other ways to do this such as

  >>> import numexpr as ne
  >>> nan = float('nan')
  >>> ne.evaluate('where(x < 0, -1, nan)', {'x': [-1, 2, 3], 'nan':nan})
  array([-1., nan, nan])

That needs to be handled in the lambdified function though rather
than here in the printer.

## NumExprPrinter#assign:_print_SparseRepMatrix {lead}
blacklist all Matrix printing

## NumExprPrinter#assign:_print_list {lead}
blacklist some Python expressions

## IntervalPrinter {doc}
Use ``lambda`` printer but print numbers as ``mpi`` intervals. 

## lambdarepr {doc}

    Returns a string usable for lambdifying.
    
