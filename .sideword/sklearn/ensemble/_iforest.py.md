---
style: numpy
---

## <module> {lead}
Authors: Nicolas Goix <nicolas.goix@telecom-paristech.fr>
         Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
License: BSD 3 clause

## IsolationForest.__init__#call:super().__init__/arg:bootstrap {lead}
here above max_features has no links with self.max_features

## IsolationForest._parallel_args#return {lead}
ExtraTreeRegressor releases the GIL, so it's more efficient to use
a thread-based backend rather than a process-based backend so as
to avoid suffering from communication overhead and extra memory
copies.

## IsolationForest.fit {doc}

        Fit estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Use ``dtype=np.float32`` for maximum
            efficiency. Sparse matrices are also supported, use sparse
            ``csc_matrix`` for maximum efficiency.

        y : Ignored
            Not used, present for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.

        Returns
        -------
        self : object
            Fitted estimator.
        

## IsolationForest.fit#if:issparse(X)/call:X.sort_indices {lead}
Pre-sort indices to avoid that each individual tree of the
ensemble sorts the indices.

## IsolationForest.fit#assign:n_samples {lead}
ensure that max_sample is in [1, n_samples]:

## IsolationForest.fit#if:isinstance(self.max_samples, str) and self.max_samples == "auto"/else {trail}
max_samples is float

## IsolationForest.offset_ {lead}
0.5 plays a special role as described in the original paper.
we take the opposite as we consider the opposite of their score.

## IsolationForest.fit#assign:self.offset_ {lead}
else, define offset_ wrt contamination parameter

## IsolationForest.predict {doc}

        Predict if a particular sample is an outlier or not.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        is_inlier : ndarray of shape (n_samples,)
            For each observation, tells whether or not (+1 or -1) it should
            be considered as an inlier according to the fitted model.
        

## IsolationForest.decision_function {doc}

        Average anomaly score of X of the base classifiers.

        The anomaly score of an input sample is computed as
        the mean anomaly score of the trees in the forest.

        The measure of normality of an observation given a tree is the depth
        of the leaf containing this observation, which is equivalent to
        the number of splittings required to isolate this point. In case of
        several observations n_left in the leaf, the average path length of
        a n_left samples isolation tree is added.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        scores : ndarray of shape (n_samples,)
            The anomaly score of the input samples.
            The lower, the more abnormal. Negative scores represent outliers,
            positive scores represent inliers.
        

## IsolationForest.decision_function#param:self {post}
We subtract self.offset_ to make 0 be the threshold value for being
an outlier:

## IsolationForest.score_samples {doc}

        Opposite of the anomaly score defined in the original paper.

        The anomaly score of an input sample is computed as
        the mean anomaly score of the trees in the forest.

        The measure of normality of an observation given a tree is the depth
        of the leaf containing this observation, which is equivalent to
        the number of splittings required to isolate this point. In case of
        several observations n_left in the leaf, the average path length of
        a n_left samples isolation tree is added.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        scores : ndarray of shape (n_samples,)
            The anomaly score of the input samples.
            The lower, the more abnormal.
        

## IsolationForest.score_samples#param:self {post}
code structure from ForestClassifier/predict_proba

## IsolationForest.score_samples#assign:X {lead}
Check data

## IsolationForest.score_samples#return {lead}
Take the opposite of the scores as bigger is better (here less
abnormal)

## IsolationForest._compute_chunked_score_samples#assign:chunk_n_rows {lead}
We get as many rows as possible within our working_memory budget
(defined by sklearn.get_config()['working_memory']) to store
self._max_features in each row during computation.

Note:
 - this will get at least 1 row, even if 1 row of score will
   exceed working_memory.
 - this does only account for temporary memory usage while loading
   the data needed to compute the scores -- the returned scores
   themselves are 1D.

## IsolationForest._compute_chunked_score_samples#for:sl in slices/assign:scores[sl] {lead}
compute score on the slices of test samples:

## IsolationForest._compute_score_samples {doc}

        Compute the score of each samples in X going through the extra trees.

        Parameters
        ----------
        X : array-like or sparse matrix
            Data matrix.

        subsample_features : bool
            Whether features should be subsampled.
        

## IsolationForest._compute_score_samples#assign:scores {lead}
For a single training sample, denominator and depth are 0.
Therefore, we set the score manually to 1.

## _average_path_length {doc}

    The average path length in a n_samples iTree, which is equal to
    the average path length of an unsuccessful BST search since the
    latter has the same structure as an isolation tree.
    Parameters
    ----------
    n_samples_leaf : array-like of shape (n_samples,)
        The number of training samples in each test sample leaf, for
        each estimators.

    Returns
    -------
    average_path_length : ndarray of shape (n_samples,)
    
