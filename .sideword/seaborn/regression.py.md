---
style: numpy
---

## <module> {doc}
Plotting functions for linear models (broadly construed).

## _LinearPlotter {doc}
Base class for plotting relational data in tidy format.

    To get anything useful done you'll have to inherit from this, but setup
    code that can be abstracted out should be put here.

    

## _LinearPlotter.establish_variables {doc}
Extract variables from data or use directly.

## _LinearPlotter.establish_variables#assign:any_strings {lead}
Validate the inputs

## _LinearPlotter.establish_variables#for:var, val in kws.items() {lead}
Set the variables

## _LinearPlotter.dropna {doc}
Remove observations with missing data.

## _RegressionPlotter {doc}
Plotter for numeric independent variables with regression model.

    This does the computations and drawing for the `regplot` function, and
    is thus also used indirectly by `lmplot`.
    

## _RegressionPlotter.x_estimator {lead}
Set member attributes

## _RegressionPlotter.__init__#if:sum((order > 1, logistic, robust, lowess, logx)) > 1 {lead}
Validate the regression options:

## _RegressionPlotter.__init__#call:self.establish_variables {lead}
Extract the data vals from the arguments or passed dataframe

## _RegressionPlotter.__init__#if:dropna {lead}
Drop null observations

## _RegressionPlotter.__init__#if:self.x_partial is not None {lead}
Regress nuisance variables out of the data

## _RegressionPlotter.__init__#if:x_bins is not None {lead}
Possibly bin the predictor variable, which implies a point estimate

## _RegressionPlotter.__init__#if:len(self.x) <= 1 {lead}
Disable regression in case of singleton inputs

## _RegressionPlotter.__init__#if:self.fit_reg {lead}
Save the range of the x variable for the grid later

## _RegressionPlotter.scatter_data {doc}
Data where each observation is a point.

## _RegressionPlotter.estimate_data {doc}
Data with a point estimate and CI for each discrete x value.

## _RegressionPlotter.estimate_data#for:val in vals/assign:_y {lead}
Get the point estimate of the y variable

## _RegressionPlotter.estimate_data#for:val in vals/if:self.x_ci is None {lead}
Compute the confidence interval for this estimate

## _RegressionPlotter.fit_regression {doc}
Fit the regression model.

## _RegressionPlotter.fit_regression#if:grid is None {lead}
Create the grid for the regression

## _RegressionPlotter.fit_regression#if:self.order > 1 {lead}
Fit the regression

## _RegressionPlotter.fit_regression#if:ci is None {lead}
Compute the confidence interval at each grid point

## _RegressionPlotter.fit_fast {doc}
Low-level regression and prediction using linear algebra.

## _RegressionPlotter.fit_poly {doc}
Regression using numpy polyfit for higher-order trends.

## _RegressionPlotter.fit_statsmodels {doc}
More general regression function using statsmodels objects.

## _RegressionPlotter.fit_lowess {doc}
Fit a locally-weighted regression, which returns its own grid.

## _RegressionPlotter.fit_logx {doc}
Fit the model in log-space.

## _RegressionPlotter.bin_predictor {doc}
Discretize a predictor by assigning value to closest bin.

## _RegressionPlotter.regress_out {doc}
Regress b from a keeping a's original mean.

## _RegressionPlotter.plot {doc}
Draw the full plot.

## _RegressionPlotter.plot#if:self.scatter~1 {lead}
Insert the plot label into the correct set of keyword arguments

## _RegressionPlotter.plot#if:self.color is None {lead}
Use the current color cycle state as a default

## _RegressionPlotter.plot#assign:color {lead}
Ensure that color is hex to avoid matplotlib weirdness

## _RegressionPlotter.plot#call:scatter_kws.setdefault {lead}
Let color in keyword arguments override overall plot color

## _RegressionPlotter.plot#if:self.scatter~2 {lead}
Draw the constituent plots

## _RegressionPlotter.plot#if:hasattr(self.x, "name") {lead}
Label the axes

## _RegressionPlotter.scatterplot {doc}
Draw the data.

## _RegressionPlotter.scatterplot#assign:line_markers {lead}
Treat the line-based markers specially, explicitly setting larger
linewidth than is provided by the seaborn style defaults.
This would ideally be handled better in matplotlib (i.e., distinguish
between edgewidth for solid glyphs and linewidth for line glyphs
but this should do for now.

## _RegressionPlotter.scatterplot#if:self.x_estimator is None/else/assign:ci_kws {lead}
TODO abstraction

## _RegressionPlotter.lineplot {doc}
Draw the model.

## _RegressionPlotter.lineplot#assign:grid, yhat, err_bands {lead}
Fit the regression model

## _RegressionPlotter.lineplot#assign:fill_color {lead}
Get set default aesthetics

## _RegressionPlotter.lineplot#assign:line, {lead}
Draw the regression line and confidence interval

## _RegressionPlotter.lineplot#if:not self.truncate/assign:line.sticky_edges.x[:] {trail}
Prevent mpl from adding margin

## lmplot#assign:need_cols {lead}
Reduce the dataframe to only needed columns

## lmplot#assign:facets {lead}
Initialize the grid

## lmplot#if:facets.hue_names is None {lead}
Add the markers here as FacetGrid has figured out how many levels of the
hue variable are needed and we don't want to duplicate that process

## lmplot#assign:regplot_kws {lead}
Draw the regression plot on each facet

## lmplot#if:legend and (hue is not None) and (hue not in [col, row]) {lead}
Add a legend

## residplot {doc}
Plot the residuals of a linear regression.

    This function will regress y on x (possibly as a robust or polynomial
    regression) and then draw a scatterplot of the residuals. You can
    optionally fit a lowess smoother to the residual plot, which can
    help in determining if there is structure to the residuals.

    Parameters
    ----------
    data : DataFrame, optional
        DataFrame to use if `x` and `y` are column names.
    x : vector or string
        Data or column name in `data` for the predictor variable.
    y : vector or string
        Data or column name in `data` for the response variable.
    {x, y}_partial : vectors or string(s) , optional
        These variables are treated as confounding and are removed from
        the `x` or `y` variables before plotting.
    lowess : boolean, optional
        Fit a lowess smoother to the residual scatterplot.
    order : int, optional
        Order of the polynomial to fit when calculating the residuals.
    robust : boolean, optional
        Fit a robust linear regression when calculating the residuals.
    dropna : boolean, optional
        If True, ignore observations with missing data when fitting and
        plotting.
    label : string, optional
        Label that will be used in any plot legends.
    color : matplotlib color, optional
        Color to use for all elements of the plot.
    {scatter, line}_kws : dictionaries, optional
        Additional keyword arguments passed to scatter() and plot() for drawing
        the components of the plot.
    ax : matplotlib axis, optional
        Plot into this axis, otherwise grab the current axis or make a new
        one if not existing.

    Returns
    -------
    ax: matplotlib axes
        Axes with the regression plot.

    See Also
    --------
    regplot : Plot a simple linear regression model.
    jointplot : Draw a :func:`residplot` with univariate marginal distributions
                (when used with ``kind="resid"``).

    Examples
    --------

    .. include:: ../docstrings/residplot.rst

    

## residplot#assign:_, yhat, _ {lead}
Calculate the residual from a linear regression

## residplot#if:lowess {lead}
Set the regression option on the plotter

## residplot#call:ax.axhline {lead}
Plot a horizontal line at 0

## residplot#assign:scatter_kws {lead}
Draw the scatterplot
