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
        

## ConditionalFiniteDomain._test {doc}

        Test the value. If value is boolean, return it. If value is equality
        relational (two objects are equal), return it with left-hand side
        being equal to right-hand side. Otherwise, raise ValueError exception.
        

## SingleFiniteDistribution.pmf {trail}
to be overridden by specific distribution

## SingleFiniteDistribution.set {trail}
to be overridden by specific distribution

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
        

## SingleFinitePSpace {doc}

    A single finite probability space

    Represents the probabilities of a set of random events that can be
    attributed to a single variable/symbol.

    This class is implemented by many of the standard FiniteRV types such as
    Die, Bernoulli, Coin, etc....
    

## SingleFinitePSpace._is_symbolic {doc}

        Helper property to check if the distribution
        of the random variable is having symbolic
        dimension.
        

## SingleFinitePSpace.probability#if:self._is_symbolic/raise:NotImplementedError {lead}
TODO: Implement the mechanism for handling queries for symbolic sized distributions.

## SingleFinitePSpace.conditional_space {doc}

        This method is used for transferring the
        computation to probability method because
        conditional space of random variables with
        symbolic dimensions is currently not possible.
        

## ProductFinitePSpace {doc}

    A collection of several independent finite probability spaces
    
