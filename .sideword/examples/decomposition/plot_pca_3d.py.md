---
style: plain
---

## <module> {doc}

=========================================================
Principal components analysis (PCA)
=========================================================

These figures aid in illustrating how a point cloud
can be very flat in one direction--which is where PCA
comes in to choose a direction that is not flat.



## <module> {lead}
Authors: Gael Varoquaux
         Jaques Grobler
         Kevin Hughes
License: BSD 3 clause

## <module>#import:numpy {lead}
Create the data
---------------

## <module>#import:sklearn.decomposition {lead}
Plot the figures
----------------

## <module>#import:mpl_toolkits.mplot3d {lead}
unused but required import for doing 3d projections with matplotlib < 3.2

## plot_figs#assign:pca {lead}
Using SciPy's SVD, this would be:
_, pca_score, Vt = scipy.linalg.svd(Y, full_matrices=False)
