---
style: numpy
---

## <module> {doc}
Partial dependence plots for regression and classification models.

## <module>#import:itertools~1 {lead}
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
    jth column of X, then those unique values will be used instead.

    Parameters
    ----------
    X : ndarray, shape (n_samples, n_target_features)
        The data
    percentiles : tuple of floats
        The percentiles which are used to construct the extreme values of
        the grid. Must be in [0, 1].
    grid_resolution : int
        The number of equally spaced points to be placed on the grid for each
        feature.

    Returns
    -------
    grid : ndarray, shape (n_points, n_target_features)
        A value for each feature at each point in the grid. ``n_points`` is
        always ``<= grid_resolution ** X.shape[1]``.
    values : list of 1d ndarrays
        The values with which the grid has been created. The size of each
        array ``values[j]`` is either ``grid_resolution``, or the number of
        unique values in ``X[:, j]``, whichever is smaller.
    

## _grid_from_X#for:feature in range(X.shape[1])/if:uniques.shape[0] < grid_resolution/assign:axis {lead}
feature has low resolution use unique vals

## _grid_from_X#for:feature in range(X.shape[1])/if:uniques.shape[0] < grid_resolution/else/assign:emp_percentiles {lead}
create axis based on percentiles and grid resolution

## _partial_dependence_brute#if:is_regressor(est) {lead}
define the prediction_method (predict, predict_proba, decision_function).

## _partial_dependence_brute#if:is_regressor(est)/else/if:response_method == 'auto'/assign:prediction_method {lead}
try predict_proba, then decision_function if it doesn't exist

## _partial_dependence_brute#for:new_values in grid/call:averaged_predictions.append {lead~1}
Note: predictions is of shape
(n_points,) for non-multioutput regressors
(n_points, n_tasks) for multioutput regressors
(n_points, 1) for the regressors in cross_decomposition (I think)
(n_points, 2)  for binary classifaction
(n_points, n_classes) for multiclass classification

## _partial_dependence_brute#for:new_values in grid/call:averaged_predictions.append {lead~2}
average over samples

## _partial_dependence_brute#assign:averaged_predictions~2 {lead}
reshape to (n_targets, n_points) where n_targets is:
- 1 for non-multioutput regression and binary classification (shape is
  already correct in those cases)
- n_tasks for multi-output regression
- n_classes for multiclass classification.

## _partial_dependence_brute#if:is_regressor(est) and averaged_predictions.ndim == 1/assign:averaged_predictions {lead}
non-multioutput regression, shape is (n_points,)

## _partial_dependence_brute#if:is_regressor(est) and averaged_predictions.ndim == 1/elif:is_classifier(est) and averaged_predictions.shape[0] == 2/assign:averaged_predictions~1 {lead}
Binary classification, shape is (2, n_points).
we output the effect of **positive** class

## partial_dependence#assign:averaged_predictions {lead}
reshape averaged_predictions to
(n_outputs, n_values_feature_0, n_values_feature_1, ...)

## plot_partial_dependence#if:hasattr(estimator, 'classes_') and np.size(estimator.classes_) > 2 {lead}
set target_idx for multi-class estimators

## plot_partial_dependence#if:hasattr(estimator, 'classes_') and np.size(estimator.classes_) > 2/else/assign:target_idx {lead}
regression and binary classification

## plot_partial_dependence#if:feature_names is None {lead}
convert feature_names to list

## plot_partial_dependence#if:feature_names is None/assign:feature_names {lead}
if feature_names is None, use feature indices as name

## plot_partial_dependence#assign:tmp_features {lead}
convert features into a seq of int tuples

## plot_partial_dependence#assign:pd_results {lead}
compute averaged predictions

## plot_partial_dependence#assign:avg_preds, _ {lead}
For multioutput regression, we can only check the validity of target
now that we have the predictions.
Also note: as multiclass-multioutput classifiers are not supported,
multiclass and multioutput scenario are mutually exclusive. So there is
no risk of overwriting target_idx here.

## plot_partial_dependence#assign:avg_preds, _ {trail}
checking the first result is enough

## plot_partial_dependence#assign:pdp_lim {lead}
get global min and max average predictions of PD grouped by plot type

## PartialDependenceDisplay {doc}
Partial Dependence Plot (PDP) visualization.

    It is recommended to use
    :func:`~sklearn.inspection.plot_partial_dependence` to create a
    :class:`~sklearn.inspection.PartialDependenceDisplay`. All parameters are
    stored as attributes.

    Read more in
    :ref:`sphx_glr_auto_examples_plot_partial_dependence_visualization_api.py`
    and the :ref:`User Guide <visualizations>`.

        .. versionadded:: 0.22

    Parameters
    ----------
    pd_results : list of (ndarray, ndarray)
        Results of :func:`~sklearn.inspection.partial_dependence` for
        ``features``. Each tuple corresponds to a (averaged_predictions, grid).

    features : list of (int,) or list of (int, int)
        Indices of features for a given plot. A tuple of one integer will plot
        a partial dependence curve of one feature. A tuple of two integers will
        plot a two-way partial dependence curve as a contour plot.

    feature_names : list of str
        Feature names corrsponding to the indicies in ``features``.

    target_idx : int
        - In a multiclass setting, specifies the class for which the PDPs
          should be computed. Note that for binary classification, the
          positive class (index 1) is always used.
        - In a multioutput setting, specifies the task for which the PDPs
          should be computed.
        Ignored in binary classification or classical regression settings.

    pdp_lim : dict
        Global min and max average predictions, such that all plots will have
        the same scale and y limits. `pdp_lim[1]` is the global min and max for
        single partial dependence curves. `pdp_lim[2]` is the global min and
        max for two-way partial dependence curves.

    deciles : dict
        Deciles for feature indices in ``features``.

    Attributes
    ----------
    bounding_ax_ : matplotlib Axes or None
        If `ax` is an axes or None, the `bounding_ax_` is the axes where the
        grid of partial dependence plots are drawn. If `ax` is a list of axes
        or a numpy array of axes, `bounding_ax_` is None.

    axes_ : ndarray of matplotlib Axes
        If `ax` is an axes or None, `axes_[i, j]` is the axes on the i-th row
        and j-th column. If `ax` is a list of axes, `axes_[i]` is the i-th item
        in `ax`. Elements that are None corresponds to a nonexisting axes in
        that position.

    lines_ : ndarray of matplotlib Artists
        If `ax` is an axes or None, `line_[i, j]` is the partial dependence
        curve on the i-th row and j-th column. If `ax` is a list of axes,
        `lines_[i]` is the partial dependence curve corresponding to the i-th
        item in `ax`. Elements that are None corresponds to a nonexisting axes
        or an axes that does not include a line plot.

    contours_ : ndarray of matplotlib Artists
        If `ax` is an axes or None, `contours_[i, j]` is the partial dependence
        plot on the i-th row and j-th column. If `ax` is a list of axes,
        `contours_[i]` is the partial dependence plot corresponding to the i-th
        item in `ax`. Elements that are None corresponds to a nonexisting axes
        or an axes that does not include a contour plot.

    figure_ : matplotlib Figure
        Figure containing partial dependence plots.

    

## PartialDependenceDisplay.plot {doc}
Plot partial dependence plots.

        Parameters
        ----------
        ax : Matplotlib axes or array-like of Matplotlib axes, default=None
            - If a single axis is passed in, it is treated as a bounding axes
                and a grid of partial depedendence plots will be drawn within
                these bounds. The `n_cols` parameter controls the number of
                columns in the grid.
            - If an array-like of axes are passed in, the partial dependence
                plots will be drawn directly into these axes.
            - If `None`, a figure and a bounding axes is created and treated
                as the single axes case.

        n_cols : int, default=3
            The maximum number of columns in the grid plot. Only active when
            `ax` is a single axes or `None`.

        line_kw : dict, default=None
            Dict with keywords passed to the `matplotlib.pyplot.plot` call.
            For one-way partial dependence plots.

        contour_kw : dict, default=None
            Dict with keywords passed to the `matplotlib.pyplot.contourf`
            call for two-way partial dependence plots.

        Returns
        -------
        display: :class:`~sklearn.inspection.PartialDependenceDisplay`
        

## PartialDependenceDisplay.plot#if:isinstance(ax, plt.Axes)/if:not ax.get_visible() {lead}
If ax has visible==False, it has most likely been set to False
by a previous call to plot.

## PartialDependenceDisplay.plot#if:isinstance(ax, plt.Axes)/else {trail}
array-like

## PartialDependenceDisplay.plot#if:2 in self.pdp_lim {lead}
create contour levels for two-way plots

## PartialDependenceDisplay.plot#for:i, axi, fx, (avg_preds, values) in zip(count(), self.axes_.ravel(), self.features, self.pd_results)/if:len(values) == 1~1/else/assign:XX, YY {lead}
contour plot

## PartialDependenceDisplay.plot#for:i, axi, fx, (avg_preds, values) in zip(count(), self.axes_.ravel(), self.features, self.pd_results)/if:len(values) == 1~2/else/assign:trans {lead}
contour plot

## PartialDependenceDisplay.plot#for:i, axi, fx, (avg_preds, values) in zip(count(), self.axes_.ravel(), self.features, self.pd_results)/if:len(values) == 1~2/else/call:axi.set_ylabel {lead}
hline erases xlim
