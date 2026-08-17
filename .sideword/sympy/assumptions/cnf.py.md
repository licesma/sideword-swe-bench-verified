---
style: plain
---

## <module> {doc}

The classes used here are for the internal use of assumptions system
only and should not be used anywhere else as these don't possess the
signatures common to SymPy objects. For general use of logic constructs
please refer to sympy.logic classes And, Or, Not, etc.


## Literal {doc}

    The smallest element of a CNF object.
    

## OR {doc}

    A low-level implementation for Or
    

## AND {doc}

    A low-level implementation for And
    

## to_NNF {doc}

    Generates the Negation Normal Form of any boolean expression in terms
    of AND, OR, and Literal objects.
    

## to_NNF#if:isinstance(expr, Not)/assign:tmp/arg:arg {trail}
Strategy: negate the NNF of expr

## distribute_AND_over_OR {doc}

    Distributes AND over OR in the NNF expression.
    Returns the result( Conjunctive Normal Form of expression)
    as a CNF object.
    

## CNF {doc}

    Class to represent CNF of a Boolean expression.
    Consists of set of clauses, which themselves are stored as
    frozenset of Literal objects.
    

## CNF.CNF_to_cnf {doc}

        Converts CNF object to SymPy's boolean expression
        retaining the form of expression.
        

## EncodedCNF {doc}

    Class for encoding the CNF expression.
    
