---
style: plain
---

## _relational_narrative#arg:dict( main_api=""" The relationship between `x` and `y` can be shown for different subsets of the data using the `hue`, `size`, and `style` parameters. These parameters control what visual semantics are used to identify the different subsets. It is possible to show up to three dimensions independently by using all three semantic types, but this style of plot can be hard to interpret and is often ineffective. Using redundant semantics (i.e. both `hue` and `style` for the same variable) can be helpful for making graphics more accessible. See the :ref:`tutorial <relational_tutorial>` for more information. """, relational_semantic=""" The default treatment of the `hue` (and to a lesser extent, `size`) semantic, if present, depends on whether the variable is inferred to represent "numeric" or "categorical" data. In particular, numeric variables are represented with a sequential colormap by default, and the legend entries show regular "ticks" with values that may or may not exist in the data. This behavior can be controlled through various parameters, as described and illustrated below. """, )/arg:main_api {lead}
---  Introductory prose

## _relational_docs#arg:data_vars {lead}
--- Shared function parameters

## _RelationalPlotter.sort {lead}
TODO where best to define default parameters?

## _RelationalPlotter.add_legend_data {doc}
Add labeled artists to represent the different plot semantics.

## _RelationalPlotter.add_legend_data#assign:titles {lead}
Assign a legend title if there is only going to be one sub-legend,
otherwise, subtitles will be inserted into the texts list with an
invisible handle (which is a hack)

## _RelationalPlotter.add_legend_data#assign:brief_ticks {lead}
Define the maximum number of ticks to use for "brief" legends

## _RelationalPlotter.add_legend_data#assign:brief_hue {lead}
-- Add a legend for hue semantics

## _RelationalPlotter.add_legend_data#if:not legend_title and self.variables.get("hue", None) is not None {lead}
Add the hue semantic subtitle

## _RelationalPlotter.add_legend_data#for:level, formatted_level in zip(hue_levels, hue_formatted_levels) {lead}
Add the hue semantic labels

## _RelationalPlotter.add_legend_data#assign:brief_size {lead}
-- Add a legend for size semantics

## _RelationalPlotter.add_legend_data#if:brief_size/if:isinstance(self._size_map.norm, mpl.colors.LogNorm) {lead}
Define how ticks will interpolate between the min/max data values

## _RelationalPlotter.add_legend_data#if:brief_size/assign:limits {lead}
Define the min/max data values

## _RelationalPlotter.add_legend_data#if:not legend_title and self.variables.get("size", None) is not None {lead}
Add the size semantic subtitle

## _RelationalPlotter.add_legend_data#for:level, formatted_level in zip(size_levels, size_formatted_levels) {lead}
Add the size semantic labels

## _RelationalPlotter.add_legend_data#if:not legend_title and self.variables.get("style", None) is not None {lead~1}
-- Add a legend for style semantics

## _RelationalPlotter.add_legend_data#if:not legend_title and self.variables.get("style", None) is not None {lead~2}
Add the style semantic title

## _RelationalPlotter.add_legend_data#if:self._style_map.levels is not None {lead}
Add the style semantic labels

## _LinePlotter._default_size_range {lead}
TODO this is messy, we want the mapping to be agnostic about
the kind of plot to draw, but for the time being we need to set
this information so the SizeMapping can use it

## _LinePlotter.plot {doc}
Draw the plot onto an axes, passing matplotlib kwargs.

## _LinePlotter.plot#call:kws.setdefault~1 {lead}
Draw a test plot, using the passed in kwargs. The goal here is to
honor both (a) the current state of the plot cycler and (b) the
specified kwargs on all the lines we will draw, overriding when
relevant with the data semantics. Note that we won't cycle
internally; in other words, if `hue` is not used, all elements will
have the same color, but they will have the color that you would have
gotten from the corresponding matplotlib function, and calling the
function will advance the axes property cycle.

## _LinePlotter.plot#assign:err_kws {lead}
Set default error kwargs

## _LinePlotter.plot#assign:agg {lead}
Initialize the aggregation object

## _LinePlotter.plot#assign:orient {lead}
TODO abstract variable to aggregate over here-ish. Better name?

## _LinePlotter.plot#assign:grouping_vars {lead~1}
TODO How to handle NA? We don't want NA to propagate through to the
estimate/CI when some values are present, but we would also like
matplotlib to show "gaps" in the line when all values are missing.
This is straightforward absent aggregation, but complicated with it.
If we want to use nas, we need to conditionalize dropna in iter_data.

## _LinePlotter.plot#assign:grouping_vars {lead~2}
Loop over the semantic subsets and add to the plot

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:self.estimator is not None/if:"units" in self.variables/assign:err {lead}
TODO eventually relax this constraint

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:self.estimator is not None/assign:sub_data {lead}
Could pass as_index=False instead of reset_index,
but that fails on a corner case with older pandas.

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/for:var in "xy" {lead}
TODO this is pretty ad hoc ; see GH2409

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:"units" in self.variables {lead}
--- Draw the main line(s)

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:"units" in self.variables {trail}
XXX why not add to grouping variables?

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:self.estimator is not None and self.errorbar is not None {lead}
--- Draw the confidence intervals

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:self.estimator is not None and self.errorbar is not None/if:self.err_style == "band" {lead}
TODO handling of orientation will need to happen here

## _LinePlotter.plot#for:sub_vars, sub_data in self.iter_data(grouping_vars, from_comp_data=True)/if:self.estimator is not None and self.errorbar is not None/if:self.err_style == "band"/elif:self.err_style == "bars"/for:obj in ebars.get_children() {lead}
Set the capstyle properly on the error bars

## _LinePlotter.plot#call:self._add_axis_labels {lead}
Finalize the axes details

## _ScatterPlotter._default_size_range {lead}
TODO this is messy, we want the mapping to be agnostic about
the kind of plot to draw, but for the time being we need to set
this information so the SizeMapping can use it

## _ScatterPlotter.plot#assign:data {lead}
--- Determine the visual attributes of the plot

## _ScatterPlotter.plot#assign:empty {lead}
Define the vectors of x and y positions

## _ScatterPlotter.plot#if:"style" in self.variables~1/assign:example_level {lead}
Use a representative marker so scatter sets the edgecolor
properly for line art markers. We currently enforce either
all or none line art so this works.

## _ScatterPlotter.plot#assign:m {lead}
Conditionally set the marker edgecolor based on whether the marker is "filled"
See https://github.com/matplotlib/matplotlib/issues/17849 for context

## _ScatterPlotter.plot#if:not isinstance(m, mpl.markers.MarkerStyle)/assign:m {lead}
TODO in more recent matplotlib (which?) can pass a MarkerStyle here

## _ScatterPlotter.plot#assign:points {lead}
Draw the scatter plot

## _ScatterPlotter.plot#if:"hue" in self.variables {lead}
Apply the mapping from semantic variables to artist attributes

## _ScatterPlotter.plot#if:"linewidth" not in kws {lead}
Apply dependent default attributes

## _ScatterPlotter.plot#call:self._add_axis_labels {lead}
Finalize the axes details

## lineplot#assign:errorbar {lead}
Handle deprecation of ci parameter

## lineplot#if:style is None and not {"ls", "linestyle"} & set(kwargs) {trail}
XXX

## lineplot#assign:color {lead}
Other functions have color as an explicit param,
and we should probably do that here too

## scatterplot#assign:color {lead}
Other functions have color as an explicit param,
and we should probably do that here too

## relplot#if:"ax" in kwargs {lead}
Check for attempt to plot onto specific axes and warn

## relplot#assign:p {lead}
Use the full dataset to map the semantics

## relplot#if:"hue" in p.variables {lead}
Extract the semantic mappings

## relplot#assign:variables {lead}
Now extract the data that would be used to draw a single plot

## relplot#assign:plot_kws {lead}
Define the common plotting parameters

## relplot#assign:grid_semantics {lead}
Add the grid semantics onto the plotter

## relplot#assign:plot_variables {lead}
Define the named variables for plotting on each facet
Rename the variables with a leading underscore to avoid
collisions with faceting variable names

## relplot#for:var in ["row", "col"] {lead}
Pass the row/col variables to FacetGrid with their original
names so that the axes titles render correctly

## relplot#for:var in ["row", "col"]/if:var in p.variables and p.variables[var] is None {lead}
Handle faceting variables that lack name information

## relplot#assign:new_cols {lead}
Rename the columns of the plot_data structure appropriately

## relplot#assign:facet_kws {lead}
Set up the FacetGrid object

## relplot#call:g.map_dataframe {lead}
Draw the plot

## relplot#call:g.set {lead}
Label the axes, using the original variables

## relplot#if:legend {lead}
Show the legend

## relplot#if:legend/assign:p.plot_data {lead}
Replace the original plot data so the legend uses
numeric data with the correct type

## relplot#assign:orig_cols {lead}
Rename the columns of the FacetGrid's `data` attribute
to match the original column names
