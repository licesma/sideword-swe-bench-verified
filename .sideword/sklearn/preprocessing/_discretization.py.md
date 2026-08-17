---
style: numpy
---

## <module> {lead~1}
Author: Henry Lin <hlin117@gmail.com>
        Tom Dupré la Tour

## <module> {lead~2}
License: BSD

## KBinsDiscretizer.fit {doc}

        Fit the estimator.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Data to be discretized.

        y : None
            Ignored. This parameter exists only for compatibility with
            :class:`~sklearn.pipeline.Pipeline`.

        sample_weight : ndarray of shape (n_samples,)
            Contains weight values to be associated with each sample.
            Only possible when `strategy` is set to `"quantile"`.

            .. versionadded:: 1.3

        Returns
        -------
        self : object
            Returns the instance itself.
        

## KBinsDiscretizer.fit#if:self.dtype in (np.float64, np.float32)/else {trail}
self.dtype is None

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == "uniform"/elif:self.strategy == "kmeans"/import:..cluster/item:KMeans {trail}
fixes import loops

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == "uniform"/elif:self.strategy == "kmeans"/assign:uniform_edges {lead}
Deterministic initialization with uniform spacing

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == "uniform"/elif:self.strategy == "kmeans"/assign:km {lead}
1D k-means procedure

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == "uniform"/elif:self.strategy == "kmeans"/call:centers.sort {lead}
Must sort, centers may be unsorted even with sorted init

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy in ("quantile", "kmeans") {lead}
Remove bins whose width are too small (i.e., <= 1e-8)

## KBinsDiscretizer.fit#if:"onehot" in self.encode/call:self._encoder.fit {lead}
Fit the OneHotEncoder with toy datasets
so that it's ready for use after the KBinsDiscretizer is fitted

## KBinsDiscretizer._validate_n_bins {doc}
Returns n_bins_, the number of bins per feature.

## KBinsDiscretizer.transform {doc}

        Discretize the data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Data to be discretized.

        Returns
        -------
        Xt : {ndarray, sparse matrix}, dtype={np.float32, np.float64}
            Data in the binned space. Will be a sparse matrix if
            `self.encode='onehot'` and ndarray otherwise.
        

## KBinsDiscretizer.transform#assign:dtype {lead}
check input and attribute dtypes

## KBinsDiscretizer.transform#try/finally/assign:self._encoder.dtype {lead}
revert the initial dtype to avoid modifying self.

## KBinsDiscretizer.inverse_transform {doc}

        Transform discretized data back to original feature space.

        Note that this function does not regenerate the original data
        due to discretization rounding.

        Parameters
        ----------
        Xt : array-like of shape (n_samples, n_features)
            Transformed data in the binned space.

        Returns
        -------
        Xinv : ndarray, dtype={np.float32, np.float64}
            Data in the original feature space.
        

## KBinsDiscretizer.get_feature_names_out {doc}
Get output feature names.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

            - If `input_features` is `None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then the following input feature names are generated:
              `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## KBinsDiscretizer.get_feature_names_out#return {lead}
ordinal encoding
