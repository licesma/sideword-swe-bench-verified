---
style: plain
---

## <module> {doc}

=====================================================================
Decision boundary of label propagation versus SVM on the Iris dataset
=====================================================================

Comparison for decision boundary generated on iris dataset
between Label Propagation and SVM.

This demonstrates Label Propagation learning a good boundary
even with a small amount of labeled data.



## <module>#import:numpy {lead}
Authors: Clay Woolam <clay@woolam.org>
License: BSD

## h {lead}
step size in the mesh

## ls30 {lead}
we create an instance of SVM and fit out data. We do not scale our
data since we want to plot the support vectors

## <module>#assign:x_min, x_max {lead}
create a mesh to plot in

## titles {lead}
title for the plots

## <module>#for:i, (clf, y_train) in enumerate((ls30, ls50, ls100, rbf_svc))/call:plt.subplot {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:i, (clf, y_train) in enumerate((ls30, ls50, ls100, rbf_svc))/assign:Z~2 {lead}
Put the result into a color plot

## colors {lead}
Plot also the training points
