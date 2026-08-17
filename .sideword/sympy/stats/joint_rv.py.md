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


## JointPSpace {lead}
__all__ = ['marginal_distribution']

## JointPSpace {doc}

    Represents a joint probability space. Represented using symbols for
    each component and a distribution.
    

## JointPSpace.sample {doc}

        Internal sample method

        Returns dictionary mapping RandomSymbol to realization value.
        

## SampleJointScipy {doc}
Returns the sample from scipy of the given distribution

## SampleJointScipy._sample_scipy {doc}
Sample from SciPy.

## SampleJointNumpy {doc}
Returns the sample from numpy of the given distribution

## SampleJointNumpy._sample_numpy {doc}
Sample from NumPy.

## SampleJointPymc {doc}
Returns the sample from pymc3 of the given distribution

## SampleJointPymc._sample_pymc3 {doc}
Sample from PyMC3.

## JointDistribution {doc}

    Represented by the random variables part of the joint distribution.
    Contains methods for PDF, CDF, sampling, marginal densities, etc.
    

## JointDistribution.sample {doc}
 A random realization from the distribution 

## JointRandomSymbol {doc}

    Representation of random symbols with joint probability distributions
    to allow indexing."
    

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
