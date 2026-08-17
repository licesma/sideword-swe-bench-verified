---
style: plain
---

## register_pandas_datetime_converter_if_needed#global:_registered {lead}
based on https://github.com/pandas-dev/pandas/pull/17710

## import_matplotlib_pyplot {doc}
Import pyplot as register appropriate converters.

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
    ==========
    plot_data: Numpy array
        Doesn't handle xarray objects

    Returns
    =======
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

## _determine_cmap_params#if:norm is not None {lead}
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
    

## _assert_valid_xy {doc}

    make sure x and y passed to plotting functions are valid
    

## _assert_valid_xy#assign:multiindex {lead}
MultiIndex cannot be plotted; no point in allowing them here

## label_from_attrs {doc}
 Makes informative labels if variable metadata (attrs) follows
        CF conventions. 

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

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/if:_valid_other_type(np.array([xval, yval]), [pd.Interval]) {lead}
Convert intervals to double points

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/del:kwargs["drawstyle"] {lead}
Remove steps-* to be sure that matplotlib is not confused

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/else {lead}
Is it another kind of plot?

## _resolve_intervals_1dplot#if:kwargs.get("drawstyle", "").startswith("steps-")/else/if:_valid_other_type(xval, [pd.Interval]) {lead}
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

## _process_cmap_cbar_kwargs {doc}

    Parameters
    ==========
    func : plotting function
    data : ndarray,
        Data values

    Returns
    =======
    cmap_params

    cbar_kwargs
    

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
