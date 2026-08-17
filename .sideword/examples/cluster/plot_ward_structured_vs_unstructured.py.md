---
style: plain
---

## <module> {doc}

===========================================================
Hierarchical clustering: structured vs unstructured ward
===========================================================

Example builds a swiss roll dataset and runs
hierarchical clustering on their position.

For more information, see :ref:`hierarchical_clustering`.

In a first step, the hierarchical clustering is performed without connectivity
constraints on the structure and is solely based on distance, whereas in
a second step the clustering is restricted to the k-Nearest Neighbors
graph: it's a hierarchical clustering with structure prior.

Some of the clusters learned without connectivity constraints do not
respect the structure of the swiss roll and extend across different folds of
the manifolds. On the opposite, when opposing connectivity constraints,
the clusters form a nice parcellation of the swiss roll.


## <module>#call:print~1 {lead}
Authors : Vincent Michel, 2010
          Alexandre Gramfort, 2010
          Gael Varoquaux, 2010
License: BSD 3 clause

## n_samples {lead}
\#############################################################################
Generate data (swiss roll dataset)

## <module>#assign:X[:, 1] {lead}
Make it thinner

## <module>#call:print~2 {lead}
\#############################################################################
Compute clustering

## fig {lead}
\#############################################################################
Plot result

## <module>#import:sklearn.neighbors {lead}
\#############################################################################
Define the structure A of the data. Here a 10 nearest neighbors

## <module>#call:print~5 {lead}
\#############################################################################
Compute clustering

## <module>#assign:fig~2 {lead}
\#############################################################################
Plot result
