---
style: plain
---

## <module> {doc}
Module for querying SymPy objects about assumptions.

## AssumptionKeys {lead}
Memoization is necessary for the properties of AssumptionKeys to
ensure that only one object of Predicate objects are created.
This is because assumption handlers are registered on those objects.

## AssumptionKeys {doc}

    This class contains all the supported keys by ``ask``.
    It should be accessed via the instance ``sympy.Q``.

    

## AssumptionKeys.hermitian#decorator:memoize_property {lead}
DO NOT add methods or properties other than predicate keys.
SAT solver checks the properties of Q and use them to compute the
fact system. Non-predicate attributes will break this.

## _extract_facts {doc}

    Helper for ask().

    Explanation
    ===========

    Extracts the facts relevant to the symbol from an assumption.
    Returns None if there is nothing to extract.
    

## _extract_all_facts#for:clause in expr.clauses/for:literal in clause/if:isinstance(literal.lit, AppliedPredicate)/if:literal.lit.arg in symbols/call:args.append {lead}
Add literal if it has 'symbol' in it

## _extract_all_facts#for:clause in expr.clauses/for:literal in clause/if:isinstance(literal.lit, AppliedPredicate)/if:literal.lit.arg in symbols/else/break {lead}
If any of the literals doesn't have 'symbol' don't add the whole clause.

## ask#assign:res~1 {lead}
direct resolution method, no logic

## ask#assign:res~2 {lead}
using satask (still costly)

## ask_full_inference {doc}

    Method for inferring properties about objects.

    

## register_handler {doc}

    Register a handler in the ask system. key must be a string and handler a
    class inheriting from AskHandler.

    .. deprecated:: 1.8.
        Use multipledispatch handler instead. See :obj:`~.Predicate`.

    

## remove_handler {doc}

    Removes a handler from the ask system. Same syntax as register_handler

    .. deprecated:: 1.8.
        Use multipledispatch handler instead. See :obj:`~.Predicate`.

    

## single_fact_lookup#assign:mapping {lead}
Compute the quick lookup for single facts

## compute_known_facts {doc}
Compute the various forms of knowledge compilation used by the
    assumptions system.

    Explanation
    ===========

    This function is typically applied to the results of the ``get_known_facts``
    and ``get_known_facts_keys`` functions defined at the bottom of
    this file.
    

## compute_known_facts#assign:LINE {lead}
Compute the known facts in CNF form for logical inference
