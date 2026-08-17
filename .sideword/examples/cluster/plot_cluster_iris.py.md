---
style: plain
---

## <module> {doc}

=========================================================
K-means Clustering
=========================================================

The plots display firstly what a K-means algorithm would yield
using three clusters. It is then shown what the effect of a bad
initialization is on the classification process:
By setting n_init to only 1 (default is 10), the amount of
times that the algorithm will be run with different centroid
seeds is reduced.
The next plot displays what using eight clusters would deliver
and finally the ground truth.



## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## <module>#import:mpl_toolkits.mplot3d {lead}
Though the following import is not directly being used, it is required
for 3D projection to work

## <module>#assign:fig {lead}
Plot the ground truth

## <module>#assign:y~2 {lead}
Reorder the labels to have colors matching the cluster results
