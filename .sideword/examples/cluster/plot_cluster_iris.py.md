---
style: plain
---

## <module> {doc}

=========================================================
K-means Clustering
=========================================================

The plot shows:

- top left: What a K-means algorithm would yield using 8 clusters.

- top right: What the effect of a bad initialization is
  on the classification process: By setting n_init to only 1
  (default is 10), the amount of times that the algorithm will
  be run with different centroid seeds is reduced.

- bottom left: What using eight clusters would deliver.

- bottom right: The ground truth.



## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## <module>#import:mpl_toolkits.mplot3d {lead}
Though the following import is not directly being used, it is required
for 3D projection to work with matplotlib < 3.2

## <module>#assign:ax {lead}
Plot the ground truth

## <module>#assign:y~2 {lead}
Reorder the labels to have colors matching the cluster results
