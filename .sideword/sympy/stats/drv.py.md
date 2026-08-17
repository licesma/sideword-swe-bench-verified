---
style: plain
---

## SingleDiscreteDistribution {doc}
 Discrete distribution of a single variable

    Serves as superclass for PoissonDistribution etc....

    Provides methods for pdf, cdf, and sampling

    See Also:
        sympy.stats.crv_types.*
    

## SingleDiscreteDistribution.sample {doc}
 A random realization from the distribution 

## SingleDiscreteDistribution._inverse_cdf_expression {doc}
 Inverse of the CDF

        Used by sample
        

## SingleDiscreteDistribution._inverse_cdf_expression#try {lead}
Invert CDF

## SingleDiscreteDistribution.compute_cdf {doc}
 Compute the CDF from the PDF

        Returns a Lambda
        

## SingleDiscreteDistribution.compute_cdf#assign:pdf {lead}
CDF is integral of PDF from left bound to z

## SingleDiscreteDistribution.compute_cdf#assign:cdf~2 {lead}
CDF Ensure that CDF left of left_bound is zero

## SingleDiscreteDistribution.cdf {doc}
 Cumulative density function 

## SingleDiscreteDistribution.expectation {doc}
 Expectation of expression over distribution 

## SingleDiscreteDistribution.expectation#if:evaluate {lead}
TODO: support discrete sets with non integer stepsizes

## SingleDiscretePSpace {doc}
 Discrete probability space over a single univariate variable 

## SingleDiscretePSpace.sample {doc}

        Internal sample method

        Returns dictionary mapping RandomSymbol to realization value.
        
