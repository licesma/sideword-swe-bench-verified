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



## <module>#import:numpy {lead~1}
Authors:  Emmanuelle Gouillart <emmanuelle.gouillart@normalesup.org>
          Gael Varoquaux <gael.varoquaux@normalesup.org>
License: BSD 3 clause

## <module>#import:numpy {lead~2}
Generate the data
-----------------

## img {lead}
Plotting four circles
---------------------

## mask {lead}
We use a mask that limits to the foreground: the problem that we are
interested in here is not separating the objects from the background,
but separating them one from the other.

## <module>#import:sklearn.feature_extraction {lead}
Convert the image into a graph with the value of the gradient on the
edges.

## <module>#assign:graph.data~1 {lead}
Take a decreasing function of the gradient resulting in a segmentation
that is close to a Voronoi partition

## <module>#import:sklearn.cluster {lead}
Here we perform spectral clustering using the arpack solver since amg is
numerically unstable on this example. We then plot the results.

## <module>#assign:img~4 {lead}
Plotting two circles
--------------------
Here we repeat the above process but only consider the first two circles
we generated. Note that this results in a cleaner separation between the
circles as the region sizes are easier to balance in this case.
