---
style: numpy
---

## <module> {doc}
Partial dependence plots for regression and classification models.

## <module>#import:collections.abc {lead}
Authors: Peter Prettenhofer
         Trevor Stephens
         Nicolas Hug
License: BSD 3 clause

## _grid_from_X {doc}
Generate a grid of points based on the percentiles of X.

    The grid is a cartesian product between the columns of ``values``. The
    ith column of ``values`` consists in ``grid_resolution`` equally-spaced
    points between the percentiles of the jth column of X.

    If ``grid_resolution`` is bigger than the number of unique values in the
    j-th column of X or if the feature is a categorical feature (by inspecting
    `is_categorical`) , then those unique values will be used instead.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_target_features)
        The data.

    percentiles : tuple of float
        The percentiles which are used to construct the extreme values of
        the grid. Must be in [0, 1].

    is_categorical : list of bool
        For each feature, tells whether it is categorical or not. If a feature
        is categorical, then the values used will be the unique ones
        (i.e. categories) instead of the percentiles.

    grid_resolution : int
        The number of equally spaced points to be placed on the grid for each
        feature.

    Returns
    -------
    grid : ndarray of shape (n_points, n_target_features)
        A value for each feature at each point in the grid. ``n_points`` is
        always ``<= grid_resolution ** X.shape[1]``.

    values : list of 1d ndarrays
        The values with which the grid has been created. The size of each
        array ``values[j]`` is either ``grid_resolution``, or the number of
        unique values in ``X[:, j]``, whichever is smaller.
    

## _grid_from_X#for:feature, is_cat in enumerate(is_categorical)/if:is_cat or uniques.shape[0] < grid_resolution/assign:axis {lead}
Use the unique values either because:
- feature has low resolution use unique values
- feature is categorical

## _grid_from_X#for:feature, is_cat in enumerate(is_categorical)/if:is_cat or uniques.shape[0] < grid_resolution/else/assign:emp_percentiles {lead}
create axis based on percentiles and grid resolution

## _partial_dependence_recursion#if:averaged_predictions.ndim == 1/assign:averaged_predictions {lead}
reshape to (1, n_points) for consistency with
_partial_dependence_brute

## _partial_dependence_brute#if:is_regressor(est) {lead}
define the prediction_method (predict, predict_proba, decision_function).

## _partial_dependence_brute#if:is_regressor(est)/else/if:response_method == "auto"/assign:prediction_method {lead}
try predict_proba, then decision_function if it doesn't exist

## _partial_dependence_brute#for:new_values in grid/try/assign:pred {lead}
Note: predictions is of shape
(n_points,) for non-multioutput regressors
(n_points, n_tasks) for multioutput regressors
(n_points, 1) for the regressors in cross_decomposition (I think)
(n_points, 2) for binary classification
(n_points, n_classes) for multiclass classification

## _partial_dependence_brute#for:new_values in grid/try/call:averaged_predictions.append {lead}
average over samples

## _partial_dependence_brute#assign:predictions~2 {lead}
reshape to (n_targets, n_instances, n_points) where n_targets is:
- 1 for non-multioutput regression and binary classification (shape is
  already correct in those cases)
- n_tasks for multi-output regression
- n_classes for multiclass classification.

## _partial_dependence_brute#if:is_regressor(est) and predictions.ndim == 2/assign:predictions {lead}
non-multioutput regression, shape is (n_instances, n_points,)

## _partial_dependence_brute#if:is_regressor(est) and predictions.ndim == 2/elif:is_classifier(est) and predictions.shape[0] == 2/assign:predictions~1 {lead}
Binary classification, shape is (2, n_instances, n_points).
we output the effect of **positive** class

## _partial_dependence_brute#assign:averaged_predictions~2 {lead}
reshape averaged_predictions to (n_targets, n_points) where n_targets is:
- 1 for non-multioutput regression and binary classification (shape is
  already correct in those cases)
- n_tasks for multi-output regression
- n_classes for multiclass classification.

## _partial_dependence_brute#if:is_regressor(est) and averaged_predictions.ndim == 1/assign:averaged_predictions {lead}
non-multioutput regression, shape is (n_points,)

## _partial_dependence_brute#if:is_regressor(est) and averaged_predictions.ndim == 1/elif:is_classifier(est) and averaged_predictions.shape[0] == 2/assign:averaged_predictions~1 {lead}
Binary classification, shape is (2, n_points).
we output the effect of **positive** class

## partial_dependence#if:not (hasattr(X, "__array__") or sparse.issparse(X)) {lead}
Use check_array only on lists and other non-array-likes / sparse. Do not
convert DataFrame into a NumPy array.

## partial_dependence#if:_determine_key_type(features, accept_slice=False) == "int"/if:np.any(np.less(features, 0)) {lead}
_get_column_indices() supports negative indexing. Here, we limit
the indexing to be positive. The upper bound will be checked
by _get_column_indices()

## partial_dependence#if:categorical_features is None/else/if:categorical_features.dtype.kind == "b"/if:categorical_features.size != n_features {lead}
categorical features provided as a list of boolean

## partial_dependence#if:categorical_features is None/else/if:categorical_features.dtype.kind == "b"/elif:categorical_features.dtype.kind in ("i", "O", "U")/assign:categorical_features_idx {lead}
categorical features provided as a list of indices or feature names

## partial_dependence#if:method == "brute"/assign:predictions {lead}
reshape predictions to
(n_outputs, n_instances, n_values_feature_0, n_values_feature_1, ...)

## partial_dependence#assign:averaged_predictions {lead}
reshape averaged_predictions to
(n_outputs, n_values_feature_0, n_values_feature_1, ...)

## partial_dependence#if:kind == "average"/else {trail}
kind='both'
