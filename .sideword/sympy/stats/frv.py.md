---
style: plain
---

## <module> {doc}

Finite Discrete Random Variables Module

See Also
========
sympy.stats.frv_types
sympy.stats.rv
sympy.stats.crv


## FiniteDensity {doc}

    A domain with Finite Density.
    

## FiniteDensity.__call__ {doc}

        Make instance of a class callable.

        If item belongs to current instance of a class, return it.

        Otherwise, return 0.
        

## FiniteDensity.dict {doc}

        Return item as dictionary.
        

## FiniteDomain {doc}

    A domain with discrete finite support

    Represented using a FiniteSet.
    

## SingleFiniteDomain {doc}

    A FiniteDomain over a single symbol/set

    Example: The possibilities of a *single* die roll.
    

## ProductFiniteDomain {doc}

    A Finite domain consisting of several other FiniteDomains

    Example: The possibilities of the rolls of three independent dice
    

## ConditionalFiniteDomain {doc}

    A FiniteDomain that has been restricted by a condition

    Example: The possibilities of a die roll under the condition that the
    roll is even.
    

## ConditionalFiniteDomain.__new__ {doc}

        Create a new instance of ConditionalFiniteDomain class
        

## ConditionalFiniteDomain.__new__#if:not cond.free_symbols.issubset(domain.free_symbols) {lead}
Check that we aren't passed a condition like die1 == z
where 'z' is a symbol that we don't know about
We will never be able to test this equality through iteration

## ConditionalFiniteDomain._test {doc}

        Test the value. If value is boolean, return it. If value is equality
        relational (two objects are equal), return it with left-hand side
        being equal to right-hand side. Otherwise, raise ValueError exception.
        

## FinitePSpace {lead}
=============================================
=========  Probability Space  ===============
=============================================

## FinitePSpace {doc}

    A Finite Probability Space

    Represents the probabilities of a finite number of events.
    

## FinitePSpace.sample {doc}

        Internal sample method

        Returns dictionary mapping RandomSymbol to realization value.
        

## FinitePSpace.sample#for:value, cum_prob in cdf {lead}
Find first occurrence with cumulative probability less than x
This should be replaced with binary search

## FinitePSpace.sample#for:value, cum_prob in cdf/if:x < cum_prob/return {lead}
return dictionary mapping RandomSymbols to values

## SingleFinitePSpace {doc}

    A single finite probability space

    Represents the probabilities of a set of random events that can be
    attributed to a single variable/symbol.

    This class is implemented by many of the standard FiniteRV types such as
    Die, Bernoulli, Coin, etc....
    

## ProductFinitePSpace {doc}

    A collection of several independent finite probability spaces
    
