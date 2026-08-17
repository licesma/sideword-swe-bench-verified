---
style: plain
---

## <module> {doc}

======================================================================
A demo of structured Ward hierarchical clustering on an image of coins
======================================================================

Compute the segmentation of a 2D image with Ward hierarchical
clustering. The clustering is spatially constrained in order
for each segmented region to be in one piece.



## <module> {lead}
Author : Vincent Michel, 2010
         Alexandre Gramfort, 2011
License: BSD 3 clause

## <module>#import:skimage.data {lead}
Generate data
-------------

## <module>#import:numpy {lead}
Resize it to 20% of the original size to speed up the processing
Applying a Gaussian filter for smoothing prior to down-scaling
reduces aliasing artifacts.

## <module>#import:sklearn.feature_extraction.image {lead}
Define structure of the data
----------------------------

Pixels are connected to their neighbors.

## <module>#import:time {lead}
Compute clustering
------------------

## n_clusters {trail}
number of regions

## <module>#import:matplotlib.pyplot {lead}
Plot the results on an image
----------------------------

Agglomerative clustering is able to segment each coin however, we have had to
use a ``n_cluster`` larger than the number of coins because the segmentation
is finding a large in the background.
