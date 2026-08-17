---
style: plain
---

## _CategoricalPlotterNew {lead}
Subclassing _RelationalPlotter for the legend machinery,
but probably should move that more centrally

## _CategoricalPlotterNew.flat_structure {lead}
flat_structure = {"x": "@values", "y": "@values"}

## _CategoricalPlotterNew.__init__#if:self.input_format == "wide" and orient == "h" {lead~1}
This method takes care of some bookkeeping that is necessary because the
original categorical plots (prior to the 2021 refactor) had some rules that
don't fit exactly into the logic of _core. It may be wise to have a second
round of refactoring that moves the logic deeper, but this will keep things
relatively sensible for now.

## _CategoricalPlotterNew.__init__#if:self.input_format == "wide" and orient == "h" {lead~2}
For wide data, orient determines assignment to x/y differently from the
wide_structure rules in _core. If we do decide to make orient part of the
_core variable assignment, we'll want to figure out how to express that.

## _CategoricalPlotterNew.orient {lead}
The concept of an "orientation" is important to the original categorical
plots, but there's no provision for it in _core, so we need to do it here.
Note that it could be useful for the other functions in at least two ways
(orienting a univariate distribution plot from long-form data and selecting
the aggregation axis in lineplot), so we may want to eventually refactor it.

## _CategoricalPlotterNew.__init__#if:not self.has_xy_data {lead}
Short-circuit in the case of an empty plot

## _CategoricalPlotterNew.__init__#if:self.cat_axis not in self.variables {lead}
Categorical plots can be "univariate" in which case they get an anonymous
category label on the opposite axis. Note: this duplicates code in the core
scale_categorical function. We need to do it here because of the next line.

## _CategoricalPlotterNew.__init__#assign:cat_levels {lead}
Categorical variables have discrete levels that we need to track

## _CategoricalPlotterNew._hue_backcompat {doc}
Implement backwards compatibility for hue parametrization.

        Note: the force_hue parameter is used so that functions can be shown to
        pass existing tests during refactoring and then tested for new behavior.
        It can be removed after completion of the work.

        

## _CategoricalPlotterNew._hue_backcompat#assign:default_behavior {lead}
The original categorical functions applied a palette to the categorical axis
by default. We want to require an explicit hue mapping, to be more consistent
with how things work elsewhere now. I don't think there's any good way to
do this gently -- because it's triggered by the default value of hue=None,
users would always get a warning, unless we introduce some sentinel "default"
argument for this change. That's possible, but asking users to set `hue=None`
on every call is annoying.
We are keeping the logic for implementing the old behavior in with the current
system so that (a) we can punt on that decision and (b) we can ensure that
refactored code passes old tests.

## _CategoricalPlotterNew._hue_backcompat#if:force_hue and "hue" not in self.variables and default_behavior/if:isinstance(palette, dict) {lead}
Because we convert the categorical axis variable to string,
we need to update a dictionary palette too

## _CategoricalPlotterNew._hue_backcompat#if:"hue" in self.variables and palette is None and color is not None {lead}
Previously, categorical plots had a trick where color= could seed the palette.
Because that's an explicit parameterization, we are going to give it one
release cycle with a warning before removing.

## _CategoricalPlotterNew._palette_without_hue_backcompat {doc}
Provide one cycle where palette= implies hue= when not provided

## _CategoricalPlotterNew._get_gray {doc}
Get a grayscale value that looks good with color.

## _CategoricalPlotterNew._adjust_cat_axis {doc}
Set ticks and limits for a categorical variable.

## _CategoricalPlotterNew._adjust_cat_axis#if:self.var_types[axis] != "categorical" {lead}
Note: in theory, this could happen in _attach for all categorical axes
But two reasons not to do that:
- If it happens before plotting, autoscaling messes up the plot limits
- It would change existing plots from other seaborn functions

## _CategoricalPlotterNew._adjust_cat_axis#if:self.plot_data[axis].empty {lead}
If both x/y data are empty, the correct way to set up the plot is
somewhat undefined; because we don't add null category data to the plot in
this case we don't *have* a categorical axis (yet), so best to just bail.

## _CategoricalPlotterNew._adjust_cat_axis#assign:n {lead}
We can infer the total number of categories (including those from previous
plots that are not part of the plot we are currently making) from the number
of ticks, which matplotlib sets up while doing unit conversion. This feels
slightly risky, as if we are relying on something that may be a matplotlib
implementation detail. But I cannot think of a better way to keep track of
the state from previous categorical calls (see GH2516 for context)

## _CategoricalPlotterNew._adjust_cat_axis#if:axis == "x"/else/call:ax.set_ylim {lead}
Note limits that correspond to previously-inverted y axis

## _CategoricalPlotterNew._native_width {doc}
Return unit of width separating categories on native numeric scale.

## _CategoricalPlotterNew._nested_offsets {doc}
Return offsets for each hue level for dodged plots.

## _CategoricalPlotterNew.plot_strips {lead}
Note that the plotting methods here aim (in most cases) to produce the
exact same artists as the original (pre 0.12) version of the code, so
there is some weirdness that might not otherwise be clean or make sense in
this context, such as adding empty artists for combinations of variables
with no observations

## _CategoricalPlotterNew.plot_strips#for:sub_vars, sub_data in self.iter_data(iter_vars, from_comp_data=True, allow_empty=True)/if:edgecolor == "gray" {trail}
XXX TODO change to "auto"

## _CategoricalPlotterNew.plot_strips#if:self.legend == "auto" {lead}
Finalize the axes details

## _CategoricalPlotterNew.plot_swarms#for:sub_vars, sub_data in self.iter_data(iter_vars, from_comp_data=True, allow_empty=True)/if:edgecolor == "gray" {trail}
XXX TODO change to "auto"

## _CategoricalPlotterNew.plot_swarms.draw#assign:fixed_scale {lead}
This prevents us from undoing the nice categorical axis limits
set in _adjust_cat_axis, because that method currently leave
the autoscale flag in its original setting. It may be better
to disable autoscaling there to avoid needing to do this.

## _CategoricalPlotterNew.plot_swarms#if:self.legend == "auto" {lead}
Finalize the axes details

## _CategoricalPlotter.establish_variables {doc}
Convert input specification into a common representation.

## _CategoricalPlotter.establish_variables#if:x is None and y is None {lead}
Option 1:
We are plotting a wide-form dataset
-----------------------------------

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:hue is not None {lead}
Do a sanity check on the inputs

## _CategoricalPlotter.establish_variables#if:x is None and y is None/assign:plot_hues {lead}
No hue grouping with wide inputs

## _CategoricalPlotter.establish_variables#if:x is None and y is None/assign:plot_units {lead}
No statistical units with wide inputs

## _CategoricalPlotter.establish_variables#if:x is None and y is None/assign:value_label {lead}
We also won't get a axes labels here

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame) {lead}
Option 1a:
The input data is a Pandas DataFrame
------------------------------------

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/if:order is None {lead}
Order the data correctly

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/if:order is None/for:col in data {lead}
Reduce to just numeric columns

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/assign:iter_data {lead}
Convert to a list of arrays, the common representation

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else {lead}
Option 1b:
The input data is an array or list
----------------------------------

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/if:order is not None {lead}
We can't reorder the data

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/if:hasattr(data, "shape") {lead}
The input data is an array

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/if:hasattr(data, "shape")/elif:data is None {lead}
Check if `data` is None to let us bail out here (for testing)

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/if:hasattr(data, "shape")/elif:np.isscalar(data[0]) {lead}
The input data is a flat list

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/if:hasattr(data, "shape")/else {lead}
The input data is a nested list
This will catch some things that might fail later
but exhaustive checks are hard

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/assign:plot_data {lead}
Convert to a list of arrays, the common representation

## _CategoricalPlotter.establish_variables#if:x is None and y is None/if:isinstance(data, pd.DataFrame)/else/assign:group_names {lead}
The group names will just be numeric indices

## _CategoricalPlotter.establish_variables#if:x is None and y is None/assign:orient {lead}
Figure out the plotting orientation

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else {lead}
Option 2:
We are plotting a long-form dataset
-----------------------------------

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:data is not None {lead}
See if we need to get variables from `data`

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/for:var in [x, y, hue, units] {lead}
Validate the inputs

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/assign:orient {lead}
Figure out the plotting orientation

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None {lead}
Option 2a:
We are plotting a single set of data
------------------------------------

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/assign:vals {lead}
Determine where the data are

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/assign:plot_data {lead}
Put them into the common representation

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/if:hasattr(vals, "name") {lead}
Get a label for the value axis

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/assign:groups {lead}
This plot will not have group labels or hue nesting

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else {lead}
Option 2b:
We are grouping the data values by another variable
---------------------------------------------------

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/if:orient == "v" {lead}
Determine which role each variable will play

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/assign:group_label {lead}
Get the categorical axis label

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/assign:group_names {lead}
Get the order on the categorical axis

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/assign:plot_data, value_label {lead}
Group the numeric data

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/if:hue is None {lead}
Now handle the hue levels for nested ordering

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/if:hue is None/else/assign:hue_names {lead}
Get the order of the hue levels

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/if:hue is None/else/assign:plot_hues, hue_title {lead}
Group the hue data

## _CategoricalPlotter.establish_variables#if:x is None and y is None/else/if:x is None or y is None/else/if:units is None {lead}
Now handle the units for nested observations

## _CategoricalPlotter.orient {lead}
Assign object attributes
------------------------

## _CategoricalPlotter._group_longform {doc}
Group a long-form variable by another with correct order.

## _CategoricalPlotter._group_longform#if:not isinstance(vals, pd.Series) {lead}
Ensure that the groupby will work

## _CategoricalPlotter._group_longform#assign:grouped_vals {lead}
Group the val data

## _CategoricalPlotter._group_longform#assign:label {lead}
Get the vals axis label

## _CategoricalPlotter.establish_colors {doc}
Get a list of colors for the main component of the plots.

## _CategoricalPlotter.establish_colors#if:color is None and palette is None {lead}
Determine the main colors

## _CategoricalPlotter.establish_colors#if:color is None and palette is None/assign:current_palette {lead}
Determine whether the current palette will have enough values
If not, we'll default to the husl palette so each is distinct

## _CategoricalPlotter.establish_colors#if:color is None and palette is None/elif:palette is None/if:self.hue_names is None {lead}
When passing a specific color, the interpretation depends
on whether there is a hue variable or not.
If so, we will make a blend palette so that the different
levels have some amount of variation.

## _CategoricalPlotter.establish_colors#if:color is None and palette is None/else/if:isinstance(palette, dict) {lead}
Let `palette` be a dict mapping level to color

## _CategoricalPlotter.establish_colors#if:saturation < 1 {lead}
Desaturate a bit because these are patches

## _CategoricalPlotter.establish_colors#assign:rgb_colors {lead}
Convert the colors to a common representations

## _CategoricalPlotter.establish_colors#assign:light_vals {lead}
Determine the gray color to use for the lines framing the plot

## _CategoricalPlotter.colors {lead}
Assign object attributes

## _CategoricalPlotter.hue_offsets {doc}
A list of center positions for plots when hue nesting is used.

## _CategoricalPlotter.nested_width {doc}
A float with the width of plot elements when hue nesting is used.

## _CategoricalPlotter.annotate_axes {doc}
Add descriptive labels to an Axes object.

## _CategoricalPlotter.add_legend_data {doc}
Add a dummy patch object so we can get legend data.

## _BoxPlotter.draw_boxplot {doc}
Use matplotlib to draw a boxplot on an Axes.

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:group_data.size == 0 {lead}
Handle case where there is data at this level

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:box_data {lead}
Draw a single box or a set of boxes
with a single level of grouping

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:box_data.size == 0 {lead}
Handle case where there is no non-null data

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/assign:offsets {lead}
Draw nested groups of boxes

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:not i {lead}
Add a legend for this hue level

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:group_data.size == 0 {lead}
Handle case where there is data at this level

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:box_data.size == 0 {lead}
Handle case where there is no non-null data

## _BoxPlotter.draw_boxplot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/call:self.restyle_boxplot/arg:artist_dict {post}
Add legend data, but just for one set of boxes

## _BoxPlotter.restyle_boxplot {doc}
Take a drawn matplotlib boxplot and make it look nice.

## _BoxPlotter.plot {doc}
Make the plot.

## _ViolinPlotter.estimate_densities {doc}
Find the support and density for all of the data.

## _ViolinPlotter.estimate_densities#if:self.hue_names is None {lead}
Initialize data structures to keep track of plotting data

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None {lead}
Option 1: we have a single level of grouping
--------------------------------------------

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:kde_data {lead}
Strip missing datapoints

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:kde_data.size == 0 {lead}
Handle special case of no data at this level

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:kde_data.size == 0/elif:np.unique(kde_data).size == 1 {lead}
Handle special case of a single unique datapoint

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:kde, bw_used {lead}
Fit the KDE and get the used bandwidth size

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:support_i {lead}
Determine the support grid and get the density over it

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/call:support.append {lead}
Update the data structures with these results

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else {lead}
Option 2: we have nested grouping by a hue variable
---------------------------------------------------

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:not group_data.size {lead}
Handle special case of no data at this category level

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:hue_mask {lead}
Select out the observations for this hue level

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:kde_data {lead}
Strip missing datapoints

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:kde_data.size == 0 {lead}
Handle special case of no data at this level

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:kde_data.size == 0/elif:np.unique(kde_data).size == 1 {lead}
Handle special case of a single unique datapoint

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:kde, bw_used {lead}
Fit the KDE and get the used bandwidth size

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:support_ij {lead}
Determine the support grid and get the density over it

## _ViolinPlotter.estimate_densities#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/call:support[i].append {lead}
Update the data structures with these results

## _ViolinPlotter.estimate_densities#if:scale == "area" {lead}
Scale the height of the density curve.
For a violinplot the density is non-quantitative.
The objective here is to scale the curves relative to 1 so that
they can be multiplied by the width parameter during plotting.

## _ViolinPlotter.support {lead}
Set object attributes that will be used while plotting

## _ViolinPlotter.fit_kde {doc}
Estimate a KDE for a vector of data with flexible bandwidth.

## _ViolinPlotter.fit_kde#assign:bw_used~1 {lead}
Extract the numeric bandwidth from the KDE object

## _ViolinPlotter.fit_kde#assign:bw_used~2 {lead}
At this point, bw will be a numeric scale factor.
To get the actual bandwidth of the kernel, we multiple by the
unbiased standard deviation of the data, which we will use
elsewhere to compute the range of the support.

## _ViolinPlotter.kde_support {doc}
Define a grid of support for the violin.

## _ViolinPlotter.scale_area {doc}
Scale the relative area under the KDE curve.

        This essentially preserves the "standard" KDE scaling, but the
        resulting maximum density will be 1 so that the curve can be
        properly multiplied by the violin width.

        

## _ViolinPlotter.scale_width {doc}
Scale each density curve to the same height.

## _ViolinPlotter.scale_count {doc}
Scale each density curve by the number of observations.

## _ViolinPlotter.draw_violins {doc}
Draw the violins onto `ax`.

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None {lead}
Option 1: we have a single level of grouping
--------------------------------------------

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:support.size == 0 {lead}
Handle special case of no observations in this bin

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:support.size == 0/elif:support.size == 1 {lead}
Handle special case of a single observation

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:grid {lead}
Draw the violin for this group

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:self.inner is None {lead}
Draw the interior representation of the data

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:violin_data {lead}
Get a nan-free vector of datapoints

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:self.inner.startswith("box") {lead}
Draw box and whisker information

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:self.inner.startswith("box")/elif:self.inner.startswith("quart") {lead}
Draw quartile lines

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:self.inner.startswith("box")/elif:self.inner.startswith("stick") {lead}
Draw stick observations

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:self.inner.startswith("box")/elif:self.inner.startswith("point") {lead}
Draw point observations

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else {lead}
Option 2: we have nested grouping by a hue variable
---------------------------------------------------

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:not i {lead}
Add legend data, but just for one set of violins

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:support.size == 0 {lead}
Handle the special case where we have no observations

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:support.size == 0/elif:support.size == 1 {lead}
Handle the special case where we have one observation

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split {lead}
Option 2a: we are drawing a single split violin
-----------------------------------------------

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/if:self.inner is None {lead}
Draw the interior representation of the data

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/assign:hue_mask {lead}
Get a nan-free vector of datapoints

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/if:self.inner.startswith("quart") {lead}
Draw quartile lines

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/if:self.inner.startswith("quart")/elif:self.inner.startswith("stick") {lead}
Draw stick observations

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/if:j and any(self.plot_hues[0] == hue_level) {lead}
The box and point interior plots are drawn for
all data at the group level, so we just do that once

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/assign:violin_data~2 {lead}
Get the whole vector for this group level

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/if:self.inner.startswith("box") {lead}
Draw box and whisker information

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/if:self.inner.startswith("box")/elif:self.inner.startswith("point") {lead}
Draw point observations

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else {lead}
Option 2b: we are drawing full nested violins
-----------------------------------------------

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else/if:self.inner is None {lead}
Draw the interior representation

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else/assign:hue_mask {lead}
Get a nan-free vector of datapoints

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else/if:self.inner.startswith("box") {lead}
Draw box and whisker information

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else/if:self.inner.startswith("box")/elif:self.inner.startswith("quart") {lead}
Draw quartile lines

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else/if:self.inner.startswith("box")/elif:self.inner.startswith("stick") {lead}
Draw stick observations

## _ViolinPlotter.draw_violins#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.split/else/if:self.inner.startswith("box")/elif:self.inner.startswith("point") {lead}
Draw point observations

## _ViolinPlotter.draw_single_observation {doc}
Draw a line to mark a single observation.

## _ViolinPlotter.draw_box_lines {doc}
Draw boxplot information at center of the density.

## _ViolinPlotter.draw_box_lines#assign:q25, q50, q75 {lead}
Compute the boxplot statistics

## _ViolinPlotter.draw_box_lines#if:self.orient == "v" {lead}
Draw a boxplot using lines and a point

## _ViolinPlotter.draw_quartiles {doc}
Draw the quartiles as lines at width of density.

## _ViolinPlotter.draw_points {doc}
Draw individual observations as points at middle of the violin.

## _ViolinPlotter.draw_stick_lines {doc}
Draw individual observations as sticks at width of density.

## _ViolinPlotter.draw_to_density {doc}
Draw a line orthogonal to the value axis at width of density.

## _ViolinPlotter.plot {doc}
Make the violin plot.

## _CategoricalStatPlotter.nested_width {doc}
A float with the width of plot elements when hue nesting is used.

## _CategoricalStatPlotter.estimate_statistic#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None {lead}
Option 1: we have a single layer of grouping
--------------------------------------------

## _CategoricalStatPlotter.estimate_statistic#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else {lead}
Option 2: we are grouping by a hue layer
----------------------------------------

## _CategoricalStatPlotter.statistic {lead}
Save the resulting values for plotting

## _BarPlotter.__init__ {doc}
Initialize the plotter.

## _BarPlotter.draw_bars {doc}
Draw the bars onto `ax`.

## _BarPlotter.draw_bars#assign:barfunc {lead}
Get the right matplotlib function depending on the orientation

## _BarPlotter.draw_bars#if:self.plot_hues is None/call:barfunc {lead}
Draw the bars

## _BarPlotter.draw_bars#if:self.plot_hues is None/assign:errcolors {lead}
Draw the confidence intervals

## _BarPlotter.draw_bars#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:offpos {lead}
Draw the bars

## _BarPlotter.draw_bars#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.confint.size {lead}
Draw the confidence intervals

## _BarPlotter.plot {doc}
Make the plot.

## _PointPlotter.__init__ {doc}
Initialize the plotter.

## _PointPlotter.__init__#if:hue is None and color is None and palette is None {lead}
Override the default palette for single-color plots

## _PointPlotter.__init__#if:hue is None and palette is not None {lead}
Don't join single-layer plots with different colors

## _PointPlotter.__init__#if:dodge is True and self.hue_names is not None {lead}
Use a good default for `dodge=True`

## _PointPlotter.__init__#if:isinstance(markers, str) {lead}
Make sure we have a marker for each hue level

## _PointPlotter.__init__#if:isinstance(linestyles, str) {lead}
Make sure we have a line style for each hue level

## _PointPlotter.dodge {lead}
Set the other plot components

## _PointPlotter.hue_offsets {doc}
Offsets relative to the center position for each hue level.

## _PointPlotter.draw_points {doc}
Draw the main data components of the plot.

## _PointPlotter.draw_points#assign:pointpos {lead}
Get the center positions on the categorical axis

## _PointPlotter.draw_points#assign:lw {lead}
Get the size of the plot elements

## _PointPlotter.draw_points#if:self.plot_hues is None/if:self.join {lead}
Draw lines joining each estimate point

## _PointPlotter.draw_points#if:self.plot_hues is None/call:self.draw_confints {lead}
Draw the confidence intervals

## _PointPlotter.draw_points#if:self.plot_hues is None/assign:marker {lead}
Draw the estimate points

## _PointPlotter.draw_points#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:statistic {lead}
Determine the values to plot for this level

## _PointPlotter.draw_points#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:offpos {lead}
Determine the position on the categorical and z axes

## _PointPlotter.draw_points#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.join {lead}
Draw lines joining each estimate point

## _PointPlotter.draw_points#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:self.confint.size {lead}
Draw the confidence intervals

## _PointPlotter.draw_points#if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/assign:n_points {lead}
Draw the estimate points

## _PointPlotter.plot {doc}
Make the plot.

## _LVPlotter._lv_box_ends {doc}
Get the number of data points and calculate `depth` of
        letter-value plot.

## _LVPlotter._lv_box_ends#with:pd.option_context('mode.use_inf_as_null', True) {lead}
Remove infinite values while handling a 'object' dtype
that can come from pd.Float64Dtype() input

## _LVPlotter._lv_box_ends#if:self.k_depth == 'full' {lead}
Select the depth, i.e. number of boxes to draw, based on the method

## _LVPlotter._lv_box_ends#if:self.k_depth == 'full'/assign:k {lead}
extend boxes to 100% of the data

## _LVPlotter._lv_box_ends#if:self.k_depth == 'full'/elif:self.k_depth == 'tukey'/assign:k {lead}
This results with 5-8 points in each tail

## _LVPlotter._lv_box_ends#if:self.k_depth == 'full'/else/assign:k/arg:self.k_depth {trail}
allow having k as input

## _LVPlotter._lv_box_ends#if:k < 1 {lead}
If the number happens to be less than 1, set k to 1

## _LVPlotter._lv_box_ends#assign:upper {lead}
Calculate the upper end for each of the k boxes

## _LVPlotter._lv_box_ends#assign:lower {lead}
Calculate the lower end for each of the k boxes

## _LVPlotter._lv_box_ends#assign:percentile_ends {lead}
Stitch the box ends together

## _LVPlotter._lv_outliers {doc}
Find the outliers based on the letter value depth.

## _LVPlotter._width_functions#assign:width_functions {lead}
Dictionary of functions for computing the width of the boxes

## _LVPlotter._lvplot#assign:box_kws {lead}
-- Default keyword dicts - based on
distributions.plot_univariate_histogram

## _LVPlotter._lvplot#assign:box_default_kws {lead}
Set the default kwargs for the boxes

## _LVPlotter._lvplot#assign:line_default_kws {lead}
Set the default kwargs for the lines denoting medians

## _LVPlotter._lvplot#assign:flier_default_kws {lead}
Set the default kwargs for the outliers scatterplot

## _LVPlotter._lvplot#if:len(box_data) == 1 {lead}
If we only have one data point, plot a line

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:box_ends, k {lead}
Get the number of data points and calculate "depth" of
letter-value plot

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:width {lead}
Anonymous functions for calculating the width and height
of the letter value boxes

## _LVPlotter._lvplot.height {lead}
Function to find height of boxes

## _LVPlotter._lvplot.vert_perc_box {lead}
Functions to construct the letter value boxes

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:w_area~1 {lead}
Scale the width of the boxes so the biggest starts at 1

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:y {lead}
Calculate the medians

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:outliers {lead}
Calculate the outliers and plot (only if showfliers == True)

## _LVPlotter._lvplot#if:len(box_data) == 1/else/call:ax.plot {lead}
Plot the medians

## _LVPlotter._lvplot#if:len(box_data) == 1/else/if:len(outliers) > 0 {lead}
Plot outliers (if any)

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:rgb~1 {lead}
Construct a color map from the input color

## _LVPlotter._lvplot#if:len(box_data) == 1/else/assign:rgb~2 {lead}
Make sure that the last boxes contain hue and are not pure white

## _LVPlotter._lvplot#if:len(box_data) == 1/else/call:box_kws.setdefault {lead}
Update box_kws with `cmap` if not defined in dict until now

## _LVPlotter._lvplot#if:len(box_data) == 1/else/call:collection.set_array {lead}
Set the color gradation, first box will have color=hex_color

## _LVPlotter._lvplot#if:len(box_data) == 1/else/call:ax.add_collection {lead}
Plot the boxes

## _LVPlotter.draw_letter_value_plot {doc}
Use matplotlib to draw a letter value plot on an Axes.

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:group_data.size == 0 {lead}
Handle case where there is data at this level

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/assign:box_data {lead}
Draw a single box or a set of boxes
with a single level of grouping

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/if:box_data.size == 0 {lead}
Handle case where there is no non-null data

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/assign:offsets {lead}
Draw nested groups of boxes

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:not i {lead}
Add a legend for this hue level

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:group_data.size == 0 {lead}
Handle case where there is data at this level

## _LVPlotter.draw_letter_value_plot#for:i, group_data in enumerate(self.plot_data)/if:self.plot_hues is None/else/for:j, hue_level in enumerate(self.hue_names)/if:box_data.size == 0 {lead}
Handle case where there is no non-null data

## _LVPlotter.draw_letter_value_plot#call:ax.autoscale_view {lead}
Autoscale the values axis to make sure all patches are visible

## _LVPlotter.plot {doc}
Make the plot.

## _categorical_docs#arg:categorical_narrative {lead}
Shared narrative docs

## _categorical_docs#arg:input_params {lead}
Shared function parameters

## _categorical_docs#arg:boxplot {lead}
Shared see also

## stripplot#call:kwargs.setdefault {lead}
XXX Copying possibly bad default decisions from original code for now

## stripplot#call:p._add_axis_labels {lead}
XXX this happens inside a plotting method in the distribution plots
but maybe it's better out here? Alternatively, we have an open issue
suggesting that _attach could add default axes labels, which seems smart.

## swarmplot#call:kwargs.setdefault {lead}
XXX Copying possibly bad default decisions from original code for now

## barplot#if:estimator is len {lead}
Be backwards compatible with len passed directly, which
does not work in Series.agg (maybe a pandas bug?)

## catplot#try {lead}
Determine the plotting function

## catplot#if:"ax" in kwargs {lead}
Check for attempt to plot onto specific axes and warn

## catplot#if:kind in refactored_kinds/for:var in ["row", "col"] {lead}
XXX Copying a fair amount from displot, which is not ideal

## catplot#if:kind in refactored_kinds/for:var in ["row", "col"]/if:var in p.variables and p.variables[var] is None {lead}
Handle faceting variables that lack name information

## catplot#if:kind in refactored_kinds/assign:data~1 {lead}
Adapt the plot_data dataframe for use with FacetGrid

## catplot#if:kind in refactored_kinds/assign:has_xy_data {lead}
Capture this here because scale_categorical is going to insert a (null)
x variable even if it is empty. It's not clear whether that needs to
happen or if disabling that is the cleaner solution.

## catplot#if:kind in refactored_kinds/if:hue is None and color is None {lead}
Set a default color
Otherwise each artist will be plotted separately and trip the color cycle

## catplot#if:kind in refactored_kinds/if:kind == "strip"/assign:jitter {lead}
TODO get these defaults programmatically?

## catplot#if:kind in refactored_kinds/if:kind == "strip"/assign:edgecolor/arg:"edgecolor" {trail}
XXX TODO default

## catplot#if:kind in refactored_kinds/if:kind == "strip"/call:plot_kws.setdefault~1 {lead}
XXX Copying possibly bad default decisions from original code for now

## catplot#if:kind in refactored_kinds/if:kind == "strip"/elif:kind == "swarm"/assign:dodge {lead}
TODO get these defaults programmatically?

## catplot#if:kind in refactored_kinds/if:kind == "strip"/elif:kind == "swarm"/assign:edgecolor/arg:"edgecolor" {trail}
XXX TODO default

## catplot#if:kind in refactored_kinds/if:kind == "strip"/elif:kind == "swarm"/call:plot_kws.setdefault~1 {lead}
XXX Copying possibly bad default decisions from original code for now

## catplot#if:kind in refactored_kinds/for:ax in g.axes.flat~1 {lead}
XXX best way to do this housekeeping?

## catplot#if:kind in refactored_kinds/for:ax in g.axes.flat~2 {lead}
XXX Hack to get the legend data in the right place

## catplot#if:native_scale is True {lead}
Don't allow usage of forthcoming functionality

## catplot#if:kind == "count"~1 {lead}
Alias the input variables to determine categorical order and palette
correctly in the case of a count plot

## catplot#assign:plotter_class {lead}
Determine the order for the whole dataset, which will be used in all
facets to ensure representation of all data in the final plot

## catplot#if:order is not None or (sharex and p.orient == "v") or (sharey and p.orient == "h")/assign:order {lead}
Sync categorical axis between facets to have the same categories

## catplot#call:p.establish_colors {lead}
Determine the palette to use
(FacetGrid will pass a value for ``color`` to the plotting function
so we need to define ``palette`` to get default behavior for the
categorical functions

## catplot#assign:facet_kws {lead}
Determine keyword arguments for the facets

## catplot#assign:plot_kws {lead}
Determine keyword arguments for the plotting function

## catplot#assign:g {lead}
Initialize the facets

## catplot#call:g.map_dataframe {lead}
Draw the plot onto the facets

## catplot#if:kind == "count"~2 {lead}
Special case axis labels for a count type plot

## Beeswarm {doc}
Modifies a scatterplot artist to show a beeswarm plot.

## Beeswarm.orient {lead}
XXX should we keep the orient parameterization or specify the swarm axis?

## Beeswarm.__call__ {doc}
Swarm `points`, a PathCollection, around the `center` position.

## Beeswarm.__call__#param:self {post}
Convert from point size (area) to diameter

## Beeswarm.__call__#assign:orig_xy_data {lead}
Get the original positions of the points

## Beeswarm.__call__#assign:cat_idx {lead}
Reset the categorical positions to the center line

## Beeswarm.__call__#assign:orig_x_data, orig_y_data {lead}
Transform the data coordinates to point coordinates.
We'll figure out the swarm positions in the latter
and then convert back to data coordinates and replot

## Beeswarm.__call__#if:self.orient == "h"~1 {lead}
Order the variables so that x is the categorical axis

## Beeswarm.__call__#assign:sizes {lead}
Add a column with each point's radius

## Beeswarm.__call__#assign:sorter {lead}
Sort along the value axis to facilitate the beeswarm

## Beeswarm.__call__#assign:new_xyr {lead}
Adjust points along the categorical axis to prevent overlaps

## Beeswarm.__call__#if:self.orient == "h"~2 {lead}
Transform the point coordinates back to data coordinates

## Beeswarm.__call__#if:self.orient == "h"~3 {lead}
Add gutters

## Beeswarm.__call__#if:self.orient == "h"~4 {lead}
Reposition the points so they do not overlap

## Beeswarm.beeswarm {doc}
Adjust x position of points to avoid overlaps.

## Beeswarm.beeswarm#assign:midline {lead}
In this method, `x` is always the categorical axis
Center of the swarm, in point coordinates

## Beeswarm.beeswarm#assign:swarm {lead}
Start the swarm with the first point

## Beeswarm.beeswarm#for:xyr_i in orig_xyr[1:] {lead}
Loop over the remaining points

## Beeswarm.beeswarm#for:xyr_i in orig_xyr[1:]/assign:neighbors {lead}
Find the points in the swarm that could possibly
overlap with the point we are currently placing

## Beeswarm.beeswarm#for:xyr_i in orig_xyr[1:]/assign:candidates~1 {lead}
Find positions that would be valid individually
with respect to each of the swarm neighbors

## Beeswarm.beeswarm#for:xyr_i in orig_xyr[1:]/assign:offsets {lead}
Sort candidates by their centrality

## Beeswarm.beeswarm#for:xyr_i in orig_xyr[1:]/assign:new_xyr_i {lead}
Find the first candidate that does not overlap any neighbors

## Beeswarm.beeswarm#for:xyr_i in orig_xyr[1:]/assign:swarm {lead}
Place it into the swarm

## Beeswarm.could_overlap {doc}
Return a list of all swarm points that could overlap with target.

## Beeswarm.could_overlap#assign:_, y_i, r_i {lead}
Because we work backwards through the swarm and can short-circuit,
the for-loop is faster than vectorization

## Beeswarm.position_candidates {doc}
Return a list of coordinates that might be valid by adjusting x.

## Beeswarm.first_non_overlapping_candidate {doc}
Find the first candidate that does not overlap with the swarm.

## Beeswarm.first_non_overlapping_candidate#if:len(neighbors) == 0 {lead}
If we have no neighbors, all candidates are good.

## Beeswarm.first_non_overlapping_candidate#for:xyr_i in candidates/assign:good_candidate {lead}
Good candidate does not overlap any of neighbors which means that
squared distance between candidate and any of the neighbors has
to be at least square of the summed radii

## Beeswarm.add_gutters {doc}
Stop points from extending beyond their territory.
