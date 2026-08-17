---
style: plain
---

## <module> {doc}

===========================================
Spectral clustering for image segmentation
===========================================

In this example, an image with connected circles is generated and
spectral clustering is used to separate the circles.

In these settings, the :ref:`spectral_clustering` approach solves the problem
know as 'normalized graph cuts': the image is seen as a graph of
connected voxels, and the spectral clustering algorithm amounts to
choosing graph cuts defining regions while minimizing the ratio of the
gradient along the cut, and the volume of the region.

As the algorithm tries to balance the volume (ie balance the region
sizes), if we take circles with different sizes, the segmentation fails.

In addition, as there is no useful information in the intensity of the image,
or its gradient, we choose to perform the spectral clustering on a graph
that is only weakly informed by the gradient. This is close to performing
a Voronoi partition of the graph.

In addition, we use the mask of the objects to restrict the graph to the
outline of the objects. In this example, we are interested in
separating the objects one from the other, and not from the background.


## <module>#import:numpy {lead}
Authors:  Emmanuelle Gouillart <emmanuelle.gouillart@normalesup.org>
          Gael Varoquaux <gael.varoquaux@normalesup.org>
License: BSD 3 clause

## img {lead}
\#############################################################################
4 circles

## mask {lead}
We use a mask that limits to the foreground: the problem that we are
interested in here is not separating the objects from the background,
but separating them one from the other.

## graph {lead}
Convert the image into a graph with the value of the gradient on the
edges.

## <module>#assign:graph.data~1 {lead}
Take a decreasing function of the gradient: we take it weakly
dependent from the gradient the segmentation is close to a voronoi

## labels {lead}
Force the solver to be arpack, since amg is numerically
unstable on this example

## <module>#assign:img~4 {lead}
\#############################################################################
2 circles
