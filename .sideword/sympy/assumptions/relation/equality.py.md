---
style: plain
---

## <module> {doc}

Module for mathematical equality [1] and inequalities [2].

The purpose of this module is to provide the instances which represent the
binary predicates in order to combine the relationals into logical inference
system. Objects such as ``Q.eq``, ``Q.lt`` should remain internal to
assumptions module, and user must use the classes such as :obj:`~.Eq()`,
:obj:`~.Lt()` instead to construct the relational expressions.

References
==========

.. [1] https://en.wikipedia.org/wiki/Equality_(mathematics)
.. [2] https://en.wikipedia.org/wiki/Inequality_(mathematics)


## EqualityPredicate.handler {trail}
Do not allow dispatching by this predicate

## EqualityPredicate.eval#if:assumptions == True/assign:assumptions {lead}
default assumptions for is_eq is None

## UnequalityPredicate.eval#if:assumptions == True/assign:assumptions {lead}
default assumptions for is_neq is None

## StrictGreaterThanPredicate.eval#if:assumptions == True/assign:assumptions {lead}
default assumptions for is_gt is None

## GreaterThanPredicate.eval#if:assumptions == True/assign:assumptions {lead}
default assumptions for is_ge is None

## StrictLessThanPredicate.eval#if:assumptions == True/assign:assumptions {lead}
default assumptions for is_lt is None

## LessThanPredicate.eval#if:assumptions == True/assign:assumptions {lead}
default assumptions for is_le is None
