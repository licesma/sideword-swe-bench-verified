---
style: plain
---

## <module> {doc}

=============================================
Neighborhood Components Analysis Illustration
=============================================

This example illustrates a learned distance metric that maximizes
the nearest neighbors classification accuracy. It provides a visual
representation of this metric compared to the original point
space. Please refer to the :ref:`User Guide <nca>` for more information.


## <module>#import:numpy {lead}
License: BSD 3 clause

## <module>#assign:X, y {lead}
\#############################################################################
Original points
---------------
First we create a data set of 9 samples from 3 classes, and plot the points
in the original space. For this example, we focus on the classification of
point no. 3. The thickness of a link between point no. 3 and another point
is proportional to their distance.

## <module>#call:ax.axis/arg:'equal' {trail}
so that boundaries are displayed correctly as circles

## link_thickness_i#assign:exp_dist_embedded {lead}
compute exponentiated distances (use the log-sum-exp trick to
avoid numerical instabilities

## nca {lead}
\#############################################################################
Learning an embedding
---------------------
We use :class:`~sklearn.neighbors.NeighborhoodComponentsAnalysis` to learn an
embedding and plot the points after the transformation. We then take the
embedding and find the nearest neighbors.
