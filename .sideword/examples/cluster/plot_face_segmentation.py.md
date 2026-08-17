---
style: plain
---

## <module> {doc}

===================================================
Segmenting the picture of a raccoon face in regions
===================================================

This example uses :ref:`spectral_clustering` on a graph created from
voxel-to-voxel difference on an image to break this image into multiple
partly-homogeneous regions.

This procedure (spectral clustering on an image) is an efficient
approximate solution for finding normalized graph cuts.

There are two options to assign labels:

* with 'kmeans' spectral clustering will cluster samples in the embedding space
  using a kmeans algorithm
* whereas 'discrete' will iteratively search for the closest partition
  space to the embedding space.


## <module>#import:time {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>, Brian Cheung
License: BSD 3 clause

## <module>#try {lead}
load the raccoon face as a numpy array

## <module>#try {trail}
SciPy >= 0.16 have face in misc

## <module>#assign:face {lead}
Resize it to 10% of the original size to speed up the processing

## graph {lead}
Convert the image into a graph with the value of the gradient on the
edges.

## beta {lead}
Take a decreasing function of the gradient: an exponential
The smaller beta is, the more independent the segmentation is of the
actual image. For beta=1, the segmentation is close to a voronoi

## N_REGIONS {lead}
Apply spectral clustering (this step goes much faster if you have pyamg
installed)

## <module>#for:assign_labels in ('kmeans', 'discretize') {lead}
\############################################################################
Visualize the resulting regions
