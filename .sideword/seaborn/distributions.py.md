---
style: plain
---

## <module> {doc}
Plotting functions for visualizing distributions.

## <module>#import:._statistics {lead}
We have moved univariate histogram computation over to the new Hist class,
but still use the older Histogram for bivariate computation.

## _dist_params {lead}
==================================================================================== #
Module documentation
==================================================================================== #

## _DistributionPlotter {lead}
==================================================================================== #
Internal API
==================================================================================== #

## _DistributionPlotter.univariate {doc}
Return True if only x or y are used.

## _DistributionPlotter.univariate#return {lead}
TODO this could go down to core, but putting it here now.
We'd want to be conceptually clear that univariate only applies
to x/y and not to other semantics, which can exist.
We haven't settled on a good conceptual name for x/y.

## _DistributionPlotter.data_variable {doc}
Return the variable with data for univariate plots.

## _DistributionPlotter.data_variable#if:not self.univariate {lead}
TODO This could also be in core, but it should have a better name.

## _DistributionPlotter.has_xy_data {doc}
Return True at least one of x or y is defined.

## _DistributionPlotter.has_xy_data#return {lead}
TODO see above points about where this should go

## _DistributionPlotter._add_legend {doc}
Add artists that reflect semantic mappings and put then in a legend.

## _DistributionPlotter._add_legend#assign:handles {lead}
TODO note that this doesn't handle numeric mappings like the relational plots

## _DistributionPlotter._add_legend#for:level in self._hue_map.levels/if:"facecolor" in kws {lead}
color gets added to the kws to workaround an issue with barplot's color
cycle integration but it causes problems in this context where we are
setting artist properties directly, so pop it off here

## _DistributionPlotter._add_legend#if:isinstance(ax_obj, mpl.axes.Axes)/else {trail}
i.e. a FacetGrid. TODO make this better

## _DistributionPlotter._artist_kws {doc}
Handle differences between artists in filled/unfilled plots.

## _DistributionPlotter._artist_kws#if:fill/if:element == "bars"/assign:kws["color"] {lead}
Make bar() interface with property cycle correctly
https://github.com/matplotlib/matplotlib/issues/19385

## _DistributionPlotter._quantile_to_level {doc}
Return data levels corresponding to quantile cuts of mass.

## _DistributionPlotter._cmap_from_color {doc}
Return a sequential colormap given a color seed.

## _DistributionPlotter._cmap_from_color#assign:r, g, b, _ {lead}
Like so much else here, this is broadly useful, but keeping it
in this class to signify that I haven't thought overly hard about it...

## _DistributionPlotter._default_discrete {doc}
Find default values for discrete hist estimation based on variable type.

## _DistributionPlotter._resolve_multiple {doc}
Modify the density data structure to handle multiple densities.

## _DistributionPlotter._resolve_multiple#assign:baselines {lead}
Default baselines have all densities starting at 0

## _DistributionPlotter._resolve_multiple#if:"hue" not in self.variables {lead}
TODO we should have some central clearinghouse for checking if any
"grouping" (terminnology?) semantics have been assigned

## _DistributionPlotter._resolve_multiple#if:multiple in ("stack", "fill")/assign:curves {lead}
Setting stack or fill means that the curves share a
support grid / set of bin edges, so we can make a dataframe
Reverse the column order to plot from top to bottom

## _DistributionPlotter._resolve_multiple#if:multiple in ("stack", "fill")/assign:column_groups {lead}
Find column groups that are nested within col/row variables

## _DistributionPlotter._resolve_multiple#if:multiple in ("stack", "fill")/for:col_idxs in column_groups.values()/assign:curves[cols] {lead}
Take the cumulative sum to stack

## _DistributionPlotter._resolve_multiple#if:multiple in ("stack", "fill")/for:col_idxs in column_groups.values()/if:multiple == "fill" {lead}
Normalize by row sum to fill

## _DistributionPlotter._resolve_multiple#if:multiple in ("stack", "fill")/for:col_idxs in column_groups.values()/assign:baselines[cols] {lead}
Define where each segment starts

## _DistributionPlotter._resolve_multiple#if:multiple == "dodge"/assign:hue_levels {lead}
Account for the unique semantic (non-faceting) levels
This will require rethiniking if we add other semantics!

## _DistributionPlotter._compute_univariate_density {lead}
-------------------------------------------------------------------------------- #
Computation
-------------------------------------------------------------------------------- #

## _DistributionPlotter._compute_univariate_density#assign:estimator {lead}
Initialize the estimator object

## _DistributionPlotter._compute_univariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:observations {lead}
Extract the data points from this sub set and remove nulls

## _DistributionPlotter._compute_univariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:"weights" in self.variables {lead}
Extract the weights for this subset of observations

## _DistributionPlotter._compute_univariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:variance {lead}
Estimate the density of observations at this level

## _DistributionPlotter._compute_univariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/try/if:not singular/assign:density, support {lead}
Convoluted approach needed because numerical failures
can manifest in a few different ways.

## _DistributionPlotter._compute_univariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:common_norm {lead}
Apply a scaling factor so that the integral over all subsets is 1

## _DistributionPlotter._compute_univariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:key {lead}
Store the density for this level

## _DistributionPlotter.plot_univariate_histogram {lead}
-------------------------------------------------------------------------------- #
Plotting
-------------------------------------------------------------------------------- #

## _DistributionPlotter.plot_univariate_histogram#assign:kde_kws {lead}
-- Default keyword dicts

## _DistributionPlotter.plot_univariate_histogram#call:_check_argument~1 {lead}
--  Input checking

## _DistributionPlotter.plot_univariate_histogram#if:estimate_kws["stat"] == "count" {lead}
Simplify downstream code if we are not normalizing

## _DistributionPlotter.plot_univariate_histogram#assign:estimator {lead}
Now initialize the Histogram estimator

## _DistributionPlotter.plot_univariate_histogram#assign:all_data {lead}
Do pre-compute housekeeping related to multiple groups

## _DistributionPlotter.plot_univariate_histogram#if:kde~1 {lead}
Estimate the smoothed kernel densities, for use later

## _DistributionPlotter.plot_univariate_histogram#if:kde~1/call:kde_kws.setdefault {lead}
TODO alternatively, clip at min/max bins?

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True) {lead}
First pass through the data to compute the histograms

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:key {lead}
Prepare the relevant data

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:not (multiple_histograms and common_bins) {lead}
Do the histogram computation

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:self._log_scaled(self.data_variable) {lead}
Convert edges back to original units for plotting

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:kde and key in densities {lead}
Rescale the smoothed curve to match the histogram

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:edges~2 {lead}
Pack the histogram data and metadata together

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:common_norm {lead}
Apply scaling to normalize across groups

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:histograms[key] {lead}
Store the finalized histogram data for future plotting

## _DistributionPlotter.plot_univariate_histogram#assign:histograms, baselines {lead}
Modify the histogram and density data to resolve multiple groups

## _DistributionPlotter.plot_univariate_histogram#assign:sticky_stat {lead}
Set autoscaling-related meta

## _DistributionPlotter.plot_univariate_histogram#if:multiple == "fill"/assign:bin_vals {lead}
Filled plots should not have any margins

## _DistributionPlotter.plot_univariate_histogram#if:fill {lead~1}
--- Handle default visual attributes

## _DistributionPlotter.plot_univariate_histogram#if:fill {lead~2}
Note: default linewidth is determined after plotting

## _DistributionPlotter.plot_univariate_histogram#if:fill {lead~3}
Default alpha should depend on other parameters

## _DistributionPlotter.plot_univariate_histogram#if:fill/if:"hue" in self.variables and multiple == "layer" {lead}
Note: will need to account for other grouping semantics if added

## _DistributionPlotter.plot_univariate_histogram#assign:alpha/arg:"alpha" {trail}
TODO make parameter?

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True) {lead}
Go back through the dataset and draw the plots

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:"hue" in self.variables {lead}
Define the matplotlib attributes that depend on semantic mapping

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:element == "bars"/assign:plot_func {lead}
Use matplotlib bar plotting

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:element == "bars"/else/if:element == "step" {lead}
Use either fill_between or plot to draw hull of histogram

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:element == "bars"/else/if:element == "step"/if:self.data_variable == "x"/else/assign:step {trail}
fillbetweenx handles mapping internally

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:kde/try {lead}
Add in the density curves

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/assign:hist_metadata {lead~1}
Now we handle linewidth, which depends on the scaling of the plot

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/assign:hist_metadata {lead~2}
We will base everything on the minimum bin width

## _DistributionPlotter.plot_univariate_histogram#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:kde/if:sticky_y is not None {post}
Use .items for generality over dict or df

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/assign:default_linewidth {lead}
Set initial value

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:sub_vars, _ in self.iter_data() {lead}
Loop through subsets based only on facet variables

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:sub_vars, _ in self.iter_data()/call:ax.autoscale_view {lead}
Needed in some cases to get valid transforms.
Innocuous in other cases?

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:sub_vars, _ in self.iter_data()/assign:pts_x, pts_y {lead}
Convert binwidth from data coordinates to pixels

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:sub_vars, _ in self.iter_data()/assign:default_linewidth {lead}
The relative size of the lines depends on the appearance
This is a provisional value and may need more tweaking

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:bar in hist_artists {lead}
Set the attributes

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:bar in hist_artists/assign:max_linewidth {lead}
Don't let the lines get too thick

## _DistributionPlotter.plot_univariate_histogram#if:element == "bars" and "linewidth" not in plot_kws/for:bar in hist_artists/if:not fill~2 {lead}
If not filling, don't let lines disappear

## _DistributionPlotter.plot_univariate_histogram#assign:ax {lead~1}
--- Finalize the plot ----

## _DistributionPlotter.plot_univariate_histogram#assign:ax {lead~2}
Axis labels

## _DistributionPlotter.plot_univariate_histogram#if:"hue" in self.variables and legend {lead}
Legend for semantic variables

## _DistributionPlotter.plot_bivariate_histogram#assign:cbar_kws {lead}
Default keyword dicts

## _DistributionPlotter.plot_bivariate_histogram#assign:estimator {lead}
Now initialize the Histogram estimator

## _DistributionPlotter.plot_bivariate_histogram#if:set(self.variables) - {"x", "y"} {lead}
Do pre-compute housekeeping related to multiple groups

## _DistributionPlotter.plot_bivariate_histogram#assign:full_heights {lead}
-- Determine colormap threshold and norm based on the full data

## _DistributionPlotter.plot_bivariate_histogram#if:color is None {lead}
Get a default color
(We won't follow the color cycle here, as multiple plots are unlikely)

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True) {lead}
--- Loop over data (subsets) and draw the histograms

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:heights, (x_edges, y_edges) {lead}
Do the histogram computation

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:self._log_scaled("x") {lead}
Check for log scaling on the data axis

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:estimator.stat != "count" and common_norm {lead}
Apply scaling to normalize across groups

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:artist_kws {lead}
Define the specific kwargs for this artist

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:not common_color_norm and pmax is not None {lead}
Set the upper norm on the colormap

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:not common_color_norm and pthresh {lead}
Make cells at or below the threshold transparent

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:ax {lead}
Get the axes for this plot

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:x_grid {lead}
pcolormesh is going to turn the grid off, but we want to keep it
I'm not sure if there's a better way to get the grid state

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:thresh is not None~2 {lead}
pcolormesh sets sticky edges, but we only want them if not thresholding

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:cbar {lead}
Add an optional colorbar
Note, we want to improve this. When hue is used, it will stack
multiple colorbars with redundant ticks in an ugly way.
But it's going to take some work to have multiple colorbars that
share ticks nicely.

## _DistributionPlotter.plot_bivariate_histogram#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:x_grid {lead}
Reset the grid state

## _DistributionPlotter.plot_bivariate_histogram#assign:ax {lead}
--- Finalize the plot

## _DistributionPlotter.plot_bivariate_histogram#if:"hue" in self.variables and legend/assign:artist_kws {lead}
TODO if possible, I would like to move the contour
intensity information into the legend too and label the
iso proportions rather than the raw density values

## _DistributionPlotter.plot_univariate_density#if:fill is None {lead}
Handle conditional defaults

## _DistributionPlotter.plot_univariate_density#if:fill~1 {lead}
Preprocess the matplotlib keyword dictionaries

## _DistributionPlotter.plot_univariate_density#call:_check_argument {lead}
Input checking

## _DistributionPlotter.plot_univariate_density#assign:subsets {lead}
Always share the evaluation grid when stacking

## _DistributionPlotter.plot_univariate_density#assign:log_scale {lead}
Check if the data axis is log scaled

## _DistributionPlotter.plot_univariate_density#assign:densities {lead}
Do the computation

## _DistributionPlotter.plot_univariate_density#assign:densities, baselines {lead}
Adjust densities based on the `multiple` rule

## _DistributionPlotter.plot_univariate_density#assign:sticky_density {lead}
Control the interaction with autoscaling by defining sticky_edges
i.e. we don't want autoscale margins below the density curve

## _DistributionPlotter.plot_univariate_density#if:multiple == "fill"/assign:sticky_support {lead}
Filled plots should not have any margins

## _DistributionPlotter.plot_univariate_density#assign:alpha/arg:"alpha" {trail}
TODO make parameter?

## _DistributionPlotter.plot_univariate_density#for:sub_vars, _ in self.iter_data("hue", reverse=True) {lead}
Now iterate through the subsets and draw the densities
We go backwards so stacked densities read from top-to-bottom

## _DistributionPlotter.plot_univariate_density#for:sub_vars, _ in self.iter_data("hue", reverse=True)/assign:key {lead}
Extract the support grid and density curve for this level

## _DistributionPlotter.plot_univariate_density#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:"x" in self.variables {lead}
Either plot a curve with observation values on the x axis

## _DistributionPlotter.plot_univariate_density#for:sub_vars, _ in self.iter_data("hue", reverse=True)/if:"x" in self.variables/else {lead}
Or plot a curve with observation values on the y axis

## _DistributionPlotter.plot_univariate_density#assign:ax {lead}
--- Finalize the plot ----

## _DistributionPlotter.plot_bivariate_density#assign:densities, supports {lead}
Loop through the subsets and estimate the KDEs

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:observations~1 {lead}
Extract the data points from this sub set

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:"weights" in self.variables {lead}
Extract the weights for this subset of observations

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:singular {lead}
Estimate the density of observations at this level

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/try/except:np.linalg.LinAlgError/assign:singular {lead}
Testing for 0 variance doesn't catch all cases where scipy raises,
but we can also get a ValueError, so we need this convoluted approach

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/assign:xx, yy {lead}
Transform the support grid back to the original scale

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, sub_data in self.iter_data("hue", from_comp_data=True)/if:common_norm {lead}
Apply a scaling factor so that the integral over all subsets is 1

## _DistributionPlotter.plot_bivariate_density#if:thresh is None {lead}
Define a grid of iso-proportion levels

## _DistributionPlotter.plot_bivariate_density#if:common_norm {lead}
Transform from iso-proportions to iso-densities

## _DistributionPlotter.plot_bivariate_density#if:"hue" in self.variables {lead}
Define the coloring of the contours

## _DistributionPlotter.plot_bivariate_density#if:"hue" in self.variables/else/assign:coloring_given {lead}
Work out a default coloring of the contours

## _DistributionPlotter.plot_bivariate_density#if:"hue" in self.variables/else/assign:cmap {lead}
Use our internal colormap lookup

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, _ in self.iter_data("hue") {lead}
Loop through the subsets again and plot the data

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, _ in self.iter_data("hue")/if:fill {lead}
Choose the function to plot with
TODO could add a pcolormesh based option as well
Which would look something like element="raster"

## _DistributionPlotter.plot_bivariate_density#for:sub_vars, _ in self.iter_data("hue")/if:cbar {lead}
Add a color bar representing the contour heights
Note: this shows iso densities, not iso proportions
See more notes in histplot about how this could be improved

## _DistributionPlotter.plot_bivariate_density#assign:ax {lead}
--- Finalize the plot

## _DistributionPlotter.plot_bivariate_density#if:"hue" in self.variables and legend/assign:artist_kws {lead}
TODO if possible, I would like to move the contour
intensity information into the legend too and label the
iso proportions rather than the raw density values

## _DistributionPlotter.plot_univariate_ecdf#assign:drawstyles {lead}
Set the draw style to step the right way for the data variable

## _DistributionPlotter.plot_univariate_ecdf#for:sub_vars, sub_data in self.iter_data( "hue", reverse=True, from_comp_data=True, ) {lead}
Loop through the subsets, transform and plot the data

## _DistributionPlotter.plot_univariate_ecdf#for:sub_vars, sub_data in self.iter_data( "hue", reverse=True, from_comp_data=True, )/if:sub_data.empty {lead}
Compute the ECDF

## _DistributionPlotter.plot_univariate_ecdf#for:sub_vars, sub_data in self.iter_data( "hue", reverse=True, from_comp_data=True, )/assign:artist_kws {lead}
Assign attributes based on semantic mapping

## _DistributionPlotter.plot_univariate_ecdf#for:sub_vars, sub_data in self.iter_data( "hue", reverse=True, from_comp_data=True, )/if:self._log_scaled(self.data_variable) {lead}
Return the data variable to the linear domain
This needs an automatic solution; see GH2409

## _DistributionPlotter.plot_univariate_ecdf#for:sub_vars, sub_data in self.iter_data( "hue", reverse=True, from_comp_data=True, )/if:self.data_variable == "x" {lead}
Work out the orientation of the plot

## _DistributionPlotter.plot_univariate_ecdf#for:sub_vars, sub_data in self.iter_data( "hue", reverse=True, from_comp_data=True, )/assign:ax {lead}
Draw the line for this subset

## _DistributionPlotter.plot_univariate_ecdf#assign:ax {lead}
--- Finalize the plot ----

## _DistributionPlotter.plot_rug#for:sub_vars, sub_data, in self.iter_data(from_comp_data=True)/call:self._add_axis_labels {lead}
--- Finalize the plot

## _DistributionPlotter.plot_rug#for:sub_vars, sub_data, in self.iter_data(from_comp_data=True)/if:"hue" in self.variables and legend/assign:legend_artist {lead}
TODO ideally i'd like the legend artist to look like a rug

## _DistributionPlotter._plot_single_rug {doc}
Draw a rugplot along one axis of the plot.

## _DistributionPlotter._plot_single_rug#if:self._log_scaled(var) {lead}
Return data to linear domain
This needs an automatic solution; see GH2409

## _DistributionPlotter._plot_single_rug#if:"hue" in self.variables {lead}
We'll always add a single collection with varying colors

## _DistributionPlotter._plot_single_rug#if:var == "x" {lead}
Build the array of values for the LineCollection

## _DistributionPlotter._plot_single_rug#assign:line_segs {lead}
Draw the lines on the plot

## histplot {lead}
==================================================================================== #
External API
==================================================================================== #

## histplot#param:x {lead}
Vector variables

## histplot#param:stat {lead}
Histogram computation parameters

## histplot#param:fill {lead}
Histogram appearance parameters

## histplot#param:kde {lead}
Histogram smoothing with a kernel density estimate

## histplot#param:pmax {lead}
Bivariate histogram parameters

## histplot#param:color {lead}
Hue mapping parameters

## histplot#param:ax {lead}
Axes information

## histplot#param:kwargs {lead}
Other appearance keywords

## histplot#if:p.univariate~1 {trail}
Note, bivariate plots won't cycle

## histplot#if:discrete is None {lead}
Default to discrete bins for categorical variables

## kdeplot#if:"data2" in kwargs {lead~1}
--- Start with backwards compatability for versions < 0.11.0 ----------------

## kdeplot#if:"data2" in kwargs {lead~2}
Handle (past) deprecation of `data2`

## kdeplot#assign:vertical {lead}
Handle deprecation of `vertical`

## kdeplot#assign:bw {lead}
Handle deprecation of `bw`

## kdeplot#if:kwargs.pop("kernel", None) is not None {lead}
Handle deprecation of `kernel`

## kdeplot#assign:shade_lowest {lead}
Handle deprecation of shade_lowest

## kdeplot#assign:shade {lead}
Handle "soft" deprecation of shade `shade` is not really the right
terminology here, but unlike some of the other deprecated parameters it
is probably very commonly used and much hard to remove. This is therefore
going to be a longer process where, first, `fill` will be introduced and
be used throughout the documentation. In 0.12, when kwarg-only
enforcement hits, we can remove the shade/shade_lowest out of the
function signature all together and pull them out of the kwargs. Then we
can actually fire a FutureWarning, and eventually remove.

## kdeplot#assign:levels {lead}
Handle `n_levels`
This was never in the formal API but it was processed, and appeared in an
example. We can treat as an alias for `levels` now and deprecate later.

## kdeplot#assign:p {lead}
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - #

## kdeplot#assign:estimate_kws {lead}
Pack the kwargs for statistics.KDE

## ecdfplot#param:x {lead}
Vector variables

## ecdfplot#param:stat {lead}
Computation parameters

## ecdfplot#param:palette {lead}
Hue mapping parameters

## ecdfplot#param:ax {lead}
Axes information

## ecdfplot#param:kwargs {lead}
Other appearance keywords

## ecdfplot#if:ax is None {lead}
We could support other semantics (size, style) here fairly easily
But it would make distplot a bit more complicated.
It's always possible to add features like that later, so I am going to defer.
It will be even easier to wait until after there is a more general/abstract
way to go from semantic specs to artist attributes.

## ecdfplot#if:not p.univariate {lead}
We could add this one day, but it's of dubious value

## rugplot#assign:a {lead~1}
A note: I think it would make sense to add multiple= to rugplot and allow
rugs for different hue variables to be shifted orthogonal to the data axis
But is this stacking, or dodging?

## rugplot#assign:a {lead~2}
A note: if we want to add a style semantic to rugplot,
we could make an option that draws the rug using scatterplot

## rugplot#assign:a {lead~3}
A note, it would also be nice to offer some kind of histogram/density
rugplot, since alpha blending doesn't work great in the large n regime

## rugplot#assign:a {lead~4}
--- Start with backwards compatability for versions < 0.11.0 ----------------

## rugplot#assign:weights {lead}
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - #

## displot#param:x {lead}
Vector variables

## displot#param:rug {lead}
Other plot parameters

## displot#param:color {lead}
Hue-mapping parameters

## displot#param:col_wrap {lead}
Faceting parameters

## displot#if:"ax" in kwargs {lead~1}
--- Initialize the FacetGrid object

## displot#if:"ax" in kwargs {lead~2}
Check for attempt to plot onto specific axes and warn

## displot#for:var in ["row", "col"]/if:var in p.variables and p.variables[var] is None {lead}
Handle faceting variables that lack name information

## displot#assign:grid_data~1 {lead}
Adapt the plot_data dataframe for use with FacetGrid

## displot#if:kind == "kde" {lead}
Now attach the axes object to the plotter object

## displot#if:not p.has_xy_data {lead}
Check for a specification that lacks x/y data and return early

## displot#if:color is None and hue is None {post}
XXX else warn if hue is not None?

## displot#if:kind == "hist" {lead}
--- Draw the plots

## displot#if:kind == "hist"/assign:estimate_defaults {lead}
Extract the parameters that will go directly to Histogram

## displot#if:kind == "hist"/if:estimate_kws["discrete"] is None {lead}
Handle derivative defaults

## displot#if:kind == "hist"/elif:kind == "kde"/assign:estimate_defaults {lead}
Extract the parameters that will go directly to KDE

## displot#if:kind == "hist"/elif:kind == "ecdf"/assign:estimate_kws {lead}
Extract the parameters that will go directly to the estimator

## displot#if:rug {lead}
All plot kinds can include a rug

## displot#if:rug/if:rug_kws is None {lead}
TODO with expand_margins=True, each facet expands margins... annoying!

## displot#call:g.set_axis_labels {lead}
Call FacetGrid annotation methods
Note that the legend is currently set inside the plotting method

## _freedman_diaconis_bins {lead}
=========================================================================== #
DEPRECATED FUNCTIONS LIVE BELOW HERE
=========================================================================== #

## _freedman_diaconis_bins {doc}
Calculate number of hist bins using Freedman-Diaconis rule.

## _freedman_diaconis_bins#assign:a {lead}
From https://stats.stackexchange.com/questions/798/

## _freedman_diaconis_bins#if:h == 0 {lead}
fall back to sqrt(a) bins if iqr is 0

## distplot {doc}

    DEPRECATED

    This function has been deprecated and will be removed in seaborn v0.14.0.
    It has been replaced by :func:`histplot` and :func:`displot`, two functions
    with a modern API and many more capabilities.

    For a guide to updating, please see this notebook:

    https://gist.github.com/mwaskom/de44147ed2974457ad6372750bbe5751

    

## distplot#assign:label_ax {lead}
Intelligently label the support axis

## distplot#if:x is not None {lead}
Support new-style API

## distplot#assign:a~1 {lead}
Make a a 1-d float array

## distplot#assign:a~2 {lead}
Drop null values from array

## distplot#assign:norm_hist {lead}
Decide if the hist is normed

## distplot#assign:hist_kws {lead}
Handle dictionary defaults

## distplot#if:color is None {lead}
Get the color from the current color cycle

## distplot#if:label is not None {lead}
Plug the label into the right kwarg dictionary
