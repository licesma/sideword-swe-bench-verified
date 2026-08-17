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



## <module>#import:sklearn.decomposition {lead}
Authors: Gael Varoquaux
         Jaques Grobler
         Kevin Hughes
License: BSD 3 clause

## e {lead}
\#############################################################################
Create the data

## plot_figs {lead}
\#############################################################################
Plot the figures

## plot_figs#assign:pca {lead}
Using SciPy's SVD, this would be:
_, pca_score, V = scipy.linalg.svd(Y, full_matrices=False)
