---
style: numpy
---

## <module>#import:__future__ {lead}
Authors: Manoj Kumar <manojkumarsivaraj334@gmail.com>
         Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
         Joel Nothman <joel.nothman@gmail.com>
License: BSD 3 clause

## _iterate_sparse_X {doc}
This little hack returns a densified row when iterating over a sparse
    matrix, instead of constructing a sparse matrix for every row that is
    expensive.
    

## _split_node {doc}
The node has to be split if there is no place for a new subcluster
    in the node.
    1. Two empty nodes and two empty subclusters are initialized.
    2. The pair of distant subclusters are found.
    3. The properties of the empty subclusters and nodes are updated
       according to the nearest distance between the subclusters to the
       pair of distant subclusters.
    4. The two nodes are set as children to the two subclusters.
    

## _CFNode {doc}
Each node in a CFTree is called a CFNode.

    The CFNode can have a maximum of branching_factor
    number of CFSubclusters.

    Parameters
    ----------
    threshold : float
        Threshold needed for a new subcluster to enter a CFSubcluster.

    branching_factor : int
        Maximum number of CF subclusters in each node.

    is_leaf : bool
        We need to know if the CFNode is a leaf or not, in order to
        retrieve the final subclusters.

    n_features : int
        The number of features.

    Attributes
    ----------
    subclusters_ : array-like
        list of subclusters for a particular CFNode.

    prev_leaf_ : _CFNode
        prev_leaf. Useful only if is_leaf is True.

    next_leaf_ : _CFNode
        next_leaf. Useful only if is_leaf is True.
        the final subclusters.

    init_centroids_ : ndarray, shape (branching_factor + 1, n_features)
        manipulate ``init_centroids_`` throughout rather than centroids_ since
        the centroids are just a view of the ``init_centroids_`` .

    init_sq_norm_ : ndarray, shape (branching_factor + 1,)
        manipulate init_sq_norm_ throughout. similar to ``init_centroids_``.

    centroids_ : ndarray
        view of ``init_centroids_``.

    squared_norm_ : ndarray
        view of ``init_sq_norm_``.

    

## _CFNode.subclusters_ {lead}
The list of subclusters, centroids and squared norms
to manipulate throughout.

## _CFNode.centroids_ {lead}
Keep centroids and squared norm as views. In this way
if we change init_centroids and init_sq_norm_, it is
sufficient,

## _CFNode.update_split_subclusters {doc}
Remove a subcluster from a node and update it with the
        split subclusters.
        

## _CFNode.insert_cf_subcluster {doc}
Insert a new subcluster into the node.

## _CFNode.insert_cf_subcluster#assign:dist_matrix~1 {lead}
We need to find the closest subcluster among all the
subclusters so that we can insert our new subcluster.

## _CFNode.insert_cf_subcluster#if:closest_subcluster.child_ is not None {lead}
If the subcluster has a child, we need a recursive strategy.

## _CFNode.insert_cf_subcluster#if:closest_subcluster.child_ is not None/if:not split_child/call:closest_subcluster.update {lead}
If it is determined that the child need not be split, we
can just update the closest_subcluster

## _CFNode.insert_cf_subcluster#if:closest_subcluster.child_ is not None/if:not split_child/else {lead}
things not too good. we need to redistribute the subclusters in
our child node, and add a new subcluster in the parent
subcluster to accommodate the new child.

## _CFNode.insert_cf_subcluster#if:closest_subcluster.child_ is not None/else {lead}
good to go!

## _CFNode.insert_cf_subcluster#if:closest_subcluster.child_ is not None/else/if:merged/elif:len(self.subclusters_) < self.branching_factor {lead}
not close to any other subclusters, and we still
have space, so add.

## _CFNode.insert_cf_subcluster#if:closest_subcluster.child_ is not None/else/if:merged/else {lead}
We do not have enough space nor is it closer to an
other subcluster. We need to split.

## _CFSubcluster {doc}
Each subcluster in a CFNode is called a CFSubcluster.

    A CFSubcluster can have a CFNode has its child.

    Parameters
    ----------
    linear_sum : ndarray, shape (n_features,), optional
        Sample. This is kept optional to allow initialization of empty
        subclusters.

    Attributes
    ----------
    n_samples_ : int
        Number of samples that belong to each subcluster.

    linear_sum_ : ndarray
        Linear sum of all the samples in a subcluster. Prevents holding
        all sample data in memory.

    squared_sum_ : float
        Sum of the squared l2 norms of all samples belonging to a subcluster.

    centroid_ : ndarray
        Centroid of the subcluster. Prevent recomputing of centroids when
        ``CFNode.centroids_`` is called.

    child_ : _CFNode
        Child Node of the subcluster. Once a given _CFNode is set as the child
        of the _CFNode, it is set to ``self.child_``.

    sq_norm_ : ndarray
        Squared norm of the subcluster. Used to prevent recomputing when
        pairwise minimum distances are computed.
    

## _CFSubcluster.merge_subcluster {doc}
Check if a cluster is worthy enough to be merged. If
        yes then merge.
        

## _CFSubcluster.radius {doc}
Return radius of the subcluster

## Birch.fit {doc}

        Build a CF Tree for the input data.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data.

        y : Ignored

        

## Birch._fit#assign:partial_fit {lead}
If partial_fit is called for the first time or fit is called, we
start a new tree.

## Birch.root_ {lead}
The first root is the leaf. Manipulate this object throughout.

## Birch.dummy_leaf_ {lead}
To enable getting back subclusters.

## Birch._fit#if:not sparse.issparse(X) {lead}
Cannot vectorize. Enough to convince to use cython.

## Birch._get_leaves {doc}

        Retrieve the leaves of the CF Node.

        Returns
        -------
        leaves : array-like
            List of the leaf nodes.
        

## Birch.partial_fit {doc}

        Online learning. Prevents rebuilding of CFTree from scratch.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features), None
            Input data. If X is not provided, only the global clustering
            step is done.

        y : Ignored

        

## Birch.partial_fit#if:X is None/call:self._global_clustering {lead}
Perform just the final global clustering step.

## Birch._check_fit#assign:has_partial_fit {lead}
Called by partial_fit, before fitting.

## Birch._check_fit#if:not (is_fitted or has_partial_fit) {lead}
Should raise an error if one does not fit before predicting.

## Birch.predict {doc}

        Predict data using the ``centroids_`` of subclusters.

        Avoid computation of the row norms of X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data.

        Returns
        -------
        labels : ndarray, shape(n_samples)
            Labelled data.
        

## Birch.transform {doc}

        Transform X into subcluster centroids dimension.

        Each dimension represents the distance from the sample point to each
        cluster centroid.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data.

        Returns
        -------
        X_trans : {array-like, sparse matrix}, shape (n_samples, n_clusters)
            Transformed data.
        

## Birch._global_clustering {doc}

        Global clustering for the subclusters obtained after fitting
        

## Birch._global_clustering#assign:not_enough_centroids {lead}
Preprocessing for the global clustering.

## Birch._global_clustering#if:isinstance(clusterer, int)/if:len(centroids) < self.n_clusters {lead}
There is no need to perform the global clustering step.

## Birch._subcluster_norms {lead}
To use in predict to avoid recalculation.

## Birch._global_clustering#if:clusterer is None or not_enough_centroids/else/assign:self.subcluster_labels_ {lead}
The global clustering step that clusters the subclusters of
the leaves. It assumes the centroids of the subclusters as
samples and finds the final centroids.
