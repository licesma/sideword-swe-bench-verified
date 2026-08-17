---
style: numpy
---

## IterativeImputer._impute_one_feature {doc}
Impute a single feature from the others provided.

        This function predicts the missing values of one of the features using
        the current estimates of all the other features. The ``estimator`` must
        support ``return_std=True`` in its ``predict`` method for this function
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
            Indices of the features to be used in imputing ``feat_idx``.

        estimator : object
            The estimator to use at this step of the round-robin imputation.
            If ``sample_posterior`` is True, the estimator must support
            ``return_std`` in its ``predict`` method.
            If None, it will be cloned from self._estimator.

        fit_mode : boolean, default=True
            Whether to fit and predict with the estimator or just predict.

        Returns
        -------
        X_filled : ndarray
            Input data with ``X_filled[missing_row_mask, feat_idx]`` updated.

        estimator : estimator with sklearn API
            The fitted estimator used to impute
            ``X_filled[missing_row_mask, feat_idx]``.
        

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

## IterativeImputer._impute_one_feature#if:self.sample_posterior/if:scipy.__version__ < LooseVersion('0.18')/assign:imputed_values[inrange_mask] {lead}
bug with vector-valued `a` in old scipy

## IterativeImputer._impute_one_feature#assign:X_filled[missing_row_mask, feat_idx] {lead}
update the feature

## IterativeImputer._get_neighbor_feat_idx {doc}
Get a list of other features to predict ``feat_idx``.

        If self.n_nearest_features is less than or equal to the total
        number of features, then use a probability proportional to the absolute
        correlation between ``feat_idx`` and each other feature to randomly
        choose a subsample of the other features (without replacement).

        Parameters
        ----------
        n_features : int
            Number of features in ``X``.

        feat_idx : int
            Index of the feature currently being imputed.

        abs_corr_mat : ndarray, shape (n_features, n_features)
            Absolute correlation matrix of ``X``. The diagonal has been zeroed
            out and each feature has been normalized to sum to 1. Can be None.

        Returns
        -------
        neighbor_feat_idx : array-like
            The features to use to impute ``feat_idx``.
        

## IterativeImputer._get_ordered_idx {doc}
Decide in what order we will update the features.

        As a homage to the MICE R package, we will have 4 main options of
        how to order the updates, and use a random order if anything else
        is specified.

        Also, this function skips features which have no missing values.

        Parameters
        ----------
        mask_missing_values : array-like, shape (n_samples, n_features)
            Input data's missing indicator matrix, where "n_samples" is the
            number of samples and "n_features" is the number of features.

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

        tolerance : float, optional (default=1e-6)
            ``abs_corr_mat`` can have nans, which will be replaced
            with ``tolerance``.

        Returns
        -------
        abs_corr_mat : ndarray, shape (n_features, n_features)
            Absolute correlation matrix of ``X`` at the beginning of the
            current round. The diagonal has been zeroed out and each feature's
            absolute correlations with all others have been normalized to sum
            to 1.
        

## IterativeImputer._get_abs_corr_mat#with:np.errstate(invalid='ignore')/assign:abs_corr_mat {lead}
if a feature in the neighboorhood has only a single value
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
Perform initial imputation for input X.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            Input data, where "n_samples" is the number of samples and
            "n_features" is the number of features.

        Returns
        -------
        Xt : ndarray, shape (n_samples, n_features)
            Input data, where "n_samples" is the number of samples and
            "n_features" is the number of features.

        X_filled : ndarray, shape (n_samples, n_features)
            Input data with the most recent imputations.

        mask_missing_values : ndarray, shape (n_samples, n_features)
            Input data's missing indicator matrix, where "n_samples" is the
            number of samples and "n_features" is the number of features.
        

## IterativeImputer.fit_transform {doc}
Fits the imputer on X and return the transformed X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Input data, where "n_samples" is the number of samples and
            "n_features" is the number of features.

        y : ignored.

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
Imputes all missing values in X.

        Note that this is stochastic, and that if random_state is not fixed,
        repeated calls, or permuted input, will yield different results.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            The input data to complete.

        Returns
        -------
        Xt : array-like, shape (n_samples, n_features)
             The imputed input data.
        

## IterativeImputer.fit {doc}
Fits the imputer on X and return self.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Input data, where "n_samples" is the number of samples and
            "n_features" is the number of features.

        y : ignored

        Returns
        -------
        self : object
            Returns self.
        
