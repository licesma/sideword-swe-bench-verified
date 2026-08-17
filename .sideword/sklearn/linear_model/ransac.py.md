---
style: numpy
---

## <module>#import:numpy {lead}
Author: Johannes Schönberger

License: BSD 3 clause

## _dynamic_max_trials {doc}
Determine number trials such that at least one outlier-free subset is
    sampled for the given inlier/outlier ratio.

    Parameters
    ----------
    n_inliers : int
        Number of inliers in the data.

    n_samples : int
        Total number of samples in the data.

    min_samples : int
        Minimum number of samples chosen randomly from original data.

    probability : float
        Probability (confidence) that one outlier-free sample is generated.

    Returns
    -------
    trials : int
        Number of trials.

    

## RANSACRegressor {doc}
RANSAC (RANdom SAmple Consensus) algorithm.

    RANSAC is an iterative algorithm for the robust estimation of parameters
    from a subset of inliers from the complete data set. More information can
    be found in the general documentation of linear models.

    A detailed description of the algorithm can be found in the documentation
    of the ``linear_model`` sub-package.

    Read more in the :ref:`User Guide <ransac_regression>`.

    Parameters
    ----------
    base_estimator : object, optional
        Base estimator object which implements the following methods:

         * `fit(X, y)`: Fit model to given training data and target values.
         * `score(X, y)`: Returns the mean accuracy on the given test data,
           which is used for the stop criterion defined by `stop_score`.
           Additionally, the score is used to decide which of two equally
           large consensus sets is chosen as the better one.

        If `base_estimator` is None, then
        ``base_estimator=sklearn.linear_model.LinearRegression()`` is used for
        target values of dtype float.

        Note that the current implementation only supports regression
        estimators.

    min_samples : int (>= 1) or float ([0, 1]), optional
        Minimum number of samples chosen randomly from original data. Treated
        as an absolute number of samples for `min_samples >= 1`, treated as a
        relative number `ceil(min_samples * X.shape[0]`) for
        `min_samples < 1`. This is typically chosen as the minimal number of
        samples necessary to estimate the given `base_estimator`. By default a
        ``sklearn.linear_model.LinearRegression()`` estimator is assumed and
        `min_samples` is chosen as ``X.shape[1] + 1``.

    residual_threshold : float, optional
        Maximum residual for a data sample to be classified as an inlier.
        By default the threshold is chosen as the MAD (median absolute
        deviation) of the target values `y`.

    is_data_valid : callable, optional
        This function is called with the randomly selected data before the
        model is fitted to it: `is_data_valid(X, y)`. If its return value is
        False the current randomly chosen sub-sample is skipped.

    is_model_valid : callable, optional
        This function is called with the estimated model and the randomly
        selected data: `is_model_valid(model, X, y)`. If its return value is
        False the current randomly chosen sub-sample is skipped.
        Rejecting samples with this function is computationally costlier than
        with `is_data_valid`. `is_model_valid` should therefore only be used if
        the estimated model is needed for making the rejection decision.

    max_trials : int, optional
        Maximum number of iterations for random sample selection.

    max_skips : int, optional
        Maximum number of iterations that can be skipped due to finding zero
        inliers or invalid data defined by ``is_data_valid`` or invalid models
        defined by ``is_model_valid``.

        .. versionadded:: 0.19

    stop_n_inliers : int, optional
        Stop iteration if at least this number of inliers are found.

    stop_score : float, optional
        Stop iteration if score is greater equal than this threshold.

    stop_probability : float in range [0, 1], optional
        RANSAC iteration stops if at least one outlier-free set of the training
        data is sampled in RANSAC. This requires to generate at least N
        samples (iterations)::

            N >= log(1 - probability) / log(1 - e**m)

        where the probability (confidence) is typically set to high value such
        as 0.99 (the default) and e is the current fraction of inliers w.r.t.
        the total number of samples.

    residual_metric : callable, optional
        Metric to reduce the dimensionality of the residuals to 1 for
        multi-dimensional target values ``y.shape[1] > 1``. By default the sum
        of absolute differences is used::

            lambda dy: np.sum(np.abs(dy), axis=1)

        .. deprecated:: 0.18
           ``residual_metric`` is deprecated from 0.18 and will be removed in
           0.20. Use ``loss`` instead.

    loss : string, callable, optional, default "absolute_loss"
        String inputs, "absolute_loss" and "squared_loss" are supported which
        find the absolute loss and squared loss per sample
        respectively.

        If ``loss`` is a callable, then it should be a function that takes
        two arrays as inputs, the true and predicted value and returns a 1-D
        array with the i-th value of the array corresponding to the loss
        on ``X[i]``.

        If the loss on a sample is greater than the ``residual_threshold``,
        then this sample is classified as an outlier.

    random_state : int, RandomState instance or None, optional, default None
        The generator used to initialize the centers.  If int, random_state is
        the seed used by the random number generator; If RandomState instance,
        random_state is the random number generator; If None, the random number
        generator is the RandomState instance used by `np.random`.

    Attributes
    ----------
    estimator_ : object
        Best fitted model (copy of the `base_estimator` object).

    n_trials_ : int
        Number of random selection trials until one of the stop criteria is
        met. It is always ``<= max_trials``.

    inlier_mask_ : bool array of shape [n_samples]
        Boolean mask of inliers classified as ``True``.

    n_skips_no_inliers_ : int
        Number of iterations skipped due to finding zero inliers.

        .. versionadded:: 0.19

    n_skips_invalid_data_ : int
        Number of iterations skipped due to invalid data defined by
        ``is_data_valid``.

        .. versionadded:: 0.19

    n_skips_invalid_model_ : int
        Number of iterations skipped due to an invalid model defined by
        ``is_model_valid``.

        .. versionadded:: 0.19

    References
    ----------
    .. [1] https://en.wikipedia.org/wiki/RANSAC
    .. [2] https://www.sri.com/sites/default/files/publications/ransac-publication.pdf
    .. [3] http://www.bmva.org/bmvc/2009/Papers/Paper355/Paper355.pdf
    

## RANSACRegressor.fit {doc}
Fit estimator using RANSAC algorithm.

        Parameters
        ----------
        X : array-like or sparse matrix, shape [n_samples, n_features]
            Training data.

        y : array-like, shape = [n_samples] or [n_samples, n_targets]
            Target values.

        sample_weight : array-like, shape = [n_samples]
            Individual weights for each sample
            raises error if sample_weight is passed and base_estimator
            fit method does not support it.

        Raises
        ------
        ValueError
            If no valid consensus set could be found. This occurs if
            `is_data_valid` and `is_model_valid` return False for all
            `max_trials` randomly chosen sub-samples.

        

## RANSACRegressor.fit#if:self.min_samples is None/assign:min_samples {lead}
assume linear model by default

## RANSACRegressor.fit#if:self.residual_threshold is None/assign:residual_threshold {lead}
MAD (median absolute deviation)

## RANSACRegressor.fit#try {trail}
Not all estimator accept a random_state

## RANSACRegressor.fit#assign:n_samples {lead}
number of data samples

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:subset_idxs {lead}
choose random sample set

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:self.is_data_valid is not None and not self.is_data_valid(X_subset, y_subset) {lead}
check if random sample set is valid

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:sample_weight is None {lead}
fit model for current random sample set

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:self.is_model_valid is not None and not self.is_model_valid(base_estimator, X_subset, y_subset) {lead}
check if estimated model is valid

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:y_pred {lead}
residuals of all data for current random sample model

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:self.residual_metric is not None {lead}
XXX: Deprecation: Remove this if block in 0.20

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:inlier_mask_subset {lead}
classify data into inliers and outliers

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:n_inliers_subset < n_inliers_best {lead}
less inliers -> skip current random sample

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:inlier_idxs_subset {lead}
extract inlier data set

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:score_subset {lead}
score of inlier data set

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:n_inliers_subset == n_inliers_best and score_subset < score_best {lead}
same number of inliers but worse score -> skip current random
sample

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:n_inliers_best {lead}
save current random sample as best sample

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:n_inliers_best >= self.stop_n_inliers or score_best >= self.stop_score {lead}
break if sufficient number of inliers or score is reached

## RANSACRegressor.fit#if:inlier_mask_best is None {lead}
if none of the iterations met the required criteria

## RANSACRegressor.fit#call:base_estimator.fit {lead}
estimate final model using all inliers

## RANSACRegressor.predict {doc}
Predict using the estimated model.

        This is a wrapper for `estimator_.predict(X)`.

        Parameters
        ----------
        X : numpy array of shape [n_samples, n_features]

        Returns
        -------
        y : array, shape = [n_samples] or [n_samples, n_targets]
            Returns predicted values.
        

## RANSACRegressor.score {doc}
Returns the score of the prediction.

        This is a wrapper for `estimator_.score(X, y)`.

        Parameters
        ----------
        X : numpy array or sparse matrix of shape [n_samples, n_features]
            Training data.

        y : array, shape = [n_samples] or [n_samples, n_targets]
            Target values.

        Returns
        -------
        z : float
            Score of the prediction.
        
