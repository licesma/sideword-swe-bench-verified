---
style: plain
---

## multivariate_rv {lead}
__all__ = ['MultivariateNormal',
'MultivariateLaplace',
'MultivariateT',
'NormalGamma'
]

## JointRV#assign:symbol {lead}
TODO: Add support for sets provided by the user

## MultivariateNormalDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Normal distribution ---------------------------------------------------------

## MultivariateNormalDistribution.check#call:_value_check~2 {lead}
check if covariance matrix is positive definite or not.

## MultivariateLaplaceDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Laplace distribution ---------------------------------------------------------

## MultivariateLaplaceDistribution.check#call:_value_check~2 {lead}
check if covariance matrix is positive definite or not.

## MultivariateTDistribution {lead}
-------------------------------------------------------------------------------
Multivariate StudentT distribution ---------------------------------------------------------

## MultivariateTDistribution.check#call:_value_check~2 {lead}
check if covariance matrix is positive definite or not.

## MultivariateT {doc}

    Creates a joint random variable with multivariate T-distribution.

    Parameters
    ==========

    syms: list/tuple/set of symbols for identifying each component
    mu: A list/tuple/set consisting of k means,represents a k
        dimensional location vector
    sigma: The shape matrix for the distribution

    Returns
    =======

    A random symbol
    

## NormalGammaDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Normal Gamma distribution ---------------------------------------------------------

## NormalGammaDistribution.marginal_distribution#if:indices[0] == 0/assign:x {lead}
For marginal over `x`, return non-standardized Student-T's
distribution

## NormalGammaDistribution.marginal_distribution#import:sympy.stats.crv_types {lead}
For marginal over `tau`, return Gamma distribution as per construction

## NormalGamma {doc}

    Creates a bivariate joint random variable with multivariate Normal gamma
    distribution.

    Parameters
    ==========

    syms: list/tuple/set of two symbols for identifying each component
    mu: A real number, as the mean of the normal distribution
    alpha: a positive integer
    beta: a positive integer
    lamda: a positive integer

    Returns
    =======

    A random symbol
    
