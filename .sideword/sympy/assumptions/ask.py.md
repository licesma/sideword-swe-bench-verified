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

## _extract_all_facts#for:clause in assump.clauses/for:literal in clause/if:isinstance(literal.lit, AppliedPredicate) and len(literal.lit.arguments) == 1/if:literal.lit.arg in exprs/call:args.append {lead}
Add literal if it has matching in it

## _extract_all_facts#for:clause in assump.clauses/for:literal in clause/if:isinstance(literal.lit, AppliedPredicate) and len(literal.lit.arguments) == 1/if:literal.lit.arg in exprs/else/break {lead}
If any of the literals doesn't have matching expr don't add the whole clause.

## ask#assign:assump_cnf {lead}
convert local and global assumptions to CNF

## ask#assign:local_facts {lead}
extract the relevant facts from assumptions with respect to args

## ask#assign:known_facts_cnf {lead}
convert default facts and assumed facts to encoded CNF

## ask#if:local_facts.clauses and satisfiable(enc_cnf) is False {lead}
check the satisfiability of given assumptions

## ask#assign:res~1 {lead}
quick computation for single fact

## ask#assign:res~2 {lead}
direct resolution method, no logic

## ask#assign:res~3 {lead}
using satask (still costly)

## _ask_single_fact#if:local_facts.clauses/if:len(local_facts.clauses) == 1/if:len(cl) == 1/if:f.is_Not and f.arg in prop_req/return {lead}
the prerequisite of proposition is rejected

## _ask_single_fact#if:local_facts.clauses/for:clause in local_facts.clauses/if:len(clause) == 1/if:key in prop_req/return {lead}
assumption implies the proposition

## _ask_single_fact#if:local_facts.clauses/for:clause in local_facts.clauses/if:len(clause) == 1/if:key in prop_req/elif:key in prop_rej/return {lead}
proposition rejects the assumption

## register_handler {doc}

    Register a handler in the ask system. key must be a string and handler a
    class inheriting from AskHandler.

    .. deprecated:: 1.8.
        Use multipledispatch handler instead. See :obj:`~.Predicate`.

    

## remove_handler {doc}

    Removes a handler from the ask system. Same syntax as register_handler

    .. deprecated:: 1.8.
        Use multipledispatch handler instead. See :obj:`~.Predicate`.

    

## remove_handler#with:ignore_warnings(SymPyDeprecationWarning) {lead}
Don't show the same warning again recursively
