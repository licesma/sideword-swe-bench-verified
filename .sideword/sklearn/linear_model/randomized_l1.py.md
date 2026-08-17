---
style: numpy
---

## <module> {doc}

Randomized Lasso/Logistic: feature selection based on Lasso and
sparse Logistic Regression


## <module>#import:warnings {lead}
Author: Gael Varoquaux, Alexandre Gramfort

License: BSD 3 clause

## _resample_model {lead}
\##############################################################################
Randomized linear model: feature selection

## _resample_model#assign:n_samples, n_features {lead}
We are generating 1 - weights, and not weights

## BaseRandomizedLinearModel {doc}
Base class to implement randomized linear models for feature selection

    This implements the strategy by Meinshausen and Buhlman:
    stability selection with randomized sampling, and random re-weighting of
    the penalty.
    

## BaseRandomizedLinearModel.fit {doc}
Fit the model using X, y as training data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training data.

        y : array-like, shape = [n_samples]
            Target values. Will be cast to X's dtype if necessary

        Returns
        -------
        self : object
               Returns an instance of self.
        

## BaseRandomizedLinearModel._make_estimator_and_params {doc}
Return the parameters passed to the estimator

## BaseRandomizedLinearModel._get_support_mask {doc}
Get the boolean mask indicating which features are selected.

        Returns
        -------
        support : boolean array of shape [# input features]
                  An element is True iff its corresponding feature is selected
                  for retention.
        

## _randomized_lasso {lead}
\##############################################################################
Randomized lasso: regression settings

## _randomized_lasso#assign:X~2 {lead}
Center X and y to avoid fit the intercept

## _randomized_lasso#if:len(alpha) > 1/if:len(alphas_) > 1 {trail}
np.min(alpha) < alpha_min

## RandomizedLasso._make_estimator_and_params#if:hasattr(precompute, '__array__') {lead}
A precomputed Gram array is useless, since _randomized_lasso
change X a each iteration

## _randomized_logistic {lead}
\##############################################################################
Randomized logistic: classification settings

## _randomized_logistic#for:this_C, this_scores in zip(C, scores.T)/assign:clf {lead}
XXX : would be great to do it with a warm_start ...

## RandomizedLogisticRegression._preprocess_data {doc}
Center the data in X but not in y

## _lasso_stability_path {lead}
\##############################################################################
Stability paths

## _lasso_stability_path {doc}
Inner loop of lasso_stability_path

## _lasso_stability_path#assign:alpha_min {trail}
set for early stopping in path

## _lasso_stability_path#assign:alphas~1 {lead}
Scale alpha by alpha_max

## _lasso_stability_path#assign:alphas~2 {lead}
Sort alphas in ascending order

## _lasso_stability_path#assign:mask {lead}
Get rid of the alphas that are too small

## _lasso_stability_path#assign:mask[0] {lead}
We also want to keep the first one: it should be close to the OLS
solution

## lasso_stability_path {doc}
Stability path based on randomized Lasso estimates

    Parameters
    ----------
    X : array-like, shape = [n_samples, n_features]
        training data.

    y : array-like, shape = [n_samples]
        target values.

    scaling : float, optional, default=0.5
        The alpha parameter in the stability selection article used to
        randomly scale the features. Should be between 0 and 1.

    random_state : int, RandomState instance or None, optional, default=None
        The generator used to randomize the design.  If int, random_state is
        the seed used by the random number generator; If RandomState instance,
        random_state is the random number generator; If None, the random number
        generator is the RandomState instance used by `np.random`.

    n_resampling : int, optional, default=200
        Number of randomized models.

    n_grid : int, optional, default=100
        Number of grid points. The path is linearly reinterpolated
        on a grid between 0 and 1 before computing the scores.

    sample_fraction : float, optional, default=0.75
        The fraction of samples to be used in each randomized design.
        Should be between 0 and 1. If 1, all samples are used.

    eps : float, optional
        Smallest value of alpha / alpha_max considered

    n_jobs : integer, optional
        Number of CPUs to use during the resampling. If '-1', use
        all the CPUs

    verbose : boolean or integer, optional
        Sets the verbosity amount

    Returns
    -------
    alphas_grid : array, shape ~ [n_grid]
        The grid points between 0 and 1: alpha/alpha_max

    scores_path : array, shape = [n_features, n_grid]
        The scores for each feature along the path.
    

## lasso_stability_path#assign:stride {lead}
Take approximately n_grid values
