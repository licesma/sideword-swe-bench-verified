---
style: plain
---

## <module> {doc}

The classes used here are for the internal use of assumptions system
only and should not be used anywhere else as these do not possess the
signatures common to SymPy objects. For general use of logic constructs
please refer to sympy.logic classes And, Or, Not, etc.


## OR {doc}

    A low-level implementation for Or
    

## AND {doc}

    A low-level implementation for And
    

## to_NNF#if:isinstance(expr, Not)/assign:tmp/arg:arg {trail}
Strategy: negate the NNF of expr

## distribute_AND_over_OR {doc}

    Distributes AND over OR in the NNF expression.
    Returns the result( Conjunctive Normal Form of expression)
    as a CNF object.
    

## CNF.CNF_to_cnf {doc}

        Converts CNF object to SymPy's boolean expression
        retaining the form of expression.
        

## EncodedCNF {doc}

    Class for encoding the CNF expression.
    
