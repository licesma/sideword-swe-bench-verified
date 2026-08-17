---
style: plain
---

## <module> {doc}

=========================================================
Sparsity Example: Fitting only features 1  and 2
=========================================================

Features 1 and 2 of the diabetes-dataset are fitted and
plotted below. It illustrates that although feature 2
has a strong coefficient on the full model, it does not
give us much regarding `y` when compared to just feature 1.


## <module> {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## <module>#import:sklearn~1 {lead}
First we load the diabetes dataset.

## <module>#import:sklearn~2 {lead}
Next we fit a linear regression model.

## <module>#import:matplotlib.pyplot {lead}
Finally we plot the figure from three different views.

## <module>#import:mpl_toolkits.mplot3d {lead}
unused but required import for doing 3d projections with matplotlib < 3.2

## elev {lead}
Generate the three different figures from different views
