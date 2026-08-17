---
style: numpy
---

## <module> {doc}
Bisecting K-means clustering.

## <module> {lead}
Author: Michal Krawczyk <mkrwczyk.1@gmail.com>

## _BisectingTree {doc}
Tree structure representing the hierarchical clusters of BisectingKMeans.

## _BisectingTree.__init__ {doc}
Create a new cluster node in the tree.

        The node holds the center of this cluster and the indices of the data points
        that belong to it.
        

## _BisectingTree.split {doc}
Split the cluster node into two subclusters.

## _BisectingTree.split#assign:self.indices {lead}
reset the indices attribute to save memory

## _BisectingTree.get_cluster_to_bisect {doc}
Return the cluster node to bisect next.

        It's based on the score of the cluster, which can be either the number of
        data points assigned to that cluster or the inertia of that cluster
        (see `bisecting_strategy` for details).
        

## _BisectingTree.iter_leaves {doc}
Iterate over all the cluster leaves in the tree.

## BisectingKMeans._warn_mkl_vcomp {doc}
Warn when vcomp and mkl are both present

## BisectingKMeans._inertia_per_cluster {doc}
Calculate the sum of squared errors (inertia) per cluster.

        Parameters
        ----------
        X : {ndarray, csr_matrix} of shape (n_samples, n_features)
            The input samples.

        centers : ndarray of shape (n_clusters, n_features)
            The cluster centers.

        labels : ndarray of shape (n_samples,)
            Index of the cluster each sample belongs to.

        sample_weight : ndarray of shape (n_samples,)
            The weights for each observation in X.

        Returns
        -------
        inertia_per_cluster : ndarray of shape (n_clusters,)
            Sum of squared errors (inertia) for each cluster.
        

## BisectingKMeans._bisect {doc}
Split a cluster into 2 subsclusters.

        Parameters
        ----------
        X : {ndarray, csr_matrix} of shape (n_samples, n_features)
            Training instances to cluster.

        x_squared_norms : ndarray of shape (n_samples,)
            Squared euclidean norm of each data point.

        sample_weight : ndarray of shape (n_samples,)
            The weights for each observation in X.

        cluster_to_bisect : _BisectingTree node object
            The cluster node to split.
        

## BisectingKMeans._bisect#for:_ in range(self.n_init) {lead}
Split samples in X into 2 clusters.
Repeating `n_init` times to obtain best clusters

## BisectingKMeans._bisect#for:_ in range(self.n_init)/if:best_inertia is None or inertia < best_inertia * (1 - 1e-6) {lead}
allow small tolerance on the inertia to accommodate for
non-deterministic rounding errors due to parallel computation

## BisectingKMeans._bisect#if:self.bisecting_strategy == "biggest_inertia"/else {trail}
bisecting_strategy == "largest_cluster"

## BisectingKMeans._bisect#if:self.bisecting_strategy == "biggest_inertia"/else/assign:scores {lead}
Using minlength to make sure that we have the counts for both labels even
if all samples are labelled 0.

## BisectingKMeans.fit {doc}
Compute bisecting k-means clustering.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)

            Training instances to cluster.

            .. note:: The data will be converted to C ordering,
                which will cause a memory copy
                if the given data is not C-contiguous.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

        Returns
        -------
        self
            Fitted estimator.
        

## BisectingKMeans.fit#if:not sp.issparse(X)~1 {lead}
Subtract of mean of X for more accurate distance computations

## BisectingKMeans._bisecting_tree {lead}
Initialize the hierarchical clusters tree

## BisectingKMeans.fit#for:_ in range(self.n_clusters - 1)/assign:cluster_to_bisect {lead}
Chose cluster to bisect

## BisectingKMeans.fit#for:_ in range(self.n_clusters - 1)/call:self._bisect {lead}
Split this cluster into 2 subclusters

## BisectingKMeans.labels_ {lead}
Aggregate final labels and centers from the bisecting tree

## BisectingKMeans.fit#for:i, cluster_node in enumerate(self._bisecting_tree.iter_leaves())/assign:cluster_node.label {trail}
label final clusters for future prediction

## BisectingKMeans.fit#for:i, cluster_node in enumerate(self._bisecting_tree.iter_leaves())/assign:cluster_node.indices {trail}
release memory

## BisectingKMeans.fit#if:not sp.issparse(X)~2 {lead}
Restore original data

## BisectingKMeans.predict {doc}
Predict which cluster each sample in X belongs to.

        Prediction is made by going down the hierarchical tree
        in searching of closest leaf cluster.

        In the vector quantization literature, `cluster_centers_` is called
        the code book and each value returned by `predict` is the index of
        the closest code in the code book.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data to predict.

        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Index of the cluster each sample belongs to.
        

## BisectingKMeans.predict#assign:sample_weight {lead}
sample weights are unused but necessary in cython helpers

## BisectingKMeans._predict_recursive {doc}
Predict recursively by going down the hierarchical tree.

        Parameters
        ----------
        X : {ndarray, csr_matrix} of shape (n_samples, n_features)
            The data points, currently assigned to `cluster_node`, to predict between
            the subclusters of this node.

        sample_weight : ndarray of shape (n_samples,)
            The weights for each observation in X.

        cluster_node : _BisectingTree node object
            The cluster node of the hierarchical tree.

        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Index of the cluster each sample belongs to.
        

## BisectingKMeans._predict_recursive#if:cluster_node.left is None/return {lead}
This cluster has no subcluster. Labels are just the label of the cluster.

## BisectingKMeans._predict_recursive#assign:centers {lead}
Determine if data points belong to the left or right subcluster

## BisectingKMeans._predict_recursive#assign:labels {lead}
Compute the labels for each subset of the data points.
