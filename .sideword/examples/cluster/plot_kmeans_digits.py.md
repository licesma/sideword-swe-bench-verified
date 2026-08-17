---
style: numpy
---

## <module> {doc}

===========================================================
A demo of K-Means clustering on the handwritten digits data
===========================================================

In this example we compare the various initialization strategies for K-means in
terms of runtime and quality of the results.

As the ground truth is known here, we also apply different cluster quality
metrics to judge the goodness of fit of the cluster labels to the ground truth.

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



## <module>#import:numpy {lead}
Load the dataset
----------------

We will start by loading the `digits` dataset. This dataset contains
handwritten digits from 0 to 9. In the context of clustering, one would like
to group images such that the handwritten digits on the image are the same.

## <module>#import:time {lead}
Define our evaluation benchmark
-------------------------------

We will first our evaluation benchmark. During this benchmark, we intend to
compare different initialization methods for KMeans. Our benchmark will:

* create a pipeline which will scale the data using a
  :class:`~sklearn.preprocessing.StandardScaler`;
* train and time the pipeline fitting;
* measure the performance of the clustering obtained via different metrics.

## bench_k_means {doc}
Benchmark to evaluate the KMeans initialization methods.

    Parameters
    ----------
    kmeans : KMeans instance
        A :class:`~sklearn.cluster.KMeans` instance with the initialization
        already set.
    name : str
        Name given to the strategy. It will be used to show the results in a
        table.
    data : ndarray of shape (n_samples, n_features)
        The data to cluster.
    labels : ndarray of shape (n_samples,)
        The labels used to compute the clustering metrics which requires some
        supervision.
    

## bench_k_means#assign:clustering_metrics {lead}
Define the metrics which require only the true labels and estimator
labels

## bench_k_means#assign:results~3 {lead}
The silhouette score requires the full dataset

## bench_k_means#assign:formatter_result {lead}
Show the results

## <module>#import:sklearn.cluster {lead}
Run the benchmark
-----------------

We will compare three approaches:

* an initialization using `kmeans++`. This method is stochastic and we will
  run the initialization 4 times;
* a random initialization. This method is stochastic as well and we will run
  the initialization 4 times;
* an initialization based on a :class:`~sklearn.decomposition.PCA`
  projection. Indeed, we will use the components of the
  :class:`~sklearn.decomposition.PCA` to initialize KMeans. This method is
  deterministic and a single initialization suffice.

## <module>#import:matplotlib.pyplot {lead}
Visualize the results on PCA-reduced data
-----------------------------------------

:class:`~sklearn.decomposition.PCA` allows to project the data from the
original 64-dimensional space into a lower dimensional space. Subsequently,
we can use :class:`~sklearn.decomposition.PCA` to project into a
2-dimensional space and plot the data and the clusters in this new space.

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
