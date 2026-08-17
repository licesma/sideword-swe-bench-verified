---
style: numpy
---

## _assign_where {doc}
Assign X2 to X1 where cond is True.

    Parameters
    ----------
    X1 : ndarray or dataframe of shape (n_samples, n_features)
        Data.

    X2 : ndarray of shape (n_samples, n_features)
        Data to be assigned.

    cond : ndarray of shape (n_samples, n_features)
        Boolean mask to assign data.
    

## _assign_where#if:hasattr(X1, "mask") {trail}
pandas dataframes

## _assign_where#if:hasattr(X1, "mask")/else {trail}
ndarrays

## IterativeImputer._parameter_constraints#key:fill_value {trail}
any object is valid

## IterativeImputer._impute_one_feature {doc}
Impute a single feature from the others provided.

        This function predicts the missing values of one of the features using
        the current estimates of all the other features. The `estimator` must
        support `return_std=True` in its `predict` method for this function
        to work.

        Parameters
        ----------
        X_filled : ndarray
            Input data with the most recent imputations.

        mask_missing_values : ndarray
            Input data's missing indicator matrix.

        feat_idx : int
            Index of the feature currently being imputed.

        neighbor_feat_idx : ndarray
            Indices of the features to be used in imputing `feat_idx`.

        estimator : object
            The estimator to use at this step of the round-robin imputation.
            If `sample_posterior=True`, the estimator must support
            `return_std` in its `predict` method.
            If None, it will be cloned from self._estimator.

        fit_mode : boolean, default=True
            Whether to fit and predict with the estimator or just predict.

        Returns
        -------
        X_filled : ndarray
            Input data with `X_filled[missing_row_mask, feat_idx]` updated.

        estimator : estimator with sklearn API
            The fitted estimator used to impute
            `X_filled[missing_row_mask, feat_idx]`.
        

## IterativeImputer._impute_one_feature#if:np.sum(missing_row_mask) == 0 {lead}
if no missing values, don't predict

## IterativeImputer._impute_one_feature#assign:X_test {lead}
get posterior samples if there is at least one missing value

## IterativeImputer._impute_one_feature#if:self.sample_posterior/assign:positive_sigmas {lead}
two types of problems: (1) non-positive sigmas
(2) mus outside legal range of min_value and max_value
(results in inf sample)

## IterativeImputer._impute_one_feature#if:self.sample_posterior/assign:inrange_mask {lead}
the rest can be sampled without statistical issues

## IterativeImputer._impute_one_feature#call:_safe_assign {lead}
update the feature

## IterativeImputer._get_neighbor_feat_idx {doc}
Get a list of other features to predict `feat_idx`.

        If `self.n_nearest_features` is less than or equal to the total
        number of features, then use a probability proportional to the absolute
        correlation between `feat_idx` and each other feature to randomly
        choose a subsample of the other features (without replacement).

        Parameters
        ----------
        n_features : int
            Number of features in `X`.

        feat_idx : int
            Index of the feature currently being imputed.

        abs_corr_mat : ndarray, shape (n_features, n_features)
            Absolute correlation matrix of `X`. The diagonal has been zeroed
            out and each feature has been normalized to sum to 1. Can be None.

        Returns
        -------
        neighbor_feat_idx : array-like
            The features to use to impute `feat_idx`.
        

## IterativeImputer._get_ordered_idx {doc}
Decide in what order we will update the features.

        As a homage to the MICE R package, we will have 4 main options of
        how to order the updates, and use a random order if anything else
        is specified.

        Also, this function skips features which have no missing values.

        Parameters
        ----------
        mask_missing_values : array-like, shape (n_samples, n_features)
            Input data's missing indicator matrix, where `n_samples` is the
            number of samples and `n_features` is the number of features.

        Returns
        -------
        ordered_idx : ndarray, shape (n_features,)
            The order in which to impute the features.
        

## IterativeImputer._get_abs_corr_mat {doc}
Get absolute correlation matrix between features.

        Parameters
        ----------
        X_filled : ndarray, shape (n_samples, n_features)
            Input data with the most recent imputations.

        tolerance : float, default=1e-6
            `abs_corr_mat` can have nans, which will be replaced
            with `tolerance`.

        Returns
        -------
        abs_corr_mat : ndarray, shape (n_features, n_features)
            Absolute correlation matrix of `X` at the beginning of the
            current round. The diagonal has been zeroed out and each feature's
            absolute correlations with all others have been normalized to sum
            to 1.
        

## IterativeImputer._get_abs_corr_mat#with:np.errstate(invalid="ignore")/assign:abs_corr_mat {lead}
if a feature in the neighborhood has only a single value
(e.g., categorical feature), the std. dev. will be null and
np.corrcoef will raise a warning due to a division by zero

## IterativeImputer._get_abs_corr_mat#assign:abs_corr_mat[np.isnan(abs_corr_mat)] {lead}
np.corrcoef is not defined for features with zero std

## IterativeImputer._get_abs_corr_mat#call:np.clip {lead}
ensures exploration, i.e. at least some probability of sampling

## IterativeImputer._get_abs_corr_mat#call:np.fill_diagonal {lead}
features are not their own neighbors

## IterativeImputer._get_abs_corr_mat#assign:abs_corr_mat {lead}
needs to sum to 1 for np.random.choice sampling

## IterativeImputer._initial_imputation {doc}
Perform initial imputation for input `X`.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        in_fit : bool, default=False
            Whether function is called in :meth:`fit`.

        Returns
        -------
        Xt : ndarray of shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        X_filled : ndarray of shape (n_samples, n_features)
            Input data with the most recent imputations.

        mask_missing_values : ndarray of shape (n_samples, n_features)
            Input data's missing indicator matrix, where `n_samples` is the
            number of samples and `n_features` is the number of features,
            masked by non-missing features.

        X_missing_mask : ndarray, shape (n_samples, n_features)
            Input data's mask matrix indicating missing datapoints, where
            `n_samples` is the number of samples and `n_features` is the
            number of features.
        

## IterativeImputer._initial_imputation#if:not self.keep_empty_features/assign:Xt {lead}
drop empty features

## IterativeImputer._initial_imputation#if:not self.keep_empty_features/else/assign:mask_missing_values[:, valid_mask] {lead}
mark empty features as not missing and keep the original
imputation

## IterativeImputer._validate_limit {doc}
Validate the limits (min/max) of the feature values.

        Converts scalar min/max limits to vectors of shape `(n_features,)`.

        Parameters
        ----------
        limit: scalar or array-like
            The user-specified limit (i.e, min_value or max_value).
        limit_type: {'max', 'min'}
            Type of limit to validate.
        n_features: int
            Number of features in the dataset.

        Returns
        -------
        limit: ndarray, shape(n_features,)
            Array of limits, one for each feature.
        

## IterativeImputer.fit_transform {doc}
Fit the imputer on `X` and return the transformed `X`.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        Xt : array-like, shape (n_samples, n_features)
            The imputed input data.
        

## IterativeImputer.fit_transform#if:Xt.shape[1] == 1 {lead}
Edge case: a single feature. We return the initial ...

## IterativeImputer.fit_transform#assign:ordered_idx {lead}
order in which to impute
note this is probably too slow for large feature data (d > 100000)
and a better way would be good.
see: https://goo.gl/KyCNwj and subsequent comments

## IterativeImputer.transform {doc}
Impute all missing values in `X`.

        Note that this is stochastic, and that if `random_state` is not fixed,
        repeated calls, or permuted input, results will differ.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input data to complete.

        Returns
        -------
        Xt : array-like, shape (n_samples, n_features)
             The imputed input data.
        

## IterativeImputer.fit {doc}
Fit the imputer on `X` and return self.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Fitted estimator.
        

## IterativeImputer.get_feature_names_out {doc}
Get output feature names for transformation.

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
        
