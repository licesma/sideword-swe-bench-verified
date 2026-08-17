---
style: plain
---

## <module> {doc}

Joint Random Variables Module

See Also
========
sympy.stats.rv
sympy.stats.frv
sympy.stats.crv
sympy.stats.drv


## <module>#import:sympy {lead}
__all__ = ['marginal_distribution']

## JointPSpace {doc}

    Represents a joint probability space. Represented using symbols for
    each component and a distribution.
    

## JointDistribution {doc}

    Represented by the random variables part of the joint distribution.
    Contains methods for PDF, CDF, sampling, marginal densities, etc.
    

## JointRandomSymbol {doc}

    Representation of random symbols with joint probability distributions
    to allow indexing."
    

## CompoundDistribution {doc}

    Represents a compound probability distribution.

    Constructed using a single probability distribution with a parameter
    distributed according to some given distribution.
    

## MarginalDistribution {doc}

    Represents the marginal distribution of a joint probability space.

    Initialised using a probability distribution and random variables(or
    their indexed components) which should be a part of the resultant
    distribution.
    

## MarginalDistribution.marginalise_out#if:rv.pspace.is_Continuous/assign:expr {lead}
TODO: Modify to support integration
for all kinds of sets.

## MarginalDistribution.marginalise_out#if:rv.pspace.is_Continuous/elif:rv.pspace.is_Discrete/if:dom in (S.Integers, S.Naturals, S.Naturals0) {lead}
incorporate this into `Sum`/`summation`
