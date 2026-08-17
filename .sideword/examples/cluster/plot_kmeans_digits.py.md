---
style: plain
---

## <module> {doc}

===========================================================
A demo of K-Means clustering on the handwritten digits data
===========================================================

In this example we compare the various initialization strategies for
K-means in terms of runtime and quality of the results.

As the ground truth is known here, we also apply different cluster
quality metrics to judge the goodness of fit of the cluster labels to the
ground truth.

Cluster quality metrics evaluated (see :ref:`clustering_evaluation` for
definitions and discussions of the metrics):

=========== ========================================================
Shorthand    full name
=========== ========================================================
homo         homogeneity score
compl        completeness score
v-meas       V measure
ARI          adjusted Rand index
AMI          adjusted mutual information
silhouette   silhouette coefficient
=========== ========================================================



## pca {lead}
in this case the seeding of the centers is deterministic, hence we run the
kmeans algorithm only once with n_init=1

## reduced_data {lead}
\#############################################################################
Visualize the results on PCA-reduced data

## h {lead}
Step size of the mesh. Decrease to increase the quality of the VQ.

## h {trail}
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#assign:x_min, x_max {lead}
Plot the decision boundary. For that, we will assign a color to each

## Z {lead}
Obtain labels for each point in mesh. Use last trained model.

## <module>#assign:Z~2 {lead}
Put the result into a color plot

## centroids {lead}
Plot the centroids as a white X
