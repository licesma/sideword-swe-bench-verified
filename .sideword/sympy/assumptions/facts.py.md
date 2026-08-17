---
style: plain
---

## <module> {doc}

Known facts in assumptions module.

This module defines the facts between unary predicates in ``get_known_facts()``,
and supports functions to generate the contents in
``sympy.assumptions.ask_generated`` file.


## get_composite_predicates#return {lead}
To reduce the complexity of sat solver, these predicates are
transformed into the combination of primitive predicates.

## get_known_facts {doc}

    Facts between unary predicates.

    Parameters
    ==========

    x : Symbol, optional
        Placeholder symbol for unary facts. Default is ``Symbol('x')``.

    Returns
    =======

    fact : Known facts in conjugated normal form.

    

## get_known_facts#assign:fact/arg:Exclusive(Q.negative_infinite(x), Q.negative(x), Q.zero(x), Q.positive(x), Q.positive_infinite(x)) {lead}
primitive predicates for extended real exclude each other.

## get_known_facts#assign:fact/arg:Exclusive(Q.real(x), Q.imaginary(x)) {lead}
build complex plane

## get_known_facts#assign:fact/arg:Exclusive(Q.transcendental(x), Q.algebraic(x)) {lead}
other subsets of complex

## get_known_facts#assign:fact/arg:Exclusive(Q.even(x), Q.odd(x)) {lead}
integers

## get_known_facts#assign:fact/arg:Implies(Q.real(x), Q.hermitian(x)) {lead}
hermitian and antihermitian

## get_known_facts#assign:fact/arg:Exclusive(Q.infinite(x), Q.finite(x)) {lead}
define finity and infinity, and build extended real line

## get_known_facts#assign:fact/arg:Implies(Q.finite(x) | Q.infinite(x), Q.commutative(x)) {lead}
commutativity

## get_known_facts#assign:fact/arg:Implies(Q.orthogonal(x), Q.positive_definite(x)) {lead}
matrices

## get_known_facts_keys {doc}

    Return every unary predicates registered to ``Q``.

    This function is used to generate the keys for
    ``generate_known_facts_dict``.

    

## get_known_facts_keys#for:pred in [Q.eq, Q.ne, Q.gt, Q.lt, Q.ge, Q.le]/call:exclude.add {lead}
exclude polyadic predicates

## single_fact_lookup#assign:mapping {lead}
Return the dictionary for quick lookup of single fact

## ask_full_inference {doc}

    Method for inferring properties about objects.

    
