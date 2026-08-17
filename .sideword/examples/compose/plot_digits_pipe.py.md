---
style: plain
---

## <module> {doc}

=========================================================
Pipelining: chaining a PCA and a logistic regression
=========================================================

The PCA does an unsupervised dimensionality reduction, while the logistic
regression does the prediction.

We use a GridSearchCV to set the dimensionality of the PCA



## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## pca {lead}
Define a pipeline to search for the best combination of PCA truncation
and classifier regularization.

## scaler {lead}
Define a Standard Scaler to normalize inputs

## logistic {lead}
set the tolerance to a large value to make the example faster

## param_grid {lead}
Parameters of pipelines can be set using '__' separated parameter names:

## <module>#call:pca.fit {lead}
Plot the PCA spectrum

## results {lead}
For each number of components, find the best classifier results
