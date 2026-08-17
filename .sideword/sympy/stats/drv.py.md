---
style: plain
---

## SingleDiscreteDistribution {doc}
 Discrete distribution of a single variable.

    Serves as superclass for PoissonDistribution etc....

    Provides methods for pdf, cdf, and sampling

    See Also:
        sympy.stats.crv_types.*
    

## SingleDiscreteDistribution.compute_cdf {doc}
 Compute the CDF from the PDF.

        Returns a Lambda.
        

## SingleDiscreteDistribution.compute_cdf#assign:pdf {lead}
CDF is integral of PDF from left bound to z

## SingleDiscreteDistribution.compute_cdf#assign:cdf~2 {lead}
CDF Ensure that CDF left of left_bound is zero

## SingleDiscreteDistribution.cdf {doc}
 Cumulative density function 

## SingleDiscreteDistribution.compute_characteristic_function {doc}
 Compute the characteristic function from the PDF.

        Returns a Lambda.
        

## SingleDiscreteDistribution.characteristic_function {doc}
 Characteristic function 

## SingleDiscreteDistribution.compute_quantile {doc}
 Compute the Quantile from the PDF.

        Returns a Lambda.
        

## SingleDiscreteDistribution.quantile {doc}
 Cumulative density function 

## SingleDiscreteDistribution.expectation {doc}
 Expectation of expression over distribution 

## SingleDiscreteDistribution.expectation#param:self {post}
TODO: support discrete sets with non integer stepsizes

## DiscreteDomain {doc}

    A domain with discrete support with step size one.
    Represented using symbols and Range.
    

## ConditionalDiscreteDomain {doc}

    Domain with discrete support of step size one, that is restricted by
    some condition.
    

## DiscretePSpace.conditional_space#assign:density {lead}
XXX: Converting from set to tuple. The order matters to Lambda
though so we should be starting with a set...

## SingleDiscretePSpace {doc}
 Discrete probability space over a single univariate variable 

## SingleDiscretePSpace.sample {doc}

        Internal sample method.

        Returns dictionary mapping RandomSymbol to realization value.
        
