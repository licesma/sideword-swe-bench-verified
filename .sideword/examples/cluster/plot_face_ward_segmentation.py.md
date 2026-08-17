---
style: plain
---

## <module> {doc}

=========================================================================
A demo of structured Ward hierarchical clustering on a raccoon face image
=========================================================================

Compute the segmentation of a 2D image with Ward hierarchical
clustering. The clustering is spatially constrained in order
for each segmented region to be in one piece.


## <module>#call:print~1 {lead}
Author : Vincent Michel, 2010
         Alexandre Gramfort, 2011
License: BSD 3 clause

## <module>#try {lead}
\#############################################################################
Generate data

## <module>#try {trail}
SciPy >= 0.16 have face in misc

## <module>#assign:face {lead}
Resize it to 10% of the original size to speed up the processing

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
