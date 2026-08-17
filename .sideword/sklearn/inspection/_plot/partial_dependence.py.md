---
style: numpy
---

## PartialDependenceDisplay.from_estimator#if:hasattr(estimator, "classes_") and np.size(estimator.classes_) > 2 {lead}
set target_idx for multi-class estimators

## PartialDependenceDisplay.from_estimator#if:hasattr(estimator, "classes_") and np.size(estimator.classes_) > 2/else/assign:target_idx {lead}
regression and binary classification

## PartialDependenceDisplay.from_estimator#if:not (hasattr(X, "__array__") or sparse.issparse(X)) {lead}
Use check_array only on lists and other non-array-likes / sparse. Do not
convert DataFrame into a NumPy array.

## PartialDependenceDisplay.from_estimator#assign:kind_ {lead}
expand kind to always be a list of str

## PartialDependenceDisplay.from_estimator#assign:tmp_features, ice_for_two_way_pd {lead}
convert features into a seq of int tuples

## PartialDependenceDisplay.from_estimator#for:kind_plot, fxs in zip(kind_, features)/call:ice_for_two_way_pd.append {lead}
store the information if 2-way PD was requested with ICE to later
raise a ValueError with an exhaustive list of problematic
settings.

## PartialDependenceDisplay.from_estimator#if:any(ice_for_two_way_pd)/assign:kind_ {lead}
raise an error and be specific regarding the parameter values
when 1- and 2-way PD were requested

## PartialDependenceDisplay.from_estimator#if:categorical_features is None/else/assign:categorical_features {lead}
we need to create a boolean indicator of which features are
categorical from the categorical_features list.

## PartialDependenceDisplay.from_estimator#if:categorical_features is None/else/if:categorical_features.dtype.kind == "b"/if:categorical_features.size != n_features {lead}
categorical features provided as a list of boolean

## PartialDependenceDisplay.from_estimator#if:categorical_features is None/else/if:categorical_features.dtype.kind == "b"/elif:categorical_features.dtype.kind in ("i", "O", "U")/assign:categorical_features_idx {lead}
categorical features provided as a list of indices or feature names

## PartialDependenceDisplay.from_estimator#if:categorical_features is None/else/assign:categorical_features_targeted {lead}
collect the indices of the categorical features targeted by the partial
dependence computation

## PartialDependenceDisplay.from_estimator#if:ax is not None and not isinstance(ax, plt.Axes) {lead}
Early exit if the axes does not have the correct number of axes

## PartialDependenceDisplay.from_estimator#assign:pd_results {lead}
compute predictions and/or averaged predictions

## PartialDependenceDisplay.from_estimator#assign:pd_result {lead}
For multioutput regression, we can only check the validity of target
now that we have the predictions.
Also note: as multiclass-multioutput classifiers are not supported,
multiclass and multioutput scenario are mutually exclusive. So there is
no risk of overwriting target_idx here.

## PartialDependenceDisplay.from_estimator#assign:pd_result {trail}
checking the first result is enough

## PartialDependenceDisplay._get_sample_count {doc}
Compute the number of samples as an integer.

## PartialDependenceDisplay._plot_ice_lines {doc}
Plot the ICE lines.

        Parameters
        ----------
        preds : ndarray of shape \
                (n_instances, n_grid_points)
            The predictions computed for all points of `feature_values` for a
            given feature for all samples in `X`.
        feature_values : ndarray of shape (n_grid_points,)
            The feature values for which the predictions have been computed.
        n_ice_to_plot : int
            The number of ICE lines to plot.
        ax : Matplotlib axes
            The axis on which to plot the ICE lines.
        pd_plot_idx : int
            The sequential index of the plot. It will be unraveled to find the
            matching 2D position in the grid layout.
        n_total_lines_by_plot : int
            The total number of lines expected to be plot on the axis.
        individual_line_kw : dict
            Dict with keywords passed when plotting the ICE lines.
        

## PartialDependenceDisplay._plot_ice_lines#assign:ice_lines_idx {lead}
subsample ice

## PartialDependenceDisplay._plot_ice_lines#for:ice_idx, ice in enumerate(ice_lines_subsampled) {lead}
plot the subsampled ice

## PartialDependenceDisplay._plot_average_dependence {doc}
Plot the average partial dependence.

        Parameters
        ----------
        avg_preds : ndarray of shape (n_grid_points,)
            The average predictions for all points of `feature_values` for a
            given feature for all samples in `X`.
        feature_values : ndarray of shape (n_grid_points,)
            The feature values for which the predictions have been computed.
        ax : Matplotlib axes
            The axis on which to plot the average PD.
        pd_line_idx : int
            The sequential index of the plot. It will be unraveled to find the
            matching 2D position in the grid layout.
        line_kw : dict
            Dict with keywords passed when plotting the PD plot.
        categorical : bool
            Whether feature is categorical.
        bar_kw: dict
            Dict with keywords passed when plotting the PD bars (categorical).
        

## PartialDependenceDisplay._plot_one_way_partial_dependence {doc}
Plot 1-way partial dependence: ICE and PDP.

        Parameters
        ----------
        kind : str
            The kind of partial plot to draw.
        preds : ndarray of shape \
                (n_instances, n_grid_points) or None
            The predictions computed for all points of `feature_values` for a
            given feature for all samples in `X`.
        avg_preds : ndarray of shape (n_grid_points,)
            The average predictions for all points of `feature_values` for a
            given feature for all samples in `X`.
        feature_values : ndarray of shape (n_grid_points,)
            The feature values for which the predictions have been computed.
        feature_idx : int
            The index corresponding to the target feature.
        n_ice_lines : int
            The number of ICE lines to plot.
        ax : Matplotlib axes
            The axis on which to plot the ICE and PDP lines.
        n_cols : int or None
            The number of column in the axis.
        pd_plot_idx : int
            The sequential index of the plot. It will be unraveled to find the
            matching 2D position in the grid layout.
        n_lines : int
            The total number of lines expected to be plot on the axis.
        ice_lines_kw : dict
            Dict with keywords passed when plotting the ICE lines.
        pd_line_kw : dict
            Dict with keywords passed when plotting the PD plot.
        categorical : bool
            Whether feature is categorical.
        bar_kw: dict
            Dict with keywords passed when plotting the PD bars (categorical).
        pdp_lim : dict
            Global min and max average predictions, such that all plots will
            have the same scale and y limits. `pdp_lim[1]` is the global min
            and max for single partial dependence curves.
        

## PartialDependenceDisplay._plot_one_way_partial_dependence#if:kind in ("average", "both")/if:kind == "average" {lead}
the average is stored as the last line

## PartialDependenceDisplay._plot_one_way_partial_dependence#assign:vlines_idx {lead}
create the decile line for the vertical axis

## PartialDependenceDisplay._plot_one_way_partial_dependence#assign:min_val {lead}
reset ylim which was overwritten by vlines

## PartialDependenceDisplay._plot_one_way_partial_dependence#if:not ax.get_xlabel() {lead}
Set xlabel if it is not already set

## PartialDependenceDisplay._plot_two_way_partial_dependence {doc}
Plot 2-way partial dependence.

        Parameters
        ----------
        avg_preds : ndarray of shape \
                (n_instances, n_grid_points, n_grid_points)
            The average predictions for all points of `feature_values[0]` and
            `feature_values[1]` for some given features for all samples in `X`.
        feature_values : seq of 1d array
            A sequence of array of the feature values for which the predictions
            have been computed.
        feature_idx : tuple of int
            The indices of the target features
        ax : Matplotlib axes
            The axis on which to plot the ICE and PDP lines.
        pd_plot_idx : int
            The sequential index of the plot. It will be unraveled to find the
            matching 2D position in the grid layout.
        Z_level : ndarray of shape (8, 8)
            The Z-level used to encode the average predictions.
        contour_kw : dict
            Dict with keywords passed when plotting the contours.
        categorical : bool
            Whether features are categorical.
        heatmap_kw: dict
            Dict with keywords passed when plotting the PD heatmap
            (categorical).
        

## PartialDependenceDisplay._plot_two_way_partial_dependence#if:categorical/assign:thresh {lead}
print text with appropriate color depending on background

## PartialDependenceDisplay._plot_two_way_partial_dependence#if:categorical/else/assign:xlim, ylim {lead}
create the decile line for the vertical axis

## PartialDependenceDisplay._plot_two_way_partial_dependence#if:categorical/else/assign:hlines_idx {lead}
create the decile line for the horizontal axis

## PartialDependenceDisplay._plot_two_way_partial_dependence#if:categorical/else/call:ax.set_xlim {lead}
reset xlim and ylim since they are overwritten by hlines and
vlines

## PartialDependenceDisplay._plot_two_way_partial_dependence#if:categorical/else/if:not ax.get_xlabel() {lead}
set xlabel if it is not already set

## PartialDependenceDisplay.plot {doc}
Plot partial dependence plots.

        Parameters
        ----------
        ax : Matplotlib axes or array-like of Matplotlib axes, default=None
            - If a single axis is passed in, it is treated as a bounding axes
                and a grid of partial dependence plots will be drawn within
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

        ice_lines_kw : dict, default=None
            Dictionary with keywords passed to the `matplotlib.pyplot.plot` call.
            For ICE lines in the one-way partial dependence plots.
            The key value pairs defined in `ice_lines_kw` takes priority over
            `line_kw`.

            .. versionadded:: 1.0

        pd_line_kw : dict, default=None
            Dictionary with keywords passed to the `matplotlib.pyplot.plot` call.
            For partial dependence in one-way partial dependence plots.
            The key value pairs defined in `pd_line_kw` takes priority over
            `line_kw`.

            .. versionadded:: 1.0

        contour_kw : dict, default=None
            Dict with keywords passed to the `matplotlib.pyplot.contourf`
            call for two-way partial dependence plots.

        bar_kw : dict, default=None
            Dict with keywords passed to the `matplotlib.pyplot.bar`
            call for one-way categorical partial dependence plots.

            .. versionadded:: 1.2

        heatmap_kw : dict, default=None
            Dict with keywords passed to the `matplotlib.pyplot.imshow`
            call for two-way categorical partial dependence plots.

            .. versionadded:: 1.2

        pdp_lim : dict, default=None
            Global min and max average predictions, such that all plots will have the
            same scale and y limits. `pdp_lim[1]` is the global min and max for single
            partial dependence curves. `pdp_lim[2]` is the global min and max for
            two-way partial dependence curves. If `None` (default), the limit will be
            inferred from the global minimum and maximum of all predictions.

            .. versionadded:: 1.1

        centered : bool, default=False
            If `True`, the ICE and PD lines will start at the origin of the
            y-axis. By default, no centering is done.

            .. versionadded:: 1.1

        Returns
        -------
        display : :class:`~sklearn.inspection.PartialDependenceDisplay`
            Returns a :class:`~sklearn.inspection.PartialDependenceDisplay`
            object that contains the partial dependence plots.
        

## PartialDependenceDisplay.plot#if:self.pdp_lim != "deprecated" {lead}
FIXME: remove in 1.3

## PartialDependenceDisplay.plot#if:not centered {lead}
Center results before plotting

## PartialDependenceDisplay.plot#if:pdp_lim is None/assign:pdp_lim {lead}
get global min and max average predictions of PD grouped by plot type

## PartialDependenceDisplay.plot#if:pdp_lim is None/for:kind_plot, pdp in zip(kind, pd_results_)/assign:span {lead}
expand the limits to account so that the plotted lines do not touch
the edges of the plot

## PartialDependenceDisplay.plot#if:all(is_average_plot)/assign:n_ice_lines {lead}
only average plots are requested

## PartialDependenceDisplay.plot#if:all(is_average_plot)/else/assign:ice_plot_idx {lead}
we need to determine the number of ICE samples computed

## PartialDependenceDisplay.plot#if:all(is_average_plot)/else/if:any([kind_plot == "both" for kind_plot in kind])/assign:n_lines {trail}
account for the average line

## PartialDependenceDisplay.plot#if:isinstance(ax, plt.Axes)/if:not ax.axison {lead}
If ax was set off, it has most likely been set to off
by a previous call to plot.

## PartialDependenceDisplay.plot#if:isinstance(ax, plt.Axes)/else {trail}
array-like

## PartialDependenceDisplay.plot#if:2 in pdp_lim {lead}
create contour levels for two-way plots

## PartialDependenceDisplay.plot#for:pd_plot_idx, (axi, feature_idx, cat, pd_result, kind_plot) in enumerate( zip( self.axes_.ravel(), self.features, is_categorical, pd_results_, kind, ) )/if:kind_plot == "individual"/else {trail}
kind_plot == 'both'

## PartialDependenceDisplay.plot#for:pd_plot_idx, (axi, feature_idx, cat, pd_result, kind_plot) in enumerate( zip( self.axes_.ravel(), self.features, is_categorical, pd_results_, kind, ) )/if:len(feature_values) == 1/assign:default_line_kws {lead}
define the line-style for the current plot

## PartialDependenceDisplay.plot#for:pd_plot_idx, (axi, feature_idx, cat, pd_result, kind_plot) in enumerate( zip( self.axes_.ravel(), self.features, is_categorical, pd_results_, kind, ) )/if:len(feature_values) == 1/if:kind_plot == "individual"/elif:kind_plot == "both"/assign:default_ice_lines_kws {lead}
by default, we need to distinguish the average line from
the individual lines via color and line style
