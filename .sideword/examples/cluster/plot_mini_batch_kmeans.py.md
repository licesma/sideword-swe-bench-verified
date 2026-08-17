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


## <module>#call:np.random.seed {lead}
\#############################################################################
Generate sample data

## k_means {lead}
\#############################################################################
Compute clustering with Means

## mbk {lead}
\#############################################################################
Compute clustering with MiniBatchKMeans

## fig {lead}
\#############################################################################
Plot result

## k_means_cluster_centers {lead}
We want to have the same colors for the same cluster from the
MiniBatchKMeans and the KMeans algorithm. Let's pair the cluster centers per
closest one.

## ax {lead}
KMeans

## <module>#assign:ax~2 {lead}
MiniBatchKMeans

## different {lead}
Initialise the different array to all False
