---
style: numpy
---

## _MARKERSIZE_RANGE {lead}
copied from seaborn

## import_matplotlib_pyplot {doc}
import pyplot

## import_matplotlib_pyplot#import:matplotlib.pyplot {lead}
TODO: This function doesn't do anything (after #6109), remove it?

## _build_discrete_cmap {doc}

    Build a discrete colormap and normalization of the data.
    

## _build_discrete_cmap#if:not filled/assign:extend {lead}
non-filled contour plots

## _build_discrete_cmap#assign:new_cmap.name {lead}
copy the old cmap name, for easier testing

## _build_discrete_cmap#try {lead}
copy colors to use for bad, under, and over values in case they have been
set to non-default values

## _build_discrete_cmap#try/assign:bad {lead}
matplotlib<3.2 only uses bad color for masked values

## _build_discrete_cmap#try/except:TypeError/pass {lead}
cmap was a str or list rather than a color-map object, so there are
no bad, under or over values to check or copy

## _build_discrete_cmap#try/else/if:under != cmap(0) {lead}
Only update under and over if they were explicitly changed by the user
(i.e. are different from the lowest or highest values in cmap). Otherwise
leave unchanged so new_cmap uses its default values (its own lowest and
highest values).

## _color_palette#if:isinstance(cmap, (list, tuple))/assign:cmap {lead}
we have a list of colors

## _color_palette#if:isinstance(cmap, (list, tuple))/elif:isinstance(cmap, str)/try {lead}
we have some sort of named palette

## _color_palette#if:isinstance(cmap, (list, tuple))/elif:isinstance(cmap, str)/try/assign:cmap {lead}
is this a matplotlib cmap?

## _color_palette#if:isinstance(cmap, (list, tuple))/elif:isinstance(cmap, str)/try/except:ValueError/try {lead}
ValueError happens when mpl doesn't like a colormap, try seaborn

## _color_palette#if:isinstance(cmap, (list, tuple))/elif:isinstance(cmap, str)/try/except:ValueError/try/except:(ValueError, ImportError)/assign:cmap {lead}
or maybe we just got a single color as a string

## _color_palette#if:isinstance(cmap, (list, tuple))/else/assign:pal {lead}
cmap better be a LinearSegmentedColormap (e.g. viridis)

## _determine_cmap_params {lead}
_determine_cmap_params is adapted from Seaborn:
https://github.com/mwaskom/seaborn/blob/v0.6/seaborn/matrix.py#L158
Used under the terms of Seaborn's license, see licenses/SEABORN_LICENSE.

## _determine_cmap_params {doc}

    Use some heuristics to set good defaults for colorbar and range.

    Parameters
    ----------
    plot_data : Numpy array
        Doesn't handle xarray objects

    Returns
    -------
    cmap_params : dict
        Use depends on the type of the plotting function
    

## _determine_cmap_params#if:calc_data.size == 0 {lead}
Handle all-NaN input data gracefully

## _determine_cmap_params#if:calc_data.size == 0/assign:calc_data {lead}
Arbitrary default for when all values are NaN

## _determine_cmap_params#assign:possibly_divergent {lead}
Setting center=False prevents a divergent cmap

## _determine_cmap_params#assign:center_is_none {lead}
Set center to 0 so math below makes sense but remember its state

## _determine_cmap_params#if:(vmin is not None) and (vmax is not None) {lead}
Setting both vmin and vmax prevents a divergent cmap

## _determine_cmap_params#assign:user_minmax {lead}
Setting vmin or vmax implies linspaced levels

## _determine_cmap_params#assign:vlim {lead}
vlim might be computed below

## _determine_cmap_params#assign:vmin_was_none {lead}
save state; needed later

## _determine_cmap_params#if:possibly_divergent/assign:divergent {lead}
kwargs not specific about divergent or not: infer defaults from data

## _determine_cmap_params#if:divergent {lead}
A divergent map should be symmetric around the center value

## _determine_cmap_params#assign:vmin {lead}
Now add in the centering value and set the limits

## _determine_cmap_params#if:norm is not None~1 {lead}
now check norm and harmonize with vmin, vmax

## _determine_cmap_params#if:isinstance(norm, mpl.colors.BoundaryNorm) {lead}
if BoundaryNorm, then set levels

## _determine_cmap_params#if:cmap is None {lead}
Choose default colormaps if not provided

## _determine_cmap_params#if:levels is not None {lead}
Handle discrete levels

## _determine_cmap_params#if:levels is not None/if:is_scalar(levels)/if:user_minmax/else/assign:ticker {lead}
N in MaxNLocator refers to bins, not ticks

## _determine_cmap_params#if:vmin == vmax {lead}
GH3734

## _determine_cmap_params#if:norm is not None~2 {lead}
vmin & vmax needs to be None if norm is passed
TODO: always return a norm with vmin and vmax

## _infer_xy_labels_3d {doc}

    Determine x and y labels for showing RGB images.

    Attempts to infer which dimension is RGB/RGBA by size and order of dims.

    

## _infer_xy_labels_3d#assert:darray.ndim == 3 {lead}
Start by detecting and reporting invalid combinations of arguments

## _infer_xy_labels_3d#assign:could_be_color {lead}
Then calculate rgb dimension if certain and check validity

## _infer_xy_labels_3d#if:rgb is None {lead}
If rgb dimension is still unknown, there must be two or three dimensions
in could_be_color.  We therefore warn, and use a heuristic to break ties.

## _infer_xy_labels_3d#return {lead}
Finally, we pick out the red slice and delegate to the 2D version:

## _infer_xy_labels {doc}

    Determine x and y labels. For use in _plot2d

    darray must be a 2 dimensional data array, or 3d for imshow only.
    

## _assert_valid_xy {lead}
TODO: Can by used to more than x or y, rename?

## _assert_valid_xy {doc}

    make sure x and y passed to plotting functions are valid
    

## _assert_valid_xy#assign:multiindex_dims {lead}
MultiIndex cannot be plotted; no point in allowing them here

## _maybe_gca#assign:f {lead}
can call gcf unconditionally: either it exists or would be created by plt.axes

## _maybe_gca#if:f.axes {lead}
only call gca if an active axes exists

## _maybe_gca#if:f.axes/return {lead}
can not pass kwargs to active axes

## _get_units_from_attrs {doc}
Extracts and formats the unit/units from a attributes.

## label_from_attrs {doc}
Makes informative labels if variable metadata (attrs) follows
    CF conventions.

## label_from_attrs#if:name.startswith("$") and (name.count("$") % 2 == 0) {lead}
Treat `name` differently if it's a latex sequence

## _interval_to_mid_points {doc}

    Helper function which returns an array
    with the Intervals' mid points.
    

## _interval_to_bound_points {doc}

    Helper function which returns an array
    with the Intervals' boundaries.
    

## _interval_to_double_bound_points {doc}

    Helper function to deal with a xarray consisting of pd.Intervals. Each
    interval is replaced with both boundaries. I.e. the length of xarray
    doubles. yarray is modified so it matches the new shape of xarray.
    

## _resolve_intervals_1dplot {doc}

    Helper function to replace the values of x and/or y coordinate arrays
    containing pd.Interval with their mid-points or - for step plots - double
    points which double the length.
    

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-") {lead}
Is it a step plot? (see matplotlib.Axes.step)

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/assign:x_is_interval {lead}
Convert intervals to double points

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/if:remove_drawstyle {lead}
Remove steps-* to be sure that matplotlib is not confused

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/else {lead}
Is it another kind of plot?

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/else/if:_valid_other_type(xval, pd.Interval) {lead}
Convert intervals to mid points and adjust labels

## _resolve_intervals_1dplot#return {lead}
return converted arguments

## _resolve_intervals_2dplot {doc}

    Helper function to replace the values of a coordinate array containing
    pd.Interval with their mid-points or - for pcolormesh - boundaries which
    increases length by 1.
    

## _valid_other_type {doc}

    Do all elements of x have a type from types?
    

## _valid_numpy_subdtype {doc}

    Is any dtype from numpy_types superior to the dtype of x?
    

## _valid_numpy_subdtype#for:t in numpy_types {lead}
If any of the types given in numpy_types is understood as numpy.generic,
all possible x will be considered valid.  This is probably unwanted.

## _ensure_plottable {doc}

    Raise exception if there is anything in args that can't be plotted on an
    axis by matplotlib.
    

## _ensure_plottable#for:x in args/if:_valid_other_type(np.asarray(x), cftime_datetime_types)/if:nc_time_axis_available/import:nc_time_axis {lead}
Register cftime datetypes to matplotlib.units.registry,
otherwise matplotlib will raise an error:

## _add_colorbar#if:hasattr(primitive, "extend") {lead}
dont pass extend as kwarg if it is in the mappable

## _rescale_imshow_rgb#if:robust {lead}
Calculate vmin and vmax automatically for `robust=True`

## _rescale_imshow_rgb#if:robust/elif:vmax is None {lead}
If not robust and one bound is None, calculate the default other bound
and check that an interval between them exists.

## _rescale_imshow_rgb#assign:darray {lead}
Scale interval [vmin .. vmax] to [0 .. 1], with darray as 64-bit float
to avoid precision loss, integer over/underflow, etc with extreme inputs.
After scaling, downcast to 32-bit float.  This substantially reduces
memory usage after we hand `darray` off to matplotlib.

## _update_axes {doc}

    Update axes with provided parameters
    

## _update_axes#if:xscale is not None {lead}
The default xscale, yscale needs to be None.
If we set a scale it resets the axes formatters,
This means that set_xscale('linear') on a datetime axis
will remove the date labels. So only set the scale when explicitly
asked to. https://github.com/matplotlib/matplotlib/issues/8740

## _infer_interval_breaks#if:scale == "log"~1 {lead}
If logscale, compute the intervals in the logarithmic space

## _infer_interval_breaks#if:scale == "log"~2/return {lead}
Recovert the intervals into the linear space

## _process_cmap_cbar_kwargs {doc}

    Parameters
    ----------
    func : plotting function
    data : ndarray,
        Data values

    Returns
    -------
    cmap_params : dict
    cbar_kwargs : dict
    

## _process_cmap_cbar_kwargs#if:func.__name__ == "surface"/assign:kwargs["cmap"] {lead}
Leave user to specify cmap settings for surface plots

## _process_cmap_cbar_kwargs#if:"contour" in func.__name__ and levels is None/assign:levels {trail}
this is the matplotlib default

## _process_cmap_cbar_kwargs#if:cmap and colors {lead}
colors is mutually exclusive with cmap

## _process_cmap_cbar_kwargs#if:colors and (("contour" not in func.__name__) and (levels is None)) {lead}
colors is only valid when levels is supplied or the plot is of type
contour or contourf

## _process_cmap_cbar_kwargs#if:isinstance(cmap, (list, tuple)) {lead}
we should not be getting a list of colors in cmap anymore
is there a better way to do this test?

## legend_elements {lead}
Copied from matplotlib, tweaked so func can return strings.
https://github.com/matplotlib/matplotlib/issues/19555

## legend_elements {doc}

    Create legend handles and labels for a PathCollection.

    Each legend handle is a `.Line2D` representing the Path that was drawn,
    and each label is a string what each Path represents.

    This is useful for obtaining a legend for a `~.Axes.scatter` plot;
    e.g.::

        scatter = plt.scatter([1, 2, 3],  [4, 5, 6],  c=[7, 2, 3])
        plt.legend(*scatter.legend_elements())

    creates three legend elements, one for each color with the numerical
    values passed to *c* as the labels.

    Also see the :ref:`automatedlegendcreation` example.


    Parameters
    ----------
    prop : {"colors", "sizes"}, default: "colors"
        If "colors", the legend handles will show the different colors of
        the collection. If "sizes", the legend will show the different
        sizes. To set both, use *kwargs* to directly edit the `.Line2D`
        properties.
    num : int, None, "auto" (default), array-like, or `~.ticker.Locator`
        Target number of elements to create.
        If None, use all unique elements of the mappable array. If an
        integer, target to use *num* elements in the normed range.
        If *"auto"*, try to determine which option better suits the nature
        of the data.
        The number of created elements may slightly deviate from *num* due
        to a `~.ticker.Locator` being used to find useful locations.
        If a list or array, use exactly those elements for the legend.
        Finally, a `~.ticker.Locator` can be provided.
    fmt : str, `~matplotlib.ticker.Formatter`, or None (default)
        The format or formatter to use for the labels. If a string must be
        a valid input for a `~.StrMethodFormatter`. If None (the default),
        use a `~.ScalarFormatter`.
    func : function, default: ``lambda x: x``
        Function to calculate the labels.  Often the size (or color)
        argument to `~.Axes.scatter` will have been pre-processed by the
        user using a function ``s = f(x)`` to make the markers visible;
        e.g. ``size = np.log10(x)``.  Providing the inverse of this
        function here allows that pre-processing to be inverted, so that
        the legend labels have the correct values; e.g. ``func = lambda
        x: 10**x``.
    **kwargs
        Allowed keyword arguments are *color* and *size*. E.g. it may be
        useful to set the color of the markers if *prop="sizes"* is used;
        similarly to set the size of the markers if *prop="colors"* is
        used. Any further parameters are passed onto the `.Line2D`
        instance. This may be useful to e.g. specify a different
        *markeredgecolor* or *alpha* for the legend handles.

    Returns
    -------
    handles : list of `.Line2D`
        Visual representation of each element of the legend.
    labels : list of str
        The string labels for elements of the legend.
    

## legend_elements#assign:values {lead}
Get the unique values and their labels:

## legend_elements#if:fmt is None and label_values_are_numeric {lead}
Handle the label format:

## legend_elements#if:label_values_are_numeric/if:num is not None/if:isinstance(num, mpl.ticker.Locator) {lead}
Labels are numerical but larger than the target
number of elements, reduce to target using matplotlibs
ticker classes:

## legend_elements#if:label_values_are_numeric/if:num is not None/assign:label_values~1 {lead}
Get nicely spaced label_values:

## legend_elements#if:label_values_are_numeric/if:num is not None/assign:cond {lead}
Remove extrapolated label_values:

## legend_elements#if:label_values_are_numeric/if:num is not None/assign:values_interp {lead}
Get the corresponding values by creating a linear interpolant
with small step size:

## legend_elements#if:label_values_are_numeric/elif:num is not None and not label_values_are_numeric/if:type(num) == int {lead}
Labels are not numerical so modifying label_values is not
possible, instead filter the array with nicely distributed
indexes:

## legend_elements#if:hasattr(fmt, "set_locs") {lead}
Some formatters requires set_locs:

## legend_elements#assign:kw {lead}
Default settings for handles, add or override with kwargs:

## _legend_add_subtitle {doc}
Add a subtitle to legend handles.

## _legend_add_subtitle#if:text and len(handles) > 1/assign:blank_handle {lead}
Create a blank handle that's not visible, the
invisibillity will be used to discern which are subtitles
or not:

## _legend_add_subtitle#if:text and len(handles) > 1/assign:handles {lead}
Subtitles are shown first:

## _adjust_legend_subtitles {doc}
Make invisible-handle "subtitles" entries look more like titles.

## _adjust_legend_subtitles#assign:font_size {lead}
Legend title not in rcParams until 3.0

## _adjust_legend_subtitles#for:hpack in hpackers/if:not all(artist.get_visible() for artist in handles) {lead}
Assume that all artists that are not visible are
subtitles:

## _adjust_legend_subtitles#for:hpack in hpackers/if:not all(artist.get_visible() for artist in handles)/call:draw_area.set_width {lead}
Remove the dummy marker which will bring the text
more to the center:

## _adjust_legend_subtitles#for:hpack in hpackers/if:not all(artist.get_visible() for artist in handles)/for:text in text_area.get_children()/if:font_size is not None/call:text.set_size {lead}
The sutbtitles should have the same font size
as normal legend titles:

## _parse_size~3 {lead}
copied from seaborn

## _parse_size~3#assign:min_width, default_width, max_width {post}
width_range = min_width, max_width

## _parse_size~3#if:not norm.scaled() {post}
limits = norm.vmin, norm.vmax

## _Normalize {doc}

    Normalize numerical or categorical values to numerical values.

    The class includes helper methods that simplifies transforming to
    and from normalized values.

    Parameters
    ----------
    data : DataArray
        DataArray to normalize.
    width : Sequence of three numbers, optional
        Normalize the data to these (min, default, max) values.
        The default is None.
    

## _Normalize._calc_widths~3 {doc}

        Normalize the values so they're inbetween self._width.
        

## _Normalize._calc_widths~3#if:diff_maxy_miny == 0/assign:widths {lead}
Use default with if y is constant:

## _Normalize._calc_widths~3#if:diff_maxy_miny == 0/else/assign:k {lead}
Normalize inbetween xmin and xmax:

## _Normalize._indexes_centered~3 {doc}

        Offset indexes to make sure being in the center of self.levels.
        ["a", "b", "c"] -> [1, 3, 5]
        

## _Normalize._lookup_arr#return {lead}
Use reindex to be less sensitive to float errors. reindex only
works with sorted index.
Return as numpy array since legend_elements
seems to require that:

## _add_legend#for:huesizeplt, prop in [ (hueplt_norm, "colors"), (sizeplt_norm, "sizes"), ]/if:huesizeplt.data is not None/assign:hdl, lbl~1 {lead}
Get legend handles and labels that displays the
values correctly. Order might be different because
legend_elements uses np.unique instead of pd.unique,
FacetGrid.add_legend might have troubles with this:

## _add_legend#for:huesizeplt, prop in [ (hueplt_norm, "colors"), (sizeplt_norm, "sizes"), ]/if:huesizeplt.data is not None/assign:u, ind {lead}
Only save unique values:

## _add_legend#for:huesizeplt, prop in [ (hueplt_norm, "colors"), (sizeplt_norm, "sizes"), ]/if:huesizeplt.data is not None/assign:hdl, lbl~2 {lead}
Add a subtitle:
