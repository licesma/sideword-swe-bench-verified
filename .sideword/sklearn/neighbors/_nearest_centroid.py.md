---
style: numpy
---

## <module> {doc}

Nearest Centroid Classification


## <module>#import:warnings {lead}
Author: Robert Layton <robertlayton@gmail.com>
        Olivier Grisel <olivier.grisel@ensta.org>

License: BSD 3 clause

## NearestCentroid.fit {doc}

        Fit the NearestCentroid model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.
            Note that centroid shrinking cannot be used with sparse matrices.
        y : array-like of shape (n_samples,)
            Target values.

        Returns
        -------
        self : object
            Fitted estimator.
        

## NearestCentroid.fit#if:self.metric == "manhattan" {lead}
If X is sparse and the metric is "manhattan", store it in a csc
format is easier to calculate the median.

## NearestCentroid.centroids_ {lead}
Mask mapping each class to its members.

## NearestCentroid.fit#assign:nk {lead}
Number of clusters in each class.

## NearestCentroid.fit#for:cur_class in range(n_classes)/if:self.metric == "manhattan" {lead}
XXX: Update other averaging methods according to the metrics.

## NearestCentroid.fit#for:cur_class in range(n_classes)/if:self.metric == "manhattan"/if:not is_X_sparse {lead}
NumPy does not calculate median of sparse matrices.

## NearestCentroid.fit#if:self.shrink_threshold/assign:m {lead}
m parameter for determining deviation

## NearestCentroid.fit#if:self.shrink_threshold/assign:variance~1 {lead}
Calculate deviation using the standard deviation of centroids.

## NearestCentroid.fit#if:self.shrink_threshold/assign:s~2/arg:s {trail}
To deter outliers from affecting the results.

## NearestCentroid.fit#if:self.shrink_threshold/assign:mm/arg:len(m)/arg:m {trail}
Reshape to allow broadcasting.

## NearestCentroid.fit#if:self.shrink_threshold/assign:signs {lead}
Soft thresholding: if the deviation crosses 0 during shrinking,
it becomes zero.

## NearestCentroid.fit#if:self.shrink_threshold/assign:msd {lead}
Now adjust the centroids using the deviation

## NearestCentroid.predict {doc}
Perform classification on an array of test vectors `X`.

        The predicted class `C` for each sample in `X` is returned.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Test samples.

        Returns
        -------
        C : ndarray of shape (n_samples,)
            The predicted classes.

        Notes
        -----
        If the metric constructor parameter is `"precomputed"`, `X` is assumed
        to be the distance matrix between the data to be predicted and
        `self.centroids_`.
        
