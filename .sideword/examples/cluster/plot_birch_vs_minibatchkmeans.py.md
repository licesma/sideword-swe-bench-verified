---
style: plain
---

## <module> {doc}

=================================
Compare BIRCH and MiniBatchKMeans
=================================

This example compares the timing of Birch (with and without the global
clustering step) and MiniBatchKMeans on a synthetic dataset having
100,000 samples and 2 features generated using make_blobs.

If ``n_clusters`` is set to None, the data is reduced from 100,000
samples to a set of 158 clusters. This can be viewed as a preprocessing
step before the final (global) clustering step that further reduces these
158 clusters to 100 clusters.


## <module>#call:print~1 {lead}
Authors: Manoj Kumar <manojkumarsivaraj334@gmail.com
         Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
License: BSD 3 clause

## xx {lead}
Generate centers for the blobs so that it forms a 10 X 10 grid.

## <module>#assign:X, y {lead}
Generate blobs to do a comparison between MiniBatchKMeans and Birch.

## colors_ {lead}
Use all colors that matplotlib provides by default.

## birch_models {lead}
Compute clustering with Birch with and without the final clustering step
and plot.

## labels {lead}
Plot result

## mbk {lead}
Compute clustering with MiniBatchKMeans.
