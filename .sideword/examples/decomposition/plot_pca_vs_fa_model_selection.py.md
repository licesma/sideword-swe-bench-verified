---
style: plain
---

## <module> {doc}

===============================================================
Model selection with Probabilistic PCA and Factor Analysis (FA)
===============================================================

Probabilistic PCA and Factor Analysis are probabilistic models.
The consequence is that the likelihood of new data can be used
for model selection and covariance estimation.
Here we compare PCA and FA with cross-validation on low rank data corrupted
with homoscedastic noise (noise variance
is the same for each feature) or heteroscedastic noise (noise variance
is the different for each feature). In a second step we compare the model
likelihood to the likelihoods obtained from shrinkage covariance estimators.

One can observe that with homoscedastic noise both FA and PCA succeed
in recovering the size of the low rank subspace. The likelihood with PCA
is higher than FA in this case. However PCA fails and overestimates
the rank when heteroscedastic noise is present. Under appropriate
circumstances the low rank models are more likely than shrinkage models.

The automatic estimation from
Automatic Choice of Dimensionality for PCA. NIPS 2000: 598-604
by Thomas P. Minka is also compared.



## <module>#import:numpy {lead}
Authors: Alexandre Gramfort
         Denis A. Engemann
License: BSD 3 clause

## <module>#assign:n_samples, n_features, rank {lead}
\#############################################################################
Create the data

## X_homo {lead}
Adding homoscedastic noise

## sigmas {lead}
Adding heteroscedastic noise

## n_components {lead}
\#############################################################################
Fit the models

## n_components#arg:0 {trail}
options for n_components

## <module>#for:X, title in [(X_homo, 'Homoscedastic Noise'), (X_hetero, 'Heteroscedastic Noise')]/call:plt.axhline~1 {lead}
compare with other covariance estimators
