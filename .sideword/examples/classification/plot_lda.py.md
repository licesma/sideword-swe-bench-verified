---
style: plain
---

## <module> {doc}

===========================================================================
Normal, Ledoit-Wolf and OAS Linear Discriminant Analysis for classification
===========================================================================

This example illustrates how the Ledoit-Wolf and Oracle Shrinkage
Approximating (OAS) estimators of covariance can improve classification.



## n_train {trail}
samples for training

## n_test {trail}
samples for testing

## n_averages {trail}
how often to repeat classification

## n_features_max {trail}
maximum number of features

## step {trail}
step size for the calculation

## generate_data {doc}
Generate random blob-ish data with noisy features.

    This returns an array of input data with shape `(n_samples, n_features)`
    and an array of `n_samples` target labels.

    Only one feature contains discriminative information, the other features
    contain only noise.
    

## generate_data#if:n_features > 1 {lead}
add non-discriminative features
