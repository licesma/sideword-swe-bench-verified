---
style: plain
---

## <module> {doc}

Continuous Random Variables Module

See Also
========
sympy.stats.crv_types
sympy.stats.rv
sympy.stats.frv


## ContinuousDomain {doc}

    A domain with continuous support

    Represented using symbols and Intervals.
    

## SingleContinuousDomain {doc}

    A univariate domain with continuous support

    Represented using a single symbol and interval.
    

## SingleContinuousDomain.compute_expectation#return {lead}
assumes only intervals

## ProductContinuousDomain {doc}

    A collection of independent domains with continuous support
    

## ConditionalContinuousDomain {doc}

    A domain with continuous support that has been further restricted by a
    condition such as $x > 3$.
    

## ConditionalContinuousDomain.compute_expectation#assign:fullintgrl {lead}
Extract the full integral

## ConditionalContinuousDomain.compute_expectation#assign:integrand, limits {lead}
separate into integrand and limits

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/assign:integrand {lead}
Add the appropriate Delta to the integrand

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/if:len(symbols) != 1 {trail}
Can't handle x > y

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/assign:symbol {lead}
Can handle x > 0

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/for:i, limit in enumerate(limits) {lead}
Find the limit with x, such as (x, -oo, oo)

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/for:i, limit in enumerate(limits)/if:limit[0] == symbol/assign:cintvl {lead}
Make condition into an Interval like [0, oo]

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/for:i, limit in enumerate(limits)/if:limit[0] == symbol/assign:lintvl {lead}
Make limit into an Interval like [-oo, oo]

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/for:i, limit in enumerate(limits)/if:limit[0] == symbol/assign:intvl {lead}
Intersect them to get [0, oo]

## ConditionalContinuousDomain.compute_expectation#while:conditions/if:cond.is_Boolean/elif:cond.is_Relational/if:cond.is_Equality/else/for:i, limit in enumerate(limits)/if:limit[0] == symbol/assign:limits[i] {lead}
Put back into limits list

## SingleContinuousDistribution {doc}
 Continuous distribution of a single variable.

    Explanation
    ===========

    Serves as superclass for Normal/Exponential/UniformDistribution etc....

    Represented by parameters for each of the specific classes.  E.g
    NormalDistribution is represented by a mean and standard deviation.

    Provides methods for pdf, cdf, and sampling.

    See Also
    ========

    sympy.stats.crv_types.*
    

## SingleContinuousDistribution.compute_cdf {doc}
 Compute the CDF from the PDF.

        Returns a Lambda.
        

## SingleContinuousDistribution.compute_cdf#assign:pdf {lead}
CDF is integral of PDF from left bound to z

## SingleContinuousDistribution.compute_cdf#assign:cdf~2 {lead}
CDF Ensure that CDF left of left_bound is zero

## SingleContinuousDistribution.cdf {doc}
 Cumulative density function 

## SingleContinuousDistribution.compute_characteristic_function {doc}
 Compute the characteristic function from the PDF.

        Returns a Lambda.
        

## SingleContinuousDistribution.characteristic_function {doc}
 Characteristic function 

## SingleContinuousDistribution.compute_moment_generating_function {doc}
 Compute the moment generating function from the PDF.

        Returns a Lambda.
        

## SingleContinuousDistribution.moment_generating_function {doc}
 Moment generating function 

## SingleContinuousDistribution.expectation {doc}
 Expectation of expression over distribution 

## SingleContinuousDistribution.compute_quantile {doc}
 Compute the Quantile from the PDF.

        Returns a Lambda.
        

## SingleContinuousDistribution.quantile {doc}
 Cumulative density function 

## ContinuousPSpace {doc}
 Continuous Probability Space

    Represents the likelihood of an event space defined over a continuum.

    Represented with a ContinuousDomain and a PDF (Lambda-Like)
    

## ContinuousPSpace.compute_density#if:expr in self.values {lead}
Common case Density(X) where X in self.values

## ContinuousPSpace.compute_density#if:expr in self.values/assign:randomsymbols {lead}
Marginalize all other random symbols out of the density

## ContinuousPSpace.compute_cdf#assign:cdf~1 {lead}
CDF is integral of PDF from left bound to z

## ContinuousPSpace.compute_cdf#assign:cdf~2 {lead}
CDF Ensure that CDF left of left_bound is zero

## ContinuousPSpace.probability#try {lead}
Univariate case can be handled by where

## ContinuousPSpace.probability#try/assign:pdf {lead}
Integrate out all other random variables

## ContinuousPSpace.probability#try/if:domain.set is S.EmptySet or isinstance(domain.set, FiniteSet) {lead}
return S.Zero if `domain` is empty set

## ContinuousPSpace.probability#try/return {lead}
Integrate out the last variable over the special domain

## ContinuousPSpace.probability#try/except:NotImplementedError {lead}
Other cases can be turned into univariate case
by computing a density handled by density computation

## ContinuousPSpace.probability#try/except:NotImplementedError/assign:space {lead}
Turn problem into univariate case

## ContinuousPSpace.conditional_space#if:normalize/assign:replacement {lead}
create a clone of the variable to
make sure that variables in nested integrals are different
from the variables outside the integral
this makes sure that they are evaluated separately
and in the correct order

## ContinuousPSpace.conditional_space#if:normalize/assign:density {lead}
XXX: Converting set to tuple. The order matters to Lambda though
so we shouldn't be starting with a set here...

## SingleContinuousPSpace {doc}

    A continuous probability space over a single univariate variable.

    These consist of a Symbol and a SingleContinuousDistribution

    This class is normally accessed through the various random variable
    functions, Normal, Exponential, Uniform, etc....
    

## SingleContinuousPSpace.sample {doc}

        Internal sample method.

        Returns dictionary mapping RandomSymbol to realization value.
        

## SingleContinuousPSpace.compute_density#if:expr == self.value {lead}
https://en.wikipedia.org/wiki/Random_variable#Functions_of_random_variables
