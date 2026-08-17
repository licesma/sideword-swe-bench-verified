---
style: numpy
---

## <module> {lead}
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

    

## RANSACRegressor.fit {doc}
Fit estimator using RANSAC algorithm.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Individual weights for each sample
            raises error if sample_weight is passed and estimator
            fit method does not support it.

            .. versionadded:: 0.18

        Returns
        -------
        self : object
            Fitted `RANSACRegressor` estimator.

        Raises
        ------
        ValueError
            If no valid consensus set could be found. This occurs if
            `is_data_valid` and `is_model_valid` return False for all
            `max_trials` randomly chosen sub-samples.
        

## RANSACRegressor.fit#assign:check_X_params {lead}
Need to validate separately here. We can't pass multi_output=True
because that would allow y to be csr. Delay expensive finiteness
check to the estimator's own input validation.

## RANSACRegressor.fit#if:self.residual_threshold is None/assign:residual_threshold {lead}
MAD (median absolute deviation)

## RANSACRegressor.fit#try {trail}
Not all estimator accept a random_state

## RANSACRegressor.fit#assign:n_samples {lead}
number of data samples

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:subset_idxs {lead}
choose random sample set

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:self.is_data_valid is not None and not self.is_data_valid( X_subset, y_subset ) {lead}
check if random sample set is valid

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:sample_weight is None {lead}
fit model for current random sample set

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/if:self.is_model_valid is not None and not self.is_model_valid( estimator, X_subset, y_subset ) {lead}
check if estimated model is valid

## RANSACRegressor.fit#while:self.n_trials_ < max_trials/assign:y_pred {lead}
residuals of all data for current random sample model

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

## RANSACRegressor.fit#if:sample_weight is None {lead}
estimate final model using all inliers

## RANSACRegressor.predict {doc}
Predict using the estimated model.

        This is a wrapper for `estimator_.predict(X)`.

        Parameters
        ----------
        X : {array-like or sparse matrix} of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        y : array, shape = [n_samples] or [n_samples, n_targets]
            Returns predicted values.
        

## RANSACRegressor.score {doc}
Return the score of the prediction.

        This is a wrapper for `estimator_.score(X, y)`.

        Parameters
        ----------
        X : (array-like or sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        Returns
        -------
        z : float
            Score of the prediction.
        
