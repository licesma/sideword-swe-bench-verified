---
style: numpy
---

## SemanticMapping {doc}
Base class for mapping data values to plot attributes.

## SemanticMapping.map_type {lead~1}
-- Default attributes that all SemanticMapping subclasses must set

## SemanticMapping.map_type {lead~2}
Whether the mapping is numeric, categorical, or datetime

## SemanticMapping.levels {lead}
Ordered list of unique values in the input data

## SemanticMapping.lookup_table {lead}
A mapping from the data values to corresponding plot attributes

## SemanticMapping.plotter {lead}
TODO Putting this here so we can continue to use a lot of the
logic that's built into the library, but the idea of this class
is to move towards semantic mappings that are agnostic about the
kind of plot they're going to be used to draw.
Fully achieving that is going to take some thinking.

## SemanticMapping.map#assign:method_name {lead}
This method is assigned the __init__ docstring

## SemanticMapping._check_list_length {doc}
Input check when values are provided as a list.

## SemanticMapping._check_list_length#assign:message {lead}
Copied from _core/properties; eventually will be replaced for that.

## SemanticMapping._lookup_single {doc}
Apply the mapping to a single data value.

## SemanticMapping.__call__ {doc}
Get the attribute(s) values for the data key.

## HueMapping {doc}
Mapping that sets artist colors according to data values.

## HueMapping.palette {lead}
A specification of the colors that should appear in the plot

## HueMapping.norm {lead}
An object that normalizes data values to [0, 1] range for color mapping

## HueMapping.cmap {lead}
A continuous colormap object for interpolating in a numeric context

## HueMapping.__init__ {doc}
Map the levels of the `hue` variable to distinct colors.

        Parameters
        ----------
        # TODO add generic parameters

        

## HueMapping.__init__#if:data.isna().all()/else/if:map_type == "numeric" {lead~1}
Our goal is to end up with a dictionary mapping every unique
value in `data` to a color. We will also keep track of the
metadata about this mapping we will need for, e.g., a legend

## HueMapping.__init__#if:data.isna().all()/else/if:map_type == "numeric" {lead~2}
--- Option 1: numeric mapping with a matplotlib colormap

## HueMapping.__init__#if:data.isna().all()/else/if:map_type == "numeric"/elif:map_type == "categorical" {lead}
--- Option 2: categorical mapping using seaborn palette

## HueMapping.__init__#if:data.isna().all()/else/if:map_type == "numeric"/else {lead}
--- Option 3: datetime mapping

## HueMapping.__init__#if:data.isna().all()/else/if:map_type == "numeric"/else/assign:cmap {lead}
TODO this needs actual implementation

## HueMapping.__init__#if:data.isna().all()/else/if:map_type == "numeric"/else/assign:levels, lookup_table/arg:order {lead}
Casting data to list to handle differences in the way
pandas and numpy represent datetime64 data

## HueMapping._lookup_single {doc}
Get the color for a single value, using colormap to interpolate.

## HueMapping._lookup_single#try/assign:value {lead}
Use a value that's in the original data vector

## HueMapping._lookup_single#try/except:KeyError/if:self.norm is None/return {lead}
Currently we only get here in scatterplot with hue_order,
because scatterplot does not consider hue a grouping variable
So unused hue levels are in the data, but not the lookup table

## HueMapping._lookup_single#try/except:KeyError/try {lead}
Use the colormap to interpolate between existing datapoints
(e.g. in the context of making a continuous legend)

## HueMapping.infer_map_type {doc}
Determine how to implement the mapping.

## HueMapping.categorical_mapping {doc}
Determine colors when the hue mapping is categorical.

## HueMapping.categorical_mapping#param:self {post}
-- Identify the order and name of the levels

## HueMapping.categorical_mapping#if:isinstance(palette, dict) {lead}
-- Identify the set of colors to use

## HueMapping.numeric_mapping {doc}
Determine colors when the hue variable is quantitative.

## HueMapping.numeric_mapping#if:isinstance(palette, dict)/assign:levels {lead}
The presence of a norm object overrides a dictionary of hues
in specifying a numeric mapping, so we need to process it here.

## HueMapping.numeric_mapping#if:isinstance(palette, dict)/else/assign:levels {lead}
The levels are the sorted unique values in the data

## HueMapping.numeric_mapping#if:isinstance(palette, dict)/else/assign:palette {lead~1}
--- Sort out the colormap to use from the palette argument

## HueMapping.numeric_mapping#if:isinstance(palette, dict)/else/assign:palette {lead~2}
Default numeric palette is our default cubehelix palette
TODO do we want to do something complicated to ensure contrast?

## HueMapping.numeric_mapping#if:isinstance(palette, dict)/else/if:norm is None {lead}
Now sort out the data normalization

## SizeMapping {doc}
Mapping that sets artist sizes according to data values.

## SizeMapping.norm {lead}
An object that normalizes data values to [0, 1] range

## SizeMapping.__init__ {doc}
Map the levels of the `size` variable to distinct values.

        Parameters
        ----------
        # TODO add generic parameters

        

## SizeMapping.__init__#if:data.notna().any()/if:map_type == "numeric" {lead}
--- Option 1: numeric mapping

## SizeMapping.__init__#if:data.notna().any()/if:map_type == "numeric"/elif:map_type == "categorical" {lead}
--- Option 2: categorical mapping

## SizeMapping.__init__#if:data.notna().any()/if:map_type == "numeric"/else {lead~1}
--- Option 3: datetime mapping

## SizeMapping.__init__#if:data.notna().any()/if:map_type == "numeric"/else {lead~2}
TODO this needs an actual implementation

## SizeMapping.__init__#if:data.notna().any()/if:map_type == "numeric"/else/assign:levels, lookup_table/arg:sizes {lead}
Casting data to list to handle differences in the way
pandas and numpy represent datetime64 data

## SizeMapping.categorical_mapping#if:isinstance(sizes, dict)/assign:missing {lead}
Dict inputs map existing data values to the size attribute

## SizeMapping.categorical_mapping#if:isinstance(sizes, dict)/elif:isinstance(sizes, list)/assign:sizes {lead}
List inputs give size values in the same order as the levels

## SizeMapping.categorical_mapping#if:isinstance(sizes, dict)/else/if:isinstance(sizes, tuple)/if:len(sizes) != 2 {lead}
Tuple input sets the min, max size values

## SizeMapping.categorical_mapping#if:isinstance(sizes, dict)/else/if:isinstance(sizes, tuple)/else/assign:sizes {lead~1}
Otherwise, we need to get the min, max size values from
the plotter object we are attached to.

## SizeMapping.categorical_mapping#if:isinstance(sizes, dict)/else/if:isinstance(sizes, tuple)/else/assign:sizes {lead~2}
TODO this is going to cause us trouble later, because we
want to restructure things so that the plotter is generic
across the visual representation of the data. But at this
point, we don't know the visual representation. Likely we
want to change the logic of this Mapping so that it gives
points on a normalized range that then gets un-normalized
when we know what we're drawing. But given the way the
package works now, this way is cleanest.

## SizeMapping.categorical_mapping#if:isinstance(sizes, dict)/else/assign:sizes {lead}
For categorical sizes, use regularly-spaced linear steps
between the minimum and maximum sizes. Then reverse the
ramp so that the largest value is used for the first entry
in size_order, etc. This is because "ordered" categories
are often though to go in decreasing priority.

## SizeMapping.numeric_mapping#if:isinstance(sizes, dict)~1/assign:levels {lead}
The presence of a norm object overrides a dictionary of sizes
in specifying a numeric mapping, so we need to process it
dictionary here

## SizeMapping.numeric_mapping#if:isinstance(sizes, dict)~1/else/assign:levels {lead}
The levels here will be the unique values in the data

## SizeMapping.numeric_mapping#if:isinstance(sizes, dict)~1/else/if:isinstance(sizes, tuple)/if:len(sizes) != 2 {lead}
For numeric inputs, the size can be parametrized by
the minimum and maximum artist values to map to. The
norm object that gets set up next specifies how to
do the mapping.

## SizeMapping.numeric_mapping#if:isinstance(sizes, dict)~1/else/if:isinstance(sizes, tuple)/else/assign:size_range {lead}
When not provided, we get the size range from the plotter
object we are attached to. See the note in the categorical
method about how this is suboptimal for future development.

## SizeMapping.numeric_mapping#if:norm is None {lead}
Now that we know the minimum and maximum sizes that will get drawn,
we need to map the data values that we have into that range. We will
use a matplotlib Normalize class, which is typically used for numeric
color mapping but works fine here too. It takes data values and maps
them into a [0, 1] interval, potentially nonlinear-ly.

## SizeMapping.numeric_mapping#if:norm is None/assign:norm {lead}
Default is a linear function between the min and max data values

## SizeMapping.numeric_mapping#if:norm is None/elif:isinstance(norm, tuple)/assign:norm {lead}
It is also possible to give different limits in data space

## SizeMapping.numeric_mapping#if:norm is None/else/assign:norm {lead}
If provided with Normalize object, copy it so we can modify

## SizeMapping.numeric_mapping#assign:norm.clip {lead}
Set the mapping so all output values are in [0, 1]

## SizeMapping.numeric_mapping#if:not norm.scaled() {lead}
If the input range is not set, use the full range of the data

## SizeMapping.numeric_mapping#assign:sizes_scaled {lead}
Map from data values to [0, 1] range

## SizeMapping.numeric_mapping#if:isinstance(sizes, dict)~2 {lead}
Now map from the scaled range into the artist units

## StyleMapping {doc}
Mapping that sets artist style according to data values.

## StyleMapping.map_type {lead}
Style mapping is always treated as categorical

## StyleMapping.__init__ {doc}
Map the levels of the `style` variable to distinct values.

        Parameters
        ----------
        # TODO add generic parameters

        

## StyleMapping.__init__#if:data.notna().any()/if:variable_type(data) == "datetime" {lead}
Cast to list to handle numpy/pandas datetime quirks

## StyleMapping.__init__#if:data.notna().any()/assign:levels {lead}
Find ordered unique values

## StyleMapping.__init__#if:data.notna().any()/assign:paths {lead}
Build the paths matplotlib will use to draw the markers

## StyleMapping.__init__#if:data.notna().any()/if:any(filled_markers) and not all(filled_markers) {lead}
Mixture of filled and unfilled markers will show line art markers
in the edge color, which defaults to white. This can be handled,
but there would be additional complexity with specifying the
weight of the line art markers without overwhelming the filled
ones with the edges. So for now, we will disallow mixtures.

## StyleMapping._lookup_single {doc}
Get attribute(s) for a given data point.

## StyleMapping._map_attributes {doc}
Handle the specification for a given style attribute.

## VectorPlotter {lead}
=========================================================================== #

## VectorPlotter {doc}
Base class for objects underlying *plot functions.

## VectorPlotter.semantics {lead}
TODO units is another example of a non-mapping "semantic"
we need a general name for this and separate handling

## VectorPlotter._default_size_range#item:1 {trail}
Unused but needed in tests, ugh

## VectorPlotter._var_ordered {lead}
var_ordered is relevant only for categorical axis variables, and may
be better handled by an internal axis information object that tracks
such information and is set up by the scale_* methods. The analogous
information for numeric axes would be information about log scales.

## VectorPlotter._var_ordered#key:x {trail}
alt., used DefaultDict

## VectorPlotter.__init__#for:var, cls in self._semantic_mappings.items()/assign:map_func {lead}
Create the mapping function

## VectorPlotter.__init__#for:var, cls in self._semantic_mappings.items()/call:getattr(self, f"map_{var}") {lead}
Call the mapping function to initialize with default values

## VectorPlotter.get_semantics {doc}
Subset a dictionary arguments with known semantic variables.

## VectorPlotter.get_semantics#if:semantics is None {lead}
TODO this should be get_variables since we have included x and y

## VectorPlotter.has_xy_data {doc}
Return True at least one of x or y is defined.

## VectorPlotter.var_levels {doc}
Property interface to ordered list of variables levels.

        Each time it's accessed, it updates the var_levels dictionary with the
        list of levels in the current semantic mappers. But it also allows the
        dictionary to persist, so it can be used to set levels by a key. This is
        used to track the list of col/row levels using an attached FacetGrid
        object, but it's kind of messy and ideally fixed by improving the
        faceting logic so it interfaces better with the modern approach to
        tracking plot variables.

        

## VectorPlotter.assign_variables {doc}
Define plot variables, optionally using lookup from `data`.

## VectorPlotter._assign_variables_wideform {doc}
Define plot variables given wide-form data.

        Parameters
        ----------
        data : flat vector or collection of vectors
            Data can be a vector or mapping that is coerceable to a Series
            or a sequence- or mapping-based collection of such vectors, or a
            rectangular numpy array, or a Pandas DataFrame.
        kwargs : variable -> data mappings
            Behavior with keyword arguments is currently undefined.

        Returns
        -------
        plot_data : :class:`pandas.DataFrame`
            Long-form data object mapping seaborn variables (x, y, hue, ...)
            to data vectors.
        variables : dict
            Keys are defined seaborn variables; values are names inferred from
            the inputs (or None when no name can be determined).

        

## VectorPlotter._assign_variables_wideform#assign:assigned {lead}
Raise if semantic or other variables are assigned in wide-form mode

## VectorPlotter._assign_variables_wideform#assign:empty {lead}
Determine if the data object actually has any data in it

## VectorPlotter._assign_variables_wideform#if:isinstance(data, dict) {lead}
Then, determine if we have "flat" data (a single vector)

## VectorPlotter._assign_variables_wideform#if:empty/assign:plot_data {lead}
Make an object with the structure of plot_data, but empty

## VectorPlotter._assign_variables_wideform#if:empty/elif:flat/assign:flat_data {lead}
Handle flat data by converting to pandas Series and using the
index and/or values to define x and/or y
(Could be accomplished with a more general to_series() interface)

## VectorPlotter._assign_variables_wideform#if:empty/else/if:isinstance(data, Sequence) {lead~1}
Otherwise assume we have some collection of vectors.

## VectorPlotter._assign_variables_wideform#if:empty/else/if:isinstance(data, Sequence) {lead~2}
Handle Python sequences such that entries end up in the columns,
not in the rows, of the intermediate wide DataFrame.
One way to accomplish this is to convert to a dict of Series.

## VectorPlotter._assign_variables_wideform#if:empty/else/if:isinstance(data, Sequence)/for:i, var in enumerate(data)/assign:data_dict[key] {lead}
TODO is there a safer/more generic way to ensure Series?
sort of like np.asarray, but for pandas?

## VectorPlotter._assign_variables_wideform#if:empty/else/if:isinstance(data, Mapping) {lead}
Pandas requires that dict values either be Series objects
or all have the same length, but we want to allow "ragged" inputs

## VectorPlotter._assign_variables_wideform#if:empty/else/assign:wide_data~1 {lead}
Otherwise, delegate to the pandas DataFrame constructor
This is where we'd prefer to use a general interface that says
"give me this data as a pandas DataFrame", so we can accept
DataFrame objects from other libraries

## VectorPlotter._assign_variables_wideform#if:empty/else/assign:numeric_cols {lead}
At this point we should reduce the dataframe to numeric cols

## VectorPlotter._assign_variables_wideform#if:empty/else/assign:melt_kws {lead}
Now melt the data to long form

## VectorPlotter._assign_variables_wideform#if:empty/else/for:var, attr in self.wide_structure.items()~1 {lead}
Assign names corresponding to plot semantics

## VectorPlotter._assign_variables_wideform#if:empty/else/assign:variables {lead}
Define the variable names

## VectorPlotter._assign_variables_wideform#if:empty/else/assign:plot_data~2 {lead}
Remove redundant columns from plot_data

## VectorPlotter._assign_variables_longform {doc}
Define plot variables given long-form data and/or vector inputs.

        Parameters
        ----------
        data : dict-like collection of vectors
            Input data where variable names map to vector values.
        kwargs : variable -> data mappings
            Keys are seaborn variables (x, y, hue, ...) and values are vectors
            in any format that can construct a :class:`pandas.DataFrame` or
            names of columns or index levels in ``data``.

        Returns
        -------
        plot_data : :class:`pandas.DataFrame`
            Long-form data object mapping seaborn variables (x, y, hue, ...)
            to data vectors.
        variables : dict
            Keys are defined seaborn variables; values are names inferred from
            the inputs (or None when no name can be determined).

        Raises
        ------
        ValueError
            When variables are strings that don't appear in ``data``.

        

## VectorPlotter._assign_variables_longform#if:data is None {lead}
Data is optional; all variables can be defined as vectors

## VectorPlotter._assign_variables_longform#try {lead~1}
TODO should we try a data.to_dict() or similar here to more
generally accept objects with that interface?
Note that dict(df) also works for pandas, and gives us what we
want, whereas DataFrame.to_dict() gives a nested dict instead of
a dict of series.

## VectorPlotter._assign_variables_longform#try {lead~2}
Variables can also be extracted from the index attribute
TODO is this the most general way to enable it?
There is no index.to_dict on multiindex, unfortunately

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items() {lead}
The caller will determine the order of variables in plot_data

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items()/try {lead}
First try to treat the argument as a key for the data collection.
But be flexible about what can be used as a key.
Usually it will be a string, but allow numbers or tuples too when
taking from the main data object. Only allow strings to reference
fields in the index, because otherwise there is too much ambiguity.

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items()/if:val_as_data_key/if:val in data {lead}
We know that __getitem__ will work

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items()/if:val_as_data_key/elif:isinstance(val, (str, bytes))/assign:err {lead}
This looks like a column name but we don't know what it means!

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items()/if:val_as_data_key/else/if:isinstance(data, pd.DataFrame) and not isinstance(val, pd.Series) {lead~1}
Otherwise, assume the value is itself data

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items()/if:val_as_data_key/else/if:isinstance(data, pd.DataFrame) and not isinstance(val, pd.Series) {lead~2}
Raise when data object is present and a vector can't matched

## VectorPlotter._assign_variables_longform#for:key, val in kwargs.items()/if:val_as_data_key/else/assign:variables[key] {lead}
Try to infer the name of the variable

## VectorPlotter._assign_variables_longform#assign:plot_data~2 {lead}
Construct a tidy plot DataFrame. This will convert a number of
types automatically, aligning on index in case of pandas objects

## VectorPlotter._assign_variables_longform#assign:variables~2 {lead}
Reduce the variables dictionary to fields with valid data

## VectorPlotter.iter_data {doc}
Generator for getting subsets of data defined by semantic variables.

        Also injects "col" and "row" into grouping semantics.

        Parameters
        ----------
        grouping_vars : string or list of strings
            Semantic variables that define the subsets of data.
        reverse : bool
            If True, reverse the order of iteration.
        from_comp_data : bool
            If True, use self.comp_data rather than self.plot_data
        by_facet : bool
            If True, add faceting variables to the set of grouping variables.
        allow_empty : bool
            If True, yield an empty dataframe when no observations exist for
            combinations of grouping variables.
        dropna : bool
            If True, remove rows with missing data.

        Yields
        ------
        sub_vars : dict
            Keys are semantic names, values are the level of that semantic.
        sub_data : :class:`pandas.DataFrame`
            Subset of ``plot_data`` for this combination of semantic values.

        

## VectorPlotter.iter_data#if:grouping_vars is None {lead}
TODO should this default to using all (non x/y?) semantics?
or define grouping vars somewhere?

## VectorPlotter.iter_data#if:by_facet {lead}
Always insert faceting variables

## VectorPlotter.iter_data#assign:grouping_vars {lead}
Reduce to the semantics used in this plot

## VectorPlotter.iter_data#if:from_comp_data~2/for:axis in {"x", "y"} & set(grouping_vars)/if:self.var_types[axis] == "categorical"/if:self._var_ordered[axis]/assign:converter {lead}
If the axis is ordered, then the axes in a possible
facet grid are by definition "shared", or there is a
single axis with a unique cat -> idx mapping.
So we can just take the first converter object.

## VectorPlotter.iter_data#if:from_comp_data~2/for:axis in {"x", "y"} & set(grouping_vars)/if:self.var_types[axis] == "categorical"/if:self._var_ordered[axis]/else/assign:levels[axis] {lead}
Otherwise, the mappings may not be unique, but we can
use the unique set of index values in comp_data.

## VectorPlotter.iter_data#if:grouping_vars/for:key in iter_keys/assign:pd_key {lead}
Pandas fails with singleton tuple inputs

## VectorPlotter.iter_data#if:grouping_vars/for:key in iter_keys/try/except:KeyError/assign:data_subset {lead}
XXX we are adding this to allow backwards compatibility
with the empty artists that old categorical plots would
add (before 0.12), which we may decide to break, in which
case this option could be removed

## VectorPlotter.comp_data {doc}
Dataframe with numeric x and y, after unit conversion and log scaling.

## VectorPlotter.comp_data#if:not hasattr(self, "ax")/return {lead}
Probably a good idea, but will need a bunch of tests updated
Most of these tests should just use the external interface
Then this can be re-enabled.
raise AttributeError("No Axes attached to plotter")

## VectorPlotter.comp_data#if:not hasattr(self, "_comp_data")/for:var in "yx"/for:converter, orig in grouped/with:pd.option_context('mode.use_inf_as_null', True)/if:var in self.var_levels/assign:orig {lead}
TODO this should happen in some centralized location
it is similar to GH2419, but more complicated because
supporting `order` in categorical plots is tricky

## VectorPlotter._get_axes {doc}
Return an Axes object based on existence of row/col variables.

## VectorPlotter._attach {doc}
Associate the plotter with an Axes manager and initialize its units.

        Parameters
        ----------
        obj : :class:`matplotlib.axes.Axes` or :class:'FacetGrid`
            Structural object that we will eventually plot onto.
        allowed_types : str or list of str
            If provided, raise when either the x or y variable does not have
            one of the declared seaborn types.
        log_scale : bool, number, or pair of bools or numbers
            If not False, set the axes to use log scaling, with the given
            base or defaulting to 10. If a tuple, interpreted as separate
            arguments for the x and y axes.

        

## VectorPlotter._attach#assign:axis_variables {lead}
Identify which "axis" variables we have defined

## VectorPlotter._attach#if:allowed_types is None {lead}
-- Verify the types of our x and y variables here.
This doesn't really make complete sense being here here, but it's a fine
place for it, given  the current system.
(Note that for some plots, there might be more complicated restrictions)
e.g. the categorical plots have their own check that as specific to the
non-categorical axis.

## VectorPlotter._attach#assign:facet_dim {lead}
-- Get axis objects for each row in plot_data for type conversions and scaling

## VectorPlotter._attach#for:var in axis_variables~2/if:share_state is True or share_state == facet_dim[other_var] {lead}
Simplest cases are that we have a single axes, all axes are shared,
or sharing is only on the orthogonal facet dimension. In these cases,
all datapoints get converted the same way, so use the first axis

## VectorPlotter._attach#for:var in axis_variables~2/if:share_state is True or share_state == facet_dim[other_var]/else/if:share_state is False {lead}
Next simplest case is when no axes are shared, and we can
use the axis objects within each facet

## VectorPlotter._attach#for:var in axis_variables~2/if:share_state is True or share_state == facet_dim[other_var]/else/if:share_state is False/else {lead}
In the more complicated case, the axes are shared within each
"file" of the facetgrid. In that case, we need to subset the data
for that file and assign it the first axis in the slice of the grid

## VectorPlotter._attach#for:var in axis_variables~2/assign:self.converters[var] {lead}
Store the converter vector, which we use elsewhere (e.g comp_data)

## VectorPlotter._attach#for:var in axis_variables~2/assign:grouped {lead}
Now actually update the matplotlib objects to do the conversion we want

## VectorPlotter._attach#if:log_scale is None {lead~1}
-- Set numerical axis scales

## VectorPlotter._attach#if:log_scale is None {lead~2}
First unpack the log_scale argument

## VectorPlotter._attach#if:log_scale is None/else/try {lead}
Allow single value or x, y tuple

## VectorPlotter._attach#for:axis, scale in zip("xy", (scalex, scaley)) {lead}
Now use it

## VectorPlotter._attach#if:self.var_types.get("y", None) == "categorical" {lead}
For categorical y, we want the "first" level to be at the top of the axis

## VectorPlotter._attach#if:self.var_types.get("y", None) == "categorical"/for:ax in ax_list/try/except:AttributeError {trail}
mpl < 3.1

## VectorPlotter._attach#if:self.var_types.get("y", None) == "categorical" {post}
TODO -- Add axes labels

## VectorPlotter._log_scaled {doc}
Return True if specified axis is log scaled on all attached axes.

## VectorPlotter._add_axis_labels {doc}
Add axis labels if not present, set visibility to match ticklabels.

## VectorPlotter._add_axis_labels#if:not ax.get_xlabel() {lead}
TODO ax could default to None and use attached axes if present
but what to do about the case of facets? Currently using FacetGrid's
set_axis_labels method, which doesn't add labels to the interior even
when the axes are not shared. Maybe that makes sense?

## VectorPlotter.scale_native {lead}
XXX If the scale_* methods are going to modify the plot_data structure, they
can't be called twice. That means that if they are called twice, they should
raise. Alternatively, we could store an original version of plot_data and each
time they are called they operate on the store, not the current state.

## VectorPlotter.scale_native#raise:NotImplementedError {lead}
Default, defer to matplotlib

## VectorPlotter.scale_numeric#raise:NotImplementedError {lead}
Feels needed to completeness, what should it do?
Perhaps handle log scaling? Set the ticker/formatter/limits?

## VectorPlotter.scale_datetime#raise:NotImplementedError {lead}
Use pd.to_datetime to convert strings or numbers to datetime objects
Note, use day-resolution for numeric->datetime to match matplotlib

## VectorPlotter.scale_categorical {doc}

        Enforce categorical (fixed-scale) rules for the data on given axis.

        Parameters
        ----------
        axis : "x" or "y"
            Axis of the plot to operate on.
        order : list
            Order that unique values should appear in.
        formatter : callable
            Function mapping values to a string representation.

        Returns
        -------
        self

        

## VectorPlotter.scale_categorical#param:self {post}
This method both modifies the internal representation of the data
(converting it to string) and sets some attributes on self. It might be
a good idea to have a separate object attached to self that contains the
information in those attributes (i.e. whether to enforce variable order
across facets, the order to use) similar to the SemanticMapping objects
we have for semantic variables. That object could also hold the converter
objects that get used, if we can decouple those from an existing axis
(cf. https://github.com/matplotlib/matplotlib/issues/19229).
There are some interactions with faceting information that would need
to be thought through, since the converts to use depend on facets.
If we go that route, these methods could become "borrowed" methods similar
to what happens with the alternate semantic mapper constructors, although
that approach is kind of fussy and confusing.

## VectorPlotter.scale_categorical#call:_check_argument {lead~1}
TODO this method could also set the grid state? Since we like to have no
grid on the categorical axis by default. Again, a case where we'll need to
store information until we use it, so best to have a way to collect the
attributes that this method sets.

## VectorPlotter.scale_categorical#call:_check_argument {lead~2}
TODO if we are going to set visual properties of the axes with these methods,
then we could do the steps currently in CategoricalPlotter._adjust_cat_axis

## VectorPlotter.scale_categorical#call:_check_argument {lead~3}
TODO another, and distinct idea, is to expose a cut= param here

## VectorPlotter.scale_categorical#if:axis not in self.variables {lead}
Categorical plots can be "univariate" in which case they get an anonymous
category label on the opposite axis.

## VectorPlotter.scale_categorical#if:self.var_types[axis] == "numeric" {lead}
If the "categorical" variable has a numeric type, sort the rows so that
the default result from categorical_order has those values sorted after
they have been coerced to strings. The reason for this is so that later
we can get facet-wise orders that are correct.
XXX Should this also sort datetimes?
It feels more consistent, but technically will be a default change
If so, should also change categorical_order to behave that way

## VectorPlotter.scale_categorical#assign:cat_data {lead}
Now get a reference to the categorical data vector

## VectorPlotter.scale_categorical#assign:self._var_ordered[axis] {lead}
Get the initial categorical order, which we do before string
conversion to respect the original types of the order list.
Track whether the order is given explicitly so that we can know
whether or not to use the order constructed here downstream

## VectorPlotter.scale_categorical#if:formatter is not None {lead}
Then convert data to strings. This is because in matplotlib,
"categorical" data really mean "string" data, so doing this artists
will be drawn on the categorical axis with a fixed scale.
TODO implement formatter here; check that it returns strings?

## VectorPlotter.scale_categorical#assign:self.var_levels[axis] {lead}
Update the levels list with the type-converted order variable

## VectorPlotter.scale_categorical#assign:self.var_types[axis] {lead}
Now ensure that seaborn will use categorical rules internally

## VectorPlotter.scale_categorical#assign:self.plot_data[axis] {lead}
Put the string-typed categorical vector back into the plot_data structure

## VariableType {doc}

    Prevent comparisons elsewhere in the library from using the wrong name.

    Errors are simple assertions because users should not be able to trigger
    them. If that changes, they should be more verbose.

    

## VariableType.allowed {lead}
TODO we can replace this with typing.Literal on Python 3.8+

## variable_type {doc}

    Determine whether a vector contains numeric, categorical, or datetime data.

    This function differs from the pandas typing API in two ways:

    - Python sequences or object-typed PyData objects are considered numeric if
      all of their entries are numeric.
    - String or mixed-type data are considered categorical even if not
      explicitly represented as a :class:`pandas.api.types.CategoricalDtype`.

    Parameters
    ----------
    vector : :func:`pandas.Series`, :func:`numpy.ndarray`, or Python sequence
        Input data to test.
    boolean_type : 'numeric' or 'categorical'
        Type to use for vectors containing only 0s and 1s (and NAs).

    Returns
    -------
    var_type : 'numeric', 'categorical', or 'datetime'
        Name identifying the type of data in the vector.
    

## variable_type#if:pd.api.types.is_categorical_dtype(vector) {lead}
If a categorical dtype is set, infer categorical

## variable_type#if:pd.isna(vector).all() {lead}
Special-case all-na data, which is always "numeric"

## variable_type#with:warnings.catch_warnings() {lead}
Special-case binary/boolean data, allow caller to determine
This triggers a numpy warning when vector has strings/objects
https://github.com/numpy/numpy/issues/6784
Because we reduce with .all(), we are agnostic about whether the
comparison returns a scalar or vector, so we will ignore the warning.
It triggers a separate DeprecationWarning when the vector has datetimes:
https://github.com/numpy/numpy/issues/13548
This is considered a bug by numpy and will likely go away.

## variable_type#if:pd.api.types.is_numeric_dtype(vector) {lead}
Defer to positive pandas tests

## variable_type.all_numeric {lead~1}
--- If we get to here, we need to check the entries

## variable_type.all_numeric {lead~2}
Check for a collection where everything is a number

## variable_type.all_datetime {lead}
Check for a collection where everything is a datetime

## variable_type#return {lead}
Otherwise, our final fallback is to consider things categorical

## infer_orient {doc}
Determine how the plot should be oriented based on the data.

    For historical reasons, the convention is to call a plot "horizontally"
    or "vertically" oriented based on the axis representing its dependent
    variable. Practically, this is used when determining the axis for
    numerical aggregation.

    Parameters
    ----------
    x, y : Vector data or None
        Positional data vectors for the plot.
    orient : string or None
        Specified orientation, which must start with "v" or "h" if not None.
    require_numeric : bool
        If set, raise when the implied dependent variable is not numeric.

    Returns
    -------
    orient : "v" or "h"

    Raises
    ------
    ValueError: When `orient` is not None and does not start with "h" or "v"
    TypeError: When dependent variable is not numeric, with `require_numeric`

    

## unique_dashes {doc}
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

    

## unique_dashes#assign:dashes {lead}
Start with dash specs that are well distinguishable

## unique_dashes#assign:p {lead}
Now programmatically build as many as we need

## unique_dashes#while:len(dashes) < n/assign:a {lead}
Take combinations of long and short dashes

## unique_dashes#while:len(dashes) < n/assign:segment_list {lead}
Interleave the combinations, reversing one of the streams

## unique_dashes#while:len(dashes) < n/for:segments in segment_list {lead}
Now insert the gaps

## unique_markers {doc}
Build an arbitrarily long list of unique marker styles for points.

    Parameters
    ----------
    n : int
        Number of unique marker specs to generate.

    Returns
    -------
    markers : list of string or tuples
        Values for defining :class:`matplotlib.markers.MarkerStyle` objects.
        All markers will be filled.

    

## unique_markers#assign:markers {lead}
Start with marker specs that are well distinguishable

## unique_markers#assign:s {lead}
Now generate more from regular polygons of increasing order

## unique_markers#return {lead}
Convert to MarkerStyle object, using only exactly what we need
markers = [mpl.markers.MarkerStyle(m) for m in markers[:n]]

## categorical_order {doc}
Return a list of unique data values.

    Determine an ordered list of levels in ``values``.

    Parameters
    ----------
    vector : list, array, Categorical, or Series
        Vector of "categorical" values
    order : list-like, optional
        Desired order of category levels to override the order determined
        from the ``values`` object.

    Returns
    -------
    order : list
        Ordered list of category levels not including null values.

    
