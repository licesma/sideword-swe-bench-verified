---
style: plain
---

## <module> {doc}
Module for querying SymPy objects about assumptions.

## deprecated_predicates {lead}
Deprecated predicates should be added to this list

## predicate_storage {lead}
Memoization storage for predicates

## predicate_memo#arg:predicate_storage {post}
Memoization is necessary for the properties of AssumptionKeys to
ensure that only one object of Predicate objects are created.
This is because assumption handlers are registered on those objects.

## AssumptionKeys {doc}

    This class contains all the supported keys by ``ask``.
    

## AssumptionKeys.hermitian {doc}

        Hermitian predicate.

        ``ask(Q.hermitian(x))`` is true iff ``x`` belongs to the set of
        Hermitian operators.

        References
        ==========

        .. [1] http://mathworld.wolfram.com/HermitianOperator.html

        

## AssumptionKeys.hermitian#return {lead}
TODO: Add examples

## AssumptionKeys.antihermitian {doc}

        Antihermitian predicate.

        ``Q.antihermitian(x)`` is true iff ``x`` belongs to the field of
        antihermitian operators, i.e., operators in the form ``x*I``, where
        ``x`` is Hermitian.

        References
        ==========

        .. [1] http://mathworld.wolfram.com/HermitianOperator.html

        

## AssumptionKeys.antihermitian#return {lead}
TODO: Add examples

## AssumptionKeys.transcendental {doc}

        Transcedental number predicate.

        ``Q.transcendental(x)`` is true iff ``x`` belongs to the set of
        transcendental numbers. A transcendental number is a real
        or complex number that is not algebraic.

        

## AssumptionKeys.transcendental#return {lead}
TODO: Add examples

## AssumptionKeys.bounded {doc}

        See documentation of ``Q.finite``.
        

## AssumptionKeys.infinite {doc}

        Infinite number predicate.

        ``Q.infinite(x)`` is true iff the absolute value of ``x`` is
        infinity.

        

## AssumptionKeys.infinite#return {lead}
TODO: Add examples

## AssumptionKeys.infinity {doc}

        See documentation of ``Q.infinite``.
        

## AssumptionKeys.infinitesimal {doc}

        See documentation of ``Q.zero``.
        

## AssumptionKeys.commutative {doc}

        Commutative predicate.

        ``ask(Q.commutative(x))`` is true iff ``x`` commutes with any other
        object with respect to multiplication operation.

        

## AssumptionKeys.commutative#return {lead}
TODO: Add examples

## AssumptionKeys.symmetric#return {lead}
TODO: Add handlers to make these keys work with
actual matrices and add more examples in the docstring.

## _extract_facts {doc}

    Helper for ask().

    Extracts the facts relevant to the symbol from an assumption.
    Returns None if there is nothing to extract.
    

## ask#assign:res~1 {lead}
direct resolution method, no logic

## ask#if:local_facts.is_Atom {lead}
See if there's a straight-forward conclusion we can make for the inference

## ask#assign:res~2 {lead}
Failing all else, we do a full logical inference

## ask_full_inference {doc}

    Method for inferring properties about objects.

    

## remove_handler {doc}
Removes a handler from the ask system. Same syntax as register_handler

## single_fact_lookup#assign:mapping {lead}
Compute the quick lookup for single facts

## compute_known_facts {doc}
Compute the various forms of knowledge compilation used by the
    assumptions system.

    This function is typically applied to the results of the ``get_known_facts``
    and ``get_known_facts_keys`` functions defined at the bottom of
    this file.
    

## compute_known_facts#assign:LINE {lead}
Compute the known facts in CNF form for logical inference

## _val_template {lead}
handlers tells us what ask handler we should use
for a particular key
