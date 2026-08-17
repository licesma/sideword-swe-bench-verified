---
style: plain
---

## <module> {doc}

================================================
Segmenting the picture of greek coins in regions
================================================

This example uses :ref:`spectral_clustering` on a graph created from
voxel-to-voxel difference on an image to break this image into multiple
partly-homogeneous regions.

This procedure (spectral clustering on an image) is an efficient
approximate solution for finding normalized graph cuts.

There are three options to assign labels:

* 'kmeans' spectral clustering clusters samples in the embedding space
  using a kmeans algorithm
* 'discrete' iteratively searches for the closest partition
  space to the embedding space of spectral clustering.
* 'cluster_qr' assigns labels using the QR factorization with pivoting
  that directly determines the partition in the embedding space.


## <module>#import:time {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
        Brian Cheung
        Andrew Knyazev <Andrew.Knyazev@ucdenver.edu>
License: BSD 3 clause

## orig_coins {lead}
load the coins as a numpy array

## smoothened_coins {lead}
Resize it to 20% of the original size to speed up the processing
Applying a Gaussian filter for smoothing prior to down-scaling
reduces aliasing artifacts.

## graph {lead}
Convert the image into a graph with the value of the gradient on the
edges.

## beta {lead}
Take a decreasing function of the gradient: an exponential
The smaller beta is, the more independent the segmentation is of the
actual image. For beta=1, the segmentation is close to a voronoi

## n_regions {lead}
The number of segmented regions to display needs to be chosen manually.
The current version of 'spectral_clustering' does not support determining
the number of good quality clusters automatically.

## n_regions_plus {lead~1}
Compute and visualize the resulting regions

## n_regions_plus {lead~2}
Computing a few extra eigenvectors may speed up the eigen_solver.
The spectral clustering quality may also benetif from requesting
extra regions for segmentation.

## <module>#for:assign_labels in ("kmeans", "discretize", "cluster_qr") {lead}
Apply spectral clustering using the default eigen_solver='arpack'.
Any implemented solver can be used: eigen_solver='arpack', 'lobpcg', or 'amg'.
Choosing eigen_solver='amg' requires an extra package called 'pyamg'.
The quality of segmentation and the speed of calculations is mostly determined
by the choice of the solver and the value of the tolerance 'eigen_tol'.
TODO: varying eigen_tol seems to have no effect for 'lobpcg' and 'amg' #21243.

## <module>#for:assign_labels in ("kmeans", "discretize", "cluster_qr")/for:l in range(n_regions)/call:plt.contour/arg:labels == l {post}
To view individual segments as appear comment in plt.pause(0.5)

## <module> {post}
TODO: After #21194 is merged and #21243 is fixed, check which eigen_solver
is the best and set eigen_solver='arpack', 'lobpcg', or 'amg' and eigen_tol
explicitly in this example.
