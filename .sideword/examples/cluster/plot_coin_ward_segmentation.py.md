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


## <module>#call:print~1 {lead}
Author : Vincent Michel, 2010
         Alexandre Gramfort, 2011
License: BSD 3 clause

## <module>#if:LooseVersion(skimage.__version__) >= '0.14' {lead}
these were introduced in skimage-0.14

## orig_coins {lead}
\#############################################################################
Generate data

## smoothened_coins {lead}
Resize it to 20% of the original size to speed up the processing
Applying a Gaussian filter for smoothing prior to down-scaling
reduces aliasing artifacts.

## connectivity {lead}
\#############################################################################
Define the structure A of the data. Pixels connected to their neighbors.

## <module>#call:print~2 {lead}
\#############################################################################
Compute clustering

## n_clusters {trail}
number of regions

## <module>#call:plt.figure {lead}
\#############################################################################
Plot the results on an image
