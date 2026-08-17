---
style: numpy
---

## ArrayLike {lead}
numpy<1.20.0 (Jan 2021)

## Property {lead}
=================================================================================== #
Base classes
=================================================================================== #

## Property {doc}
Base class for visual properties that can be set directly or be data scaling.

## Property.legend {lead}
When True, scales for this property will populate the legend by default

## Property.normed {lead}
When True, scales for this property normalize data to [0, 1] before mapping

## Property.__init__ {doc}
Initialize the property with the name of the corresponding plot variable.

## Property.default_scale {doc}
Given data, initialize appropriate scale class.

## Property.default_scale#assign:var_type {lead}
TODO allow variable_type to be "boolean" if that's a scale?
TODO how will this handle data with units that can be treated as numeric
if passed through a registered matplotlib converter?

## Property.default_scale#if:var_type == "numeric"/else {lead}
TODO others
time-based (TimeStamp, TimeDelta, Period)
boolean scale?

## Property.infer_scale {doc}
Given data and a scaling argument, initialize appropriate scale class.

## Property.infer_scale#assign:trans_args {lead}
TODO put these somewhere external for validation
TODO putting this here won't pick it up if subclasses define infer_scale
(e.g. color). How best to handle that? One option is to call super after
handling property-specific possibilities (e.g. for color check that the
arg is not a valid palette name) but that could get tricky.

## Property.infer_scale#if:isinstance(arg, str)/if:any(arg.startswith(k) for k in trans_args)/return {lead}
TODO validate numeric type? That should happen centrally somewhere

## Property.get_mapping {doc}
Return a function that maps from data domain to property range.

## Property.standardize {doc}
Coerce flexible property value to standardized representation.

## Property._check_dict_entries {doc}
Input check when values are provided as a dictionary.

## Property._check_list_length {doc}
Input check when values are provided as a list.

## Property._check_list_length#if:message {lead}
TODO look into custom PlotSpecWarning with better formatting

## Coordinate {lead}
=================================================================================== #
Properties relating to spatial position of marks on the plotting axes
=================================================================================== #

## Coordinate {doc}
The position of visual marks with respect to the axes of the plot.

## IntervalProperty {lead}
=================================================================================== #
Properties with numeric values where scale range can be defined as an interval
=================================================================================== #

## IntervalProperty {doc}
A numeric property where scale range can be defined as an interval.

## IntervalProperty.default_range {doc}
Min and max values used by default for semantic mapping.

## IntervalProperty._forward {doc}
Transform applied to native values before linear mapping into interval.

## IntervalProperty._inverse {doc}
Transform applied to results of mapping that returns to native values.

## IntervalProperty.infer_scale {doc}
Given data and a scaling argument, initialize appropriate scale class.

## IntervalProperty.infer_scale#if:isinstance(arg, (list, dict)) {lead}
TODO infer continuous based on log/sqrt etc?

## IntervalProperty.infer_scale#if:isinstance(arg, (list, dict))/else {lead}
TODO other variable types

## IntervalProperty.get_mapping {doc}
Return a function that maps from data domain to property range.

## IntervalProperty._get_categorical_mapping {doc}
Identify evenly-spaced values using interval or explicit mapping.

## PointSize {doc}
Size (diameter) of a point mark, in points, with scaling by area.

## PointSize._default_range#item:2 {trail}
TODO use rcparams?

## PointSize._forward {doc}
Square native values to implement linear scaling of point area.

## PointSize._inverse {doc}
Invert areal values back to point diameter.

## LineWidth {doc}
Thickness of a line mark, in points.

## LineWidth.default_range {doc}
Min and max values used by default for semantic mapping.

## EdgeWidth {doc}
Thickness of the edges on a patch mark, in points.

## EdgeWidth.default_range {doc}
Min and max values used by default for semantic mapping.

## Stroke {doc}
Thickness of lines that define point glyphs.

## Alpha {doc}
Opacity of the color values for an arbitrary mark.

## Alpha._default_range#item:.3 {post}
TODO validate / enforce that output is in [0, 1]

## Offset {doc}
Offset for edge-aligned text, in point units.

## FontSize {doc}
Font size for textual marks, in points.

## FontSize.default_range {doc}
Min and max values used by default for semantic mapping.

## ObjectProperty {lead}
=================================================================================== #
Properties defined by arbitrary objects with inherently nominal scaling
=================================================================================== #

## ObjectProperty {doc}
A property defined by arbitrary an object, with inherently nominal scaling.

## ObjectProperty.null_value {lead}
Object representing null data, should appear invisible when drawn by matplotlib
Note that we now drop nulls in Plot._plot_layer and thus may not need this

## ObjectProperty.get_mapping {doc}
Define mapping as lookup into list of object values.

## Marker {doc}
Shape of points in scatter-type marks or lines with data points marked.

## Marker.standardize {lead~1}
TODO should we have named marker "palettes"? (e.g. see d3 options)

## Marker.standardize {lead~2}
TODO need some sort of "require_scale" functionality
to raise when we get the wrong kind explicitly specified

## Marker._default_values {doc}
Build an arbitrarily long list of unique marker styles.

        Parameters
        ----------
        n : int
            Number of unique marker specs to generate.

        Returns
        -------
        markers : list of string or tuples
            Values for defining :class:`matplotlib.markers.MarkerStyle` objects.
            All markers will be filled.

        

## Marker._default_values#assign:markers~1 {lead}
Start with marker specs that are well distinguishable

## Marker._default_values#assign:s {lead}
Now generate more from regular polygons of increasing order

## LineStyle {doc}
Dash pattern for line-type marks.

## LineStyle._default_values {doc}
Build an arbitrarily long list of unique dash styles for lines.

        Parameters
        ----------
        n : int
            Number of unique dash specs to generate.

        Returns
        -------
        dashes : list of strings or tuples
            Valid arguments for the ``dashes`` parameter on
            :class:`matplotlib.lines.Line2D`. The first spec is a solid
            line (``""``), the remainder are sequences of long and short
            dashes.

        

## LineStyle._default_values#assign:dashes {lead}
Start with dash specs that are well distinguishable

## LineStyle._default_values#assign:p {lead}
Now programmatically build as many as we need

## LineStyle._default_values#while:len(dashes) < n/assign:a {lead}
Take combinations of long and short dashes

## LineStyle._default_values#while:len(dashes) < n/assign:segment_list {lead}
Interleave the combinations, reversing one of the streams

## LineStyle._default_values#while:len(dashes) < n/for:segments in segment_list {lead}
Now insert the gaps

## LineStyle._get_dash_pattern {doc}
Convert linestyle arguments to dash pattern with offset.

## LineStyle._get_dash_pattern#assign:ls_mapper {lead}
Copied and modified from Matplotlib 3.4
go from short hand -> full strings

## LineStyle._get_dash_pattern#if:isinstance(style, str)/if:style in ["solid", "none", "None"] {lead}
un-dashed styles

## LineStyle._get_dash_pattern#if:isinstance(style, str)/if:style in ["solid", "none", "None"]/elif:style in ["dashed", "dashdot", "dotted"] {lead}
dashed styles

## LineStyle._get_dash_pattern#if:dashes is not None {lead}
Normalize offset to be positive and shorter than the dash cycle

## Color {lead}
=================================================================================== #
Properties with  RGB(A) color values
=================================================================================== #

## Color {doc}
Color, as RGB(A), scalable with nominal palettes or continuous gradients.

## Color.standardize#if:to_rgba(val) != to_rgba(val, 1) {lead}
Return color with alpha channel only if the input spec has it
This is so that RGBA colors can override the Alpha property

## Color._standardize_color_sequence {doc}
Convert color sequence to RGB(A) array, preserving but not adding alpha.

## Color.infer_scale#param:self {post}
TODO when inferring Continuous without data, verify type

## Color.infer_scale#assign:var_type {lead}
TODO need to rethink the variable type system
(e.g. boolean, ordered categories as Ordinal, etc)..

## Color.infer_scale#if:isinstance(arg, tuple)/if:var_type == "categorical"/return {lead}
TODO It seems reasonable to allow a gradient mapping for nominal
scale but it also feels "technically" wrong. Should this infer
Ordinal with categorical data and, if so, verify orderedness?

## Color.infer_scale#if:not isinstance(arg, str) {lead~1}
TODO Do we accept str like "log", "pow", etc. for semantics?

## Color.infer_scale#if:not isinstance(arg, str) {lead~2}
TODO what about
- Temporal? (i.e. datetime)
- Boolean?

## Color.infer_scale#if:arg in QUAL_PALETTES/else {lead}
TODO implement scales for date variables and any others.

## Color._get_categorical_mapping {doc}
Define mapping as lookup in list of discrete color values.

## Color._get_categorical_mapping#if:isinstance(values, dict)/assign:colors {lead}
TODO where to ensure that dict values have consistent representation?

## Color._get_categorical_mapping#if:isinstance(values, dict)/elif:values is None/if:n <= len(get_color_cycle())/assign:colors {lead}
Use current (global) default palette

## Color._get_categorical_mapping#assign:colors {lead}
If color specified here has alpha channel, it will override alpha property

## Color.get_mapping {doc}
Return a function that maps from data domain to color values.

## Color.get_mapping#if:isinstance(scale, Nominal) {lead}
TODO what is best way to do this conditional?
Should it be class-based or should classes have behavioral attributes?

## Color.get_mapping#if:scale.values is None/assign:mapping {lead}
TODO Rethink best default continuous color gradient

## Color.get_mapping#if:scale.values is None/elif:isinstance(scale.values, tuple)/assign:mapping {lead}
TODO blend_palette will strip alpha, but we should support
interpolation on all four channels

## Color.get_mapping#if:scale.values is None/elif:isinstance(scale.values, str)/assign:mapping {lead}
TODO for matplotlib colormaps this will clip extremes, which is
different from what using the named colormap directly would do
This may or may not be desireable.

## Color.get_mapping._mapping#assign:invalid {lead}
Remove alpha channel so it does not override alpha property downstream
TODO this will need to be more flexible to support RGBA tuples (see above)

## Fill {lead}
=================================================================================== #
Properties that can take only two states
=================================================================================== #

## Fill {doc}
Boolean property of points/bars/patches that can be solid or outlined.

## Fill.standardize {lead}
TODO default to Nominal scale always?
Actually this will just not work with Continuous (except 0/1), suggesting we need
an abstraction for failing gracefully on bad Property <> Scale interactions

## Fill._default_values {doc}
Return a list of n values, alternating True and False.

## Fill._default_values#if:n > 2/call:warnings.warn {lead}
TODO fire in a "nice" way (see above)

## Fill.default_scale {doc}
Given data, initialize appropriate scale class.

## Fill.infer_scale {doc}
Given data and a scaling argument, initialize appropriate scale class.

## Fill.infer_scale#return {lead}
TODO infer Boolean where possible?

## Fill.get_mapping {doc}
Return a function that maps each data value to True or False.

## Fill.get_mapping#assign:order {lead}
TODO categorical_order is going to return [False, True] for booleans,
and [0, 1] for binary, but the default values order is [True, False].
We should special case this to handle it properly, or change
categorical_order to not "sort" booleans. Note that we need to sync with
what's going to happen upstream in the scale, so we can't just do it here.

## PROPERTY_CLASSES {lead~1}
=================================================================================== #
Enumeration of properties for use by Plot and Mark classes
=================================================================================== #
TODO turn this into a property registry with hooks, etc.
TODO Users do not interact directly with properties, so how to document them?

## PROPERTY_CLASSES {lead~2}
TODO pattern?
TODO gradient?
