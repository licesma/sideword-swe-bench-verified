---
style: plain
---

## <module> {doc}

===============================================================================
Selecting the number of clusters with silhouette analysis on KMeans clustering
===============================================================================

Silhouette analysis can be used to study the separation distance between the
resulting clusters. The silhouette plot displays a measure of how close each
point in one cluster is to points in the neighboring clusters and thus provides
a way to assess parameters like number of clusters visually. This measure has a
range of [-1, 1].

Silhouette coefficients (as these values are referred to as) near +1 indicate
that the sample is far away from the neighboring clusters. A value of 0
indicates that the sample is on or very close to the decision boundary between
two neighboring clusters and negative values indicate that those samples might
have been assigned to the wrong cluster.

In this example the silhouette analysis is used to choose an optimal value for
``n_clusters``. The silhouette plot shows that the ``n_clusters`` value of 3, 5
and 6 are a bad pick for the given data due to the presence of clusters with
below average silhouette scores and also due to wide fluctuations in the size
of the silhouette plots. Silhouette analysis is more ambivalent in deciding
between 2 and 4.

Also from the thickness of the silhouette plot the cluster size can be
visualized. The silhouette plot for cluster 0 when ``n_clusters`` is equal to
2, is bigger in size owing to the grouping of the 3 sub clusters into one big
cluster. However when the ``n_clusters`` is equal to 4, all the plots are more
or less of similar thickness and hence are of similar sizes as can be also
verified from the labelled scatter plot on the right.


## <module>#assign:X, y {lead}
Generating the sample data from make_blobs
This particular setting has one distinct cluster and 3 clusters placed close
together.

## <module>#assign:X, y/arg:random_state {trail}
For reproducibility

## <module>#for:n_clusters in range_n_clusters/assign:fig, (ax1, ax2) {lead}
Create a subplot with 1 row and 2 columns

## <module>#for:n_clusters in range_n_clusters/call:ax1.set_xlim {lead}
The 1st subplot is the silhouette plot
The silhouette coefficient can range from -1, 1 but in this example all
lie within [-0.1, 1]

## <module>#for:n_clusters in range_n_clusters/call:ax1.set_ylim {lead}
The (n_clusters+1)*10 is for inserting blank space between silhouette
plots of individual clusters, to demarcate them clearly.

## clusterer {lead}
Initialize the clusterer with n_clusters value and a random generator
seed of 10 for reproducibility.

## silhouette_avg {lead}
The silhouette_score gives the average value for all the samples.
This gives a perspective into the density and separation of the formed
clusters

## sample_silhouette_values {lead}
Compute the silhouette scores for each sample

## ith_cluster_silhouette_values {lead}
Aggregate the silhouette scores for samples belonging to
cluster i, and sort them

## <module>#for:n_clusters in range_n_clusters/for:i in range(n_clusters)/call:ax1.text {lead}
Label the silhouette plots with their cluster numbers at the middle

## <module>#for:n_clusters in range_n_clusters/for:i in range(n_clusters)/assign:y_lower {lead}
Compute the new y_lower for next plot

## <module>#for:n_clusters in range_n_clusters/for:i in range(n_clusters)/assign:y_lower {trail}
10 for the 0 samples

## <module>#for:n_clusters in range_n_clusters/call:ax1.axvline {lead}
The vertical line for average silhouette score of all the values

## <module>#for:n_clusters in range_n_clusters/call:ax1.set_yticks/arg:[] {trail}
Clear the yaxis labels / ticks

## colors {lead}
2nd Plot showing the actual clusters formed

## centers {lead}
Labeling the clusters

## <module>#for:n_clusters in range_n_clusters/call:ax2.scatter~2 {lead}
Draw white circles at cluster centers
