---
style: plain
---

## JointRV#assign:symbol {lead}
TODO: Add support for sets provided by the user

## MultivariateNormalDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Normal distribution ---------------------------------------------

## MultivariateNormalDistribution.check#if:not isinstance(sigma, MatrixSymbol) {lead}
check if covariance matrix is positive semi definite or not.

## MultivariateLaplaceDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Laplace distribution --------------------------------------------

## MultivariateLaplaceDistribution.check#if:not isinstance(sigma, MatrixSymbol) {lead}
check if covariance matrix is positive definite or not.

## MultivariateTDistribution {lead}
-------------------------------------------------------------------------------
Multivariate StudentT distribution -------------------------------------------

## MultivariateTDistribution.check#if:not isinstance(sigma, MatrixSymbol) {lead}
check if covariance matrix is positive definite or not.

## NormalGammaDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Normal Gamma distribution ---------------------------------------

## NormalGammaDistribution._marginal_distribution#if:indices[0] == 0/assign:x {lead}
For marginal over `x`, return non-standardized Student-T's
distribution

## NormalGammaDistribution._marginal_distribution#import:sympy.stats.crv_types {lead}
For marginal over `tau`, return Gamma distribution as per construction

## MultivariateBetaDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Beta/Dirichlet distribution -------------------------------------

## MultivariateEwensDistribution {lead}
-------------------------------------------------------------------------------
Multivariate Ewens distribution ----------------------------------------------

## GeneralizedMultivariateLogGammaDistribution {lead}
-------------------------------------------------------------------------------
Generalized Multivariate Log Gamma distribution ------------------------------

## MultinomialDistribution {lead}
-------------------------------------------------------------------------------
Multinomial distribution -----------------------------------------------------

## NegativeMultinomialDistribution {lead}
-------------------------------------------------------------------------------
Negative Multinomial Distribution --------------------------------------------
