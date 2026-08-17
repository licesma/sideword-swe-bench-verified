---
style: plain
---

## <module> {doc}

=====================================================
Gaussian process classification (GPC) on iris dataset
=====================================================

This example illustrates the predicted probability of GPC for an isotropic
and anisotropic RBF kernel on a two-dimensional version for the iris-dataset.
The anisotropic RBF kernel obtains slightly higher log-marginal-likelihood by
assigning different length-scales to the two feature dimensions.



## iris {lead}
import some data to play with

## X#item:: {trail}
we only take the first two features.

## h {trail}
step size in the mesh

## <module>#assign:x_min, x_max {lead}
create a mesh to plot in

## <module>#for:i, clf in enumerate((gpc_rbf_isotropic, gpc_rbf_anisotropic))/call:plt.subplot {lead}
Plot the predicted probabilities. For that, we will assign a color to
each point in the mesh [x_min, m_max]x[y_min, y_max].

## <module>#for:i, clf in enumerate((gpc_rbf_isotropic, gpc_rbf_anisotropic))/assign:Z~2 {lead}
Put the result into a color plot

## <module>#for:i, clf in enumerate((gpc_rbf_isotropic, gpc_rbf_anisotropic))/call:plt.scatter {lead}
Plot also the training points
