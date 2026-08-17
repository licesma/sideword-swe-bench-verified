---
style: plain
---

## <module> {doc}

====================================================================
Comparison of the K-Means and MiniBatchKMeans clustering algorithms
====================================================================

We want to compare the performance of the MiniBatchKMeans and KMeans:
the MiniBatchKMeans is faster, but gives slightly different results (see
:ref:`mini_batch_kmeans`).

We will cluster a set of data, first with KMeans and then with
MiniBatchKMeans, and plot the results.
We will also plot the points that are labelled differently between the two
algorithms.



## <module>#import:numpy {lead}
Generate the data
-----------------

We start by generating the blobs of data to be clustered.

## <module>#import:time {lead}
Compute clustering with KMeans
------------------------------

## <module>#import:sklearn.cluster~2 {lead}
Compute clustering with MiniBatchKMeans
---------------------------------------

## <module>#import:sklearn.metrics.pairwise {lead}
Establishing parity between clusters
------------------------------------

We want to have the same color for the same cluster from both the
MiniBatchKMeans and the KMeans algorithm. Let's pair the cluster centers per
closest one.

## <module>#import:matplotlib.pyplot {lead}
Plotting the results
--------------------

## ax {lead}
KMeans

## <module>#assign:ax~2 {lead}
MiniBatchKMeans

## different {lead}
Initialize the different array to all False
