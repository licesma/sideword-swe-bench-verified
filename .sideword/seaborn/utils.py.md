---
style: numpy
---

## <module> {doc}
Utility functions, mostly for internal use.

## ci_to_errsize {doc}
Convert intervals to error arguments relative to plot heights.

    Parameters
    ----------
    cis : 2 x n sequence
        sequence of confidence interval limits
    heights : n sequence
        sequence of plot heights

    Returns
    -------
    errsize : 2 x n array
        sequence of error size relative to height values in correct
        format as argument for plt.bar

    

## _normal_quantile_func {doc}

    Compute the quantile function of the standard normal distribution.

    This wrapper exists because we are dropping scipy as a mandatory dependency
    but statistics.NormalDist was added to the standard library in 3.8.

    

## _draw_figure {doc}
Force draw of a matplotlib figure, accounting for back-compat.

## _draw_figure#call:fig.canvas.draw {lead}
See https://github.com/matplotlib/matplotlib/issues/19197 for context

## _default_color {doc}
If needed, get a default color by using the matplotlib property cycle.

## _default_color#if:hue is not None/return {lead}
This warning is probably user-friendly, but it's currently triggered
in a FacetGrid context and I don't want to mess with that logic right now
 if color is not None:
     msg = "`color` is ignored when `hue` is assigned."
     warnings.warn(msg)

## _default_color#if:color is not None/elif:method.__name__ == "scatter"/assign:scout_size {lead}
Matplotlib will raise if the size of x/y don't match s/c,
and the latter might be in the kws dict

## _default_color#if:color is not None/elif:method.__name__ == "scatter"/if:not len(facecolors)/assign:single_color {lead}
Handle bug in matplotlib <= 3.2 (I think)
This will limit the ability to use non color= kwargs to specify
a color in versions of matplotlib with the bug, but trying to
work out what the user wanted by re-implementing the broken logic
of inspecting the kwargs is probably too brittle.

## _default_color#if:color is not None/elif:method.__name__ == "scatter"/if:"c" not in kws and single_color {lead}
Allow the user to specify an array of colors through various kwargs

## _default_color#if:color is not None/elif:method.__name__ == "bar"/assign:scout, {lead}
bar() needs masked, not empty data, to generate a patch

## _default_color#if:color is not None/elif:method.__name__ == "fill_between"/assign:ax {lead}
There is a bug on matplotlib < 3.3 where fill_between with
datetime units and empty data will set incorrect autoscale limits
To workaround it, we'll always return the first color in the cycle.
https://github.com/matplotlib/matplotlib/issues/17586

## desaturate {doc}
Decrease the saturation channel of a color by some percent.

    Parameters
    ----------
    color : matplotlib color
        hex, rgb-tuple, or html color name
    prop : float
        saturation channel of color will be multiplied by this value

    Returns
    -------
    new_color : rgb tuple
        desaturated color code in RGB tuple representation

    

## desaturate#if:not 0 <= prop <= 1 {lead}
Check inputs

## desaturate#assign:rgb {lead}
Get rgb tuple rep

## desaturate#assign:h, l, s {lead}
Convert to hls

## desaturate#assign:s {lead}
Desaturate the saturation channel

## desaturate#assign:new_color {lead}
Convert back to rgb

## saturate {doc}
Return a fully saturated color with the same hue.

    Parameters
    ----------
    color : matplotlib color
        hex, rgb-tuple, or html color name

    Returns
    -------
    new_color : rgb tuple
        saturated color code in RGB tuple representation

    

## set_hls_values {doc}
Independently manipulate the h, l, or s channels of a color.

    Parameters
    ----------
    color : matplotlib color
        hex, rgb-tuple, or html color name
    h, l, s : floats between 0 and 1, or None
        new values for each channel in hls space

    Returns
    -------
    new_color : rgb tuple
        new color code in RGB tuple representation

    

## set_hls_values#assign:rgb~1 {lead}
Get an RGB tuple representation

## axlabel {doc}
Grab current axis and label it.

    DEPRECATED: will be removed in a future version.

    

## remove_na {doc}
Helper method for removing null values from data vectors.

    Parameters
    ----------
    vector : vector object
        Must implement boolean masking with [] subscript syntax.

    Returns
    -------
    clean_clean : same type as ``vector``
        Vector of data with null values removed. May be a copy or a view.

    

## get_color_cycle {doc}
Return the list of colors in the current matplotlib color cycle

    Parameters
    ----------
    None

    Returns
    -------
    colors : list
        List of matplotlib colors in the current cycle, or dark gray if
        the current color cycle is empty.
    

## despine {doc}
Remove the top and right spines from plot(s).

    fig : matplotlib figure, optional
        Figure to despine all axes of, defaults to the current figure.
    ax : matplotlib axes, optional
        Specific axes object to despine. Ignored if fig is provided.
    top, right, left, bottom : boolean, optional
        If True, remove that spine.
    offset : int or dict, optional
        Absolute distance, in points, spines should be moved away
        from the axes (negative values move spines inward). A single value
        applies to all spines; a dict can be used to set offset values per
        side.
    trim : bool, optional
        If True, limit spines to the smallest and largest major tick
        on each non-despined axis.

    Returns
    -------
    None

    

## despine#if:fig is None and ax is None {lead}
Get references to the axes we want

## despine#for:ax_i in axes/for:side in ["top", "right", "left", "bottom"]/assign:is_visible {lead}
Toggle the spine objects

## despine#for:ax_i in axes/if:left and not right {lead}
Potentially move the ticks

## despine#for:ax_i in axes/if:trim/assign:xticks {lead}
clip off the parts of the spines that extend past major ticks

## move_legend {doc}

    Recreate a plot's legend at a new location.

    The name is a slight misnomer. Matplotlib legends do not expose public
    control over their position parameters. So this function creates a new legend,
    copying over the data from the original object, which is then removed.

    Parameters
    ----------
    obj : the object with the plot
        This argument can be either a seaborn or matplotlib object:

        - :class:`seaborn.FacetGrid` or :class:`seaborn.PairGrid`
        - :class:`matplotlib.axes.Axes` or :class:`matplotlib.figure.Figure`

    loc : str or int
        Location argument, as in :meth:`matplotlib.axes.Axes.legend`.

    kwargs
        Other keyword arguments are passed to :meth:`matplotlib.axes.Axes.legend`.

    Examples
    --------

    .. include:: ../docstrings/move_legend.rst

    

## move_legend#param:obj {post}
This is a somewhat hackish solution that will hopefully be obviated by
upstream improvements to matplotlib legends that make them easier to
modify after creation.

## move_legend#import:seaborn.axisgrid/item:Grid {trail}
Avoid circular import

## move_legend#if:isinstance(obj, Grid)~1 {lead}
Locate the legend object and a method to recreate the legend

## move_legend#assign:handles {lead}
Extract the components of the legend we need to reuse

## move_legend#assign:legend_kws {lead}
Extract legend properties that can be passed to the recreation method
(Vexingly, these don't all round-trip)

## move_legend#call:props.pop {lead}
Delegate default bbox_to_anchor rules to matplotlib

## move_legend#assign:title {lead}
Try to propagate the existing title and font properties; respect new ones too

## move_legend#call:kwargs.setdefault {lead}
Try to respect the frame visibility

## move_legend#call:props.update {lead}
Remove the old legend and create the new one

## move_legend#if:isinstance(obj, Grid)~2 {lead}
Let the Grid object continue to track the correct legend object

## _kde_support {doc}
Establish support for a kernel density estimate.

## ci {doc}
Return a percentile range from an array of values.

## get_dataset_names {doc}
Report available example datasets, useful for reporting issues.

    Requires an internet connection.

    

## get_data_home {doc}
Return a path to the cache directory for example datasets.

    This directory is used by :func:`load_dataset`.

    If the ``data_home`` argument is not provided, it will use a directory
    specified by the `SEABORN_DATA` environment variable (if it exists)
    or otherwise default to an OS-appropriate user cache location.

    

## load_dataset {doc}
Load an example dataset from the online repository (requires internet).

    This function provides quick access to a small number of example datasets
    that are useful for documenting seaborn or generating reproducible examples
    for bug reports. It is not necessary for normal usage.

    Note that some of the datasets have a small amount of preprocessing applied
    to define a proper ordering for categorical variables.

    Use :func:`get_dataset_names` to see a list of available datasets.

    Parameters
    ----------
    name : str
        Name of the dataset (``{name}.csv`` on
        https://github.com/mwaskom/seaborn-data).
    cache : boolean, optional
        If True, try to load from the local cache first, and save to the cache
        if a download is required.
    data_home : string, optional
        The directory in which to cache data; see :func:`get_data_home`.
    kws : keys and values, optional
        Additional keyword arguments are passed to passed through to
        :func:`pandas.read_csv`.

    Returns
    -------
    df : :class:`pandas.DataFrame`
        Tabular data, possibly with some preprocessing applied.

    

## load_dataset#if:isinstance(name, pd.DataFrame) {lead}
A common beginner mistake is to assume that one's personal data needs
to be passed through this function to be usable with seaborn.
Let's provide a more helpful error than you would otherwise get.

## load_dataset#if:name == "tips" {lead}
Set some columns as a categorical type with ordered levels

## axis_ticklabels_overlap {doc}
Return a boolean for whether the list of ticklabels have overlaps.

    Parameters
    ----------
    labels : list of matplotlib ticklabels

    Returns
    -------
    overlap : boolean
        True if any of the labels overlap.

    

## axis_ticklabels_overlap#try/except:RuntimeError/return {lead}
Issue on macos backend raises an error in the above code

## axes_ticklabels_overlap {doc}
Return booleans for whether the x and y ticklabels on an Axes overlap.

    Parameters
    ----------
    ax : matplotlib Axes

    Returns
    -------
    x_overlap, y_overlap : booleans
        True when the labels on that axis overlap.

    

## locator_to_legend_entries {doc}
Return levels and formatted levels for brief numeric legends.

## locator_to_legend_entries#assign:raw_levels~2 {lead}
The locator can return ticks outside the limits, clip them here

## locator_to_legend_entries#call:formatter.set_locs {lead}
TODO: The following two lines should be replaced
once pinned matplotlib>=3.1.0 with:
formatted_levels = formatter.format_ticks(raw_levels)

## relative_luminance {doc}
Calculate the relative luminance of a color according to W3C standards

    Parameters
    ----------
    color : matplotlib color or sequence of matplotlib colors
        Hex code, rgb-tuple, or html color name.

    Returns
    -------
    luminance : float(s) between 0 and 1

    

## to_utf8 {doc}
Return a string representing a Python object.

    Strings (i.e. type ``str``) are returned unchanged.

    Byte strings (i.e. type ``bytes``) are returned as UTF-8-decoded strings.

    For other objects, the method ``__str__()`` is called, and the result is
    returned as a string.

    Parameters
    ----------
    obj : object
        Any Python object

    Returns
    -------
    s : str
        UTF-8-decoded string representation of ``obj``

    

## to_utf8#try/except:AttributeError {trail}
obj is not bytes-like

## _normalize_kwargs {doc}
Wrapper for mpl.cbook.normalize_kwargs that supports <= 3.2.1.

## _check_argument {doc}
Raise if value for param is not in options.

## _assign_default_kwargs {doc}
Assign default kwargs for call_func using values from source_func.

## _assign_default_kwargs#assign:needed {lead}
This exists so that axes-level functions and figure-level functions can
both call a Plotter method while having the default kwargs be defined in
the signature of the axes-level function.
An alternative would be to have a decorator on the method that sets its
defaults based on those defined in the axes-level function.
Then the figure-level function would not need to worry about defaults.
I am not sure which is better.

## adjust_legend_subtitles {doc}

    Make invisible-handle "subtitles" entries look more like titles.

    Note: This function is not part of the public API and may be changed or removed.

    

## adjust_legend_subtitles#assign:font_size {lead}
Legend title not in rcParams until 3.0

## _deprecate_ci {doc}

    Warn on usage of ci= and convert to appropriate errorbar= arg.

    ci was deprecated when errorbar was added in 0.12. It should not be removed
    completely for some time, but it can be moved out of function definitions
    (and extracted from kwargs) after one cycle.

    

## _disable_autolayout {doc}
Context manager for preventing rc-controlled auto-layout behavior.

## _disable_autolayout#assign:orig_val {lead}
This is a workaround for an issue in matplotlib, for details see
https://github.com/mwaskom/seaborn/issues/2914
The only affect of this rcParam is to set the default value for
layout= in plt.figure, so we could just do that instead.
But then we would need to own the complexity of the transition
from tight_layout=True -> layout="tight". This seems easier,
but can be removed when (if) that is simpler on the matplotlib side,
or if the layout algorithms are improved to handle figure legends.
