---
style: numpy
---

## _infer_line_data#if:ndims == 1/if:x is not None/else {trail}
Both x & y are None

## _infer_plot_dims {doc}

    Guess what dims to plot if some of the values in dims_plot are None which
    happens when the user has not defined all available ways of visualizing
    the data.

    Parameters
    ----------
    darray : DataArray
        The DataArray to check.
    dims_plot : T_DimsPlot
        Dims defined by the user to plot.
    default_guess : Iterable[str], optional
        Default values and order to retrieve dims if values in dims_plot is
        missing, default: ("x", "hue", "size").
    

## _infer_plot_dims#for:k, v in zip(default_guess, dims_avail) {lead}
If dims_plot[k] isn't defined then fill with one of the available dims:

## _infer_line_data2#assign:dims_plot {lead}
Guess what dims to use if some of the values in plot_dims are None:

## _infer_line_data2#if:darray.ndim > 1 {lead}
If there are more than 1 dimension in the array than stack all the
dimensions so the plotter can plot anything:

## _infer_line_data2#if:darray.ndim > 1/assign:dims_T {lead}
When stacking dims the lines will continue connecting. For floats
this can be solved by adding a nan element inbetween the flattening
points:

## _infer_line_data2#if:darray.ndim > 1/assign:darray~1 {lead}
Lines should never connect to the same coordinate when stacked,
transpose to avoid this as much as possible:

## _infer_line_data2#if:darray.ndim > 1/assign:darray~2 {lead}
Array is now ready to be stacked:

## _infer_line_data2#assign:out~1 {lead}
Broadcast together all the chosen variables:

## plot {lead}
return type is Any due to the many different possibilities

## plot {doc}

    Default plot of DataArray using :py:mod:`matplotlib:matplotlib.pyplot`.

    Calls xarray plotting function based on the dimensions of
    the squeezed DataArray.

    =============== ===========================
    Dimensions      Plotting function
    =============== ===========================
    1               :py:func:`xarray.plot.line`
    2               :py:func:`xarray.plot.pcolormesh`
    Anything else   :py:func:`xarray.plot.hist`
    =============== ===========================

    Parameters
    ----------
    darray : DataArray
    row : Hashable or None, optional
        If passed, make row faceted plots on this dimension name.
    col : Hashable or None, optional
        If passed, make column faceted plots on this dimension name.
    col_wrap : int or None, optional
        Use together with ``col`` to wrap faceted plots.
    ax : matplotlib axes object, optional
        Axes on which to plot. By default, use the current axes.
        Mutually exclusive with ``size``, ``figsize`` and facets.
    hue : Hashable or None, optional
        If passed, make faceted line plots with hue on this dimension name.
    subplot_kws : dict, optional
        Dictionary of keyword arguments for Matplotlib subplots
        (see :py:meth:`matplotlib:matplotlib.figure.Figure.add_subplot`).
    **kwargs : optional
        Additional keyword arguments for Matplotlib.

    See Also
    --------
    xarray.DataArray.squeeze
    

## line~1#param:row {trail}
no wrap -> primitive

## line~1#param:col {trail}
no wrap -> primitive

## line~2#param:row {trail}
wrap -> FacetGrid

## line~3#param:col {trail}
wrap -> FacetGrid

## line~4 {lead}
This function signature should not change so that it can use
matplotlib format strings

## line~4 {doc}

    Line plot of DataArray values.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.plot`.

    Parameters
    ----------
    darray : DataArray
        Either 1D or 2D. If 2D, one of ``hue``, ``x`` or ``y`` must be provided.
    row : Hashable, optional
        If passed, make row faceted plots on this dimension name.
    col : Hashable, optional
        If passed, make column faceted plots on this dimension name.
    figsize : tuple, optional
        A tuple (width, height) of the figure in inches.
        Mutually exclusive with ``size`` and ``ax``.
    aspect : "auto", "equal", scalar or None, optional
        Aspect ratio of plot, so that ``aspect * size`` gives the *width* in
        inches. Only used if a ``size`` is provided.
    size : scalar, optional
        If provided, create a new figure for the plot with the given size:
        *height* (in inches) of each plot. See also: ``aspect``.
    ax : matplotlib axes object, optional
        Axes on which to plot. By default, the current is used.
        Mutually exclusive with ``size`` and ``figsize``.
    hue : Hashable, optional
        Dimension or coordinate for which you want multiple lines plotted.
        If plotting against a 2D coordinate, ``hue`` must be a dimension.
    x, y : Hashable, optional
        Dimension, coordinate or multi-index level for *x*, *y* axis.
        Only one of these may be specified.
        The other will be used for values from the DataArray on which this
        plot method is called.
    xincrease : bool or None, optional
        Should the values on the *x* axis be increasing from left to right?
        if ``None``, use the default for the Matplotlib function.
    yincrease : bool or None, optional
        Should the values on the *y* axis be increasing from top to bottom?
        if ``None``, use the default for the Matplotlib function.
    xscale, yscale : {'linear', 'symlog', 'log', 'logit'}, optional
        Specifies scaling for the *x*- and *y*-axis, respectively.
    xticks, yticks : array-like, optional
        Specify tick locations for *x*- and *y*-axis.
    xlim, ylim : array-like, optional
        Specify *x*- and *y*-axis limits.
    add_legend : bool, default: True
        Add legend with *y* axis coordinates (2D inputs only).
    *args, **kwargs : optional
        Additional arguments to :py:func:`matplotlib:matplotlib.pyplot.plot`.

    Returns
    -------
    primitive : list of Line3D or FacetGrid
        When either col or row is given, returns a FacetGrid, otherwise
        a list of matplotlib Line3D objects.
    

## line~4#if:row or col {lead}
Handle facetgrids first

## line~4#if:ndims == 0 or darray.size == 0/raise:TypeError {lead}
TypeError to be consistent with pandas

## line~4#if:args == () {lead}
The allargs dict passed to _easy_facetgrid above contains args

## line~4#assign:xplt_val, yplt_val, x_suffix, y_suffix, kwargs {lead}
Remove pd.Intervals if contained in xplt.values and/or yplt.values.

## line~4#if:np.issubdtype(xplt.dtype, np.datetime64) {lead}
Rotate dates on xlabels
Do this without calling autofmt_xdate so that x-axes ticks
on other subplots (if any) are not deleted.
https://stackoverflow.com/questions/17430105/autofmt-xdate-deletes-x-axis-labels-of-all-subplots

## step~1#param:row {trail}
no wrap -> primitive

## step~1#param:col {trail}
no wrap -> primitive

## step~2#param:row {trail}
wrap -> FacetGrid

## step~3#param:col {trail}
wrap -> FacetGrid

## step~4 {doc}

    Step plot of DataArray values.

    Similar to :py:func:`matplotlib:matplotlib.pyplot.step`.

    Parameters
    ----------
    where : {'pre', 'post', 'mid'}, default: 'pre'
        Define where the steps should be placed:

        - ``'pre'``: The y value is continued constantly to the left from
          every *x* position, i.e. the interval ``(x[i-1], x[i]]`` has the
          value ``y[i]``.
        - ``'post'``: The y value is continued constantly to the right from
          every *x* position, i.e. the interval ``[x[i], x[i+1])`` has the
          value ``y[i]``.
        - ``'mid'``: Steps occur half-way between the *x* positions.

        Note that this parameter is ignored if one coordinate consists of
        :py:class:`pandas.Interval` values, e.g. as a result of
        :py:func:`xarray.Dataset.groupby_bins`. In this case, the actual
        boundaries of the interval are used.
    drawstyle, ds : str or None, optional
        Additional drawstyle. Only use one of drawstyle and ds.
    row : Hashable, optional
        If passed, make row faceted plots on this dimension name.
    col : Hashable, optional
        If passed, make column faceted plots on this dimension name.
    *args, **kwargs : optional
        Additional arguments for :py:func:`xarray.plot.line`.

    Returns
    -------
    primitive : list of Line3D or FacetGrid
        When either col or row is given, returns a FacetGrid, otherwise
        a list of matplotlib Line3D objects.
    

## hist {doc}

    Histogram of DataArray.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.hist`.

    Plots *N*-dimensional arrays by first flattening the array.

    Parameters
    ----------
    darray : DataArray
        Can have any number of dimensions.
    figsize : Iterable of float, optional
        A tuple (width, height) of the figure in inches.
        Mutually exclusive with ``size`` and ``ax``.
    aspect : "auto", "equal", scalar or None, optional
        Aspect ratio of plot, so that ``aspect * size`` gives the *width* in
        inches. Only used if a ``size`` is provided.
    size : scalar, optional
        If provided, create a new figure for the plot with the given size:
        *height* (in inches) of each plot. See also: ``aspect``.
    ax : matplotlib axes object, optional
        Axes on which to plot. By default, use the current axes.
        Mutually exclusive with ``size`` and ``figsize``.
    xincrease : bool or None, optional
        Should the values on the *x* axis be increasing from left to right?
        if ``None``, use the default for the Matplotlib function.
    yincrease : bool or None, optional
        Should the values on the *y* axis be increasing from top to bottom?
        if ``None``, use the default for the Matplotlib function.
    xscale, yscale : {'linear', 'symlog', 'log', 'logit'}, optional
        Specifies scaling for the *x*- and *y*-axis, respectively.
    xticks, yticks : array-like, optional
        Specify tick locations for *x*- and *y*-axis.
    xlim, ylim : array-like, optional
        Specify *x*- and *y*-axis limits.
    **kwargs : optional
        Additional keyword arguments to :py:func:`matplotlib:matplotlib.pyplot.hist`.

    

## hist#if:darray.ndim == 0 or darray.size == 0/raise:TypeError {lead}
TypeError to be consistent with pandas

## _plot1d {doc}
Decorator for common 1d plotting logic.

## _plot1d#assign:plotfunc.__doc__ {lead}
Build on the original docstring

## _plot1d.newplotfunc#returns {post}
All 1d plots in xarray share this function signature.
Method signature below should be consistent.

## _plot1d.newplotfunc#if:row or col {lead}
Handle facetgrids first

## _plot1d.newplotfunc#if:darray.ndim == 0 or darray.size == 0/raise:TypeError {lead}
TypeError to be consistent with pandas

## _plot1d.newplotfunc#if:args == () {lead}
The allargs dict passed to _easy_facetgrid above contains args

## _plot1d.newplotfunc#if:args/assign:msg {lead}
TODO: Deprecated since 2022.10:

## _plot1d.newplotfunc#assign:dims_plot {lead}
Get data to plot:

## _plot1d.newplotfunc#assign:hueplt_norm {lead}
Handle size and hue:

## _plot1d.newplotfunc#if:hueplt_norm.data is not None/if:not hueplt_norm.data_is_numeric/call:cbar_kwargs.update {lead}
Map hue values back to its original value:

## _plot1d.newplotfunc#if:hueplt_norm.data is not None/if:not cmap_params_subset {lead}
subset that can be passed to scatter, hist2d

## _plot1d.newplotfunc#if:z is not None/assign:plt {lead}
Using 30, 30 minimizes rotation of the plot. Making it easier to
build on your intuition from 2D plots:

## _plot1d.newplotfunc#if:z is not None/if:Version(plt.matplotlib.__version__) < Version("3.5.0")/else/call:ax.view_init {lead}
https://github.com/matplotlib/matplotlib/pull/19873

## _plot1d#del:newplotfunc.__wrapped__ {lead}
we want to actually expose the signature of newplotfunc
and not the copied **kwargs from the plotfunc which
functools.wraps adds, so delete the wrapped attr

## _add_labels#assign:add_labels {lead}
Set x, y, z labels:

## _add_labels#for:axis, add_label, darray, suffix, rotate_label in zip( ("x", "y", "z"), add_labels, darrays, suffixes, rotate_labels )/if:rotate_label and np.issubdtype(darray.dtype, np.datetime64)/for:labels in getattr(ax, f"get_{axis}ticklabels")() {lead}
Rotate dates on xlabels
Do this without calling autofmt_xdate so that x-axes ticks
on other subplots (if any) are not deleted.
https://stackoverflow.com/questions/17430105/autofmt-xdate-deletes-x-axis-labels-of-all-subplots

## scatter~1#param:row {trail}
no wrap -> primitive

## scatter~1#param:col {trail}
no wrap -> primitive

## scatter~2#param:col {trail}
wrap -> FacetGrid

## scatter~3#param:row {trail}
wrap -> FacetGrid

## scatter~4 {doc}
Scatter variables against each other.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.scatter`.
    

## scatter~4#call:kwargs.update {lead}
Add a white border to make it easier seeing overlapping markers:

## scatter~4#if:Version(plt.matplotlib.__version__) < Version("3.5.0")/assign:axis_order {lead}
Plot the data. 3d plots has the z value in upward direction
instead of y. To make jumping between 2d and 3d easy and intuitive
switch the order so that z is shown in the depthwise direction:

## scatter~4#if:Version(plt.matplotlib.__version__) < Version("3.5.0")/else/assign:axis_order {lead}
Switching axis order not needed in 3.5.0, can also simplify the code
that uses axis_order:
https://github.com/matplotlib/matplotlib/pull/19873

## _plot2d {doc}
Decorator for common 2d plotting logic.

## _plot2d#assign:plotfunc.__doc__ {lead}
Build on the original docstring

## _plot2d.newplotfunc#returns {post}
All 2d plots in xarray share this function signature.

## _plot2d.newplotfunc#if:args/assign:msg {lead}
TODO: Deprecated since 2022.10:

## _plot2d.newplotfunc#if:add_colorbar is None {lead}
Decide on a default for the colorbar before facetgrids

## _plot2d.newplotfunc#if:imshow_rgb~1/assign:add_colorbar {lead}
Don't add a colorbar when showing an image with explicit colors

## _plot2d.newplotfunc#if:imshow_rgb~1/if:robust or vmax is not None or vmin is not None {lead}
Matplotlib does not support normalising RGB data, so do it here.
See eg. https://github.com/matplotlib/matplotlib/pull/10220

## _plot2d.newplotfunc#if:plotfunc.__name__ == "surface" and not kwargs.get("_is_facetgrid", False)/if:ax is None/import:mpl_toolkits.mplot3d {lead}
TODO: Importing Axes3D is no longer necessary in matplotlib >= 3.2.
Remove when minimum requirement of matplotlib is 3.2:

## _plot2d.newplotfunc#if:plotfunc.__name__ == "surface" and not kwargs.get("_is_facetgrid", False)/if:ax is None/del:Axes3D {lead}
delete so it does not end up in locals()

## _plot2d.newplotfunc#if:plotfunc.__name__ == "surface" and not kwargs.get("_is_facetgrid", False)/if:ax is None/assign:subplot_kws["projection"] {lead}
Need to create a "3d" Axes instance for surface plots

## _plot2d.newplotfunc#if:plotfunc.__name__ == "surface" and not kwargs.get("_is_facetgrid", False)/assign:sharex {lead}
In facet grids, shared axis labels don't make sense for surface plots

## _plot2d.newplotfunc#if:row or col {lead}
Handle facetgrids first

## _plot2d.newplotfunc#if:row or col/assign:allargs["plotfunc"] {lead}
Need the decorated plotting function

## _plot2d.newplotfunc#if:darray.ndim == 0 or darray.size == 0/raise:TypeError {lead}
TypeError to be consistent with pandas

## _plot2d.newplotfunc#if:xval.ndim > 1 or yval.ndim > 1 or plotfunc.__name__ == "surface"/assign:xval {lead}
Passing 2d coordinate values, need to ensure they are transposed the same
way as darray.
Also surface plots always need 2d coordinates

## _plot2d.newplotfunc#if:imshow_rgb~2 {lead}
May need to transpose for correct x, y labels
xlab may be the name of a coord, we have to check for dim names

## _plot2d.newplotfunc#if:imshow_rgb~2/assign:yx_dims {lead}
For RGB[A] images, matplotlib requires the color dimension
to be last.  In Xarray the order should be unimportant, so
we transpose to (y, x, color) to make this work.

## _plot2d.newplotfunc#assign:xvalnp {lead}
better to pass the ndarrays directly to plotting functions

## _plot2d.newplotfunc#assign:zval {lead}
Pass the data as a masked ndarray too

## _plot2d.newplotfunc#assign:xplt, xlab_extra {lead}
Replace pd.Intervals if contained in xval or yval.

## _plot2d.newplotfunc#if:"contour" in plotfunc.__name__/assign:kwargs["extend"] {lead}
extend is a keyword argument only for contour and contourf, but
passing it to the colorbar is sufficient for imshow and
pcolormesh

## _plot2d.newplotfunc#if:"contour" in plotfunc.__name__/if:isinstance(colors, str) {lead}
if colors == a single color, matplotlib draws dashed negative
contours. we lose this feature if we pass cmap and not colors

## _plot2d.newplotfunc#if:"imshow" == plotfunc.__name__ and isinstance(aspect, str)/raise:ValueError {lead}
forbid usage of mpl strings

## _plot2d.newplotfunc#if:add_labels {lead}
Label the plot with metadata

## _plot2d.newplotfunc#if:add_colorbar/elif:cbar_ax is not None or cbar_kwargs/raise:ValueError {lead}
inform the user about keywords which aren't used

## _plot2d.newplotfunc#if:"origin" in kwargs {lead}
origin kwarg overrides yincrease

## _plot2d.newplotfunc#if:np.issubdtype(xplt.dtype, np.datetime64) {lead}
Rotate dates on xlabels
Do this without calling autofmt_xdate so that x-axes ticks
on other subplots (if any) are not deleted.
https://stackoverflow.com/questions/17430105/autofmt-xdate-deletes-x-axis-labels-of-all-subplots

## _plot2d#del:newplotfunc.__wrapped__ {lead}
we want to actually expose the signature of newplotfunc
and not the copied **kwargs from the plotfunc which
functools.wraps adds, so delete the wrapped attr

## imshow~1#param:row {trail}
no wrap -> primitive

## imshow~1#param:col {trail}
no wrap -> primitive

## imshow~2#param:col {trail}
wrap -> FacetGrid

## imshow~3#param:row {trail}
wrap -> FacetGrid

## imshow~4 {doc}

    Image plot of 2D DataArray.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.imshow`.

    While other plot methods require the DataArray to be strictly
    two-dimensional, ``imshow`` also accepts a 3D array where some
    dimension can be interpreted as RGB or RGBA color channels and
    allows this dimension to be specified via the kwarg ``rgb=``.

    Unlike :py:func:`matplotlib:matplotlib.pyplot.imshow`, which ignores ``vmin``/``vmax``
    for RGB(A) data,
    xarray *will* use ``vmin`` and ``vmax`` for RGB(A) data
    by applying a single scaling factor and offset to all bands.
    Passing  ``robust=True`` infers ``vmin`` and ``vmax``
    :ref:`in the usual way <robust-plotting>`.
    Additionally the y-axis is not inverted by default, you can
    restore the matplotlib behavior by setting `yincrease=False`.

    .. note::
        This function needs uniformly spaced coordinates to
        properly label the axes. Call :py:meth:`DataArray.plot` to check.

    The pixels are centered on the coordinates. For example, if the coordinate
    value is 3.2, then the pixels for those coordinates will be centered on 3.2.
    

## imshow._center_pixels {doc}
Center the pixels on the coordinates.

## imshow._center_pixels#if:np.issubdtype(x.dtype, str)/return {lead}
When using strings as inputs imshow converts it to
integers. Choose extent values which puts the indices in
in the center of the pixels:

## imshow._center_pixels#try/assign:xstep {lead}
Center the pixels assuming uniform spacing:

## imshow._center_pixels#try/except:IndexError/assign:xstep {lead}
Arbitrary default value, similar to matplotlib behaviour:

## imshow~4#assign:left, right {lead}
Center the pixels:

## imshow~4#if:not hasattr(ax, "projection")/assign:defaults["aspect"] {lead}
not for cartopy geoaxes

## imshow~4#call:defaults.update {lead}
Allow user to override these defaults

## imshow~4#if:z.ndim == 3/if:z.shape[-1] == 3 {lead}
matplotlib imshow uses black for missing data, but Xarray makes
missing data transparent.  We therefore add an alpha channel if
there isn't one, and set it to transparent where data is masked.

## imshow~4#for:axis, v in [("x", x), ("y", y)] {lead}
If x or y are strings the ticklabels have been replaced with
integer indices. Replace them back to strings:

## contour~1#param:row {trail}
no wrap -> primitive

## contour~1#param:col {trail}
no wrap -> primitive

## contour~2#param:col {trail}
wrap -> FacetGrid

## contour~3#param:row {trail}
wrap -> FacetGrid

## contour~4 {doc}

    Contour plot of 2D DataArray.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.contour`.
    

## contourf~1#param:row {trail}
no wrap -> primitive

## contourf~1#param:col {trail}
no wrap -> primitive

## contourf~2#param:col {trail}
wrap -> FacetGrid

## contourf~3#param:row {trail}
wrap -> FacetGrid

## contourf~4 {doc}

    Filled contour plot of 2D DataArray.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.contourf`.
    

## pcolormesh~1#param:row {trail}
no wrap -> primitive

## pcolormesh~1#param:col {trail}
no wrap -> primitive

## pcolormesh~2#param:col {trail}
wrap -> FacetGrid

## pcolormesh~3#param:row {trail}
wrap -> FacetGrid

## pcolormesh~4 {doc}

    Pseudocolor plot of 2D DataArray.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.pcolormesh`.
    

## pcolormesh~4#assign:x {lead}
decide on a default for infer_intervals (GH781)

## pcolormesh~4#if:infer_intervals and not np.issubdtype(x.dtype, str) and ( (np.shape(x)[0] == np.shape(z)[1]) or ((x.ndim > 1) and (np.shape(x)[1] == np.shape(z)[1])) )/if:len(x.shape) == 1/else/assign:x~1 {lead}
we have to infer the intervals on both axes

## pcolormesh~4#if:infer_intervals and not np.issubdtype(y.dtype, str) and (np.shape(y)[0] == np.shape(z)[0])/if:len(y.shape) == 1/else/assign:y~1 {lead}
we have to infer the intervals on both axes

## pcolormesh~4#if:not hasattr(ax, "projection") and x.ndim == 1 and y.ndim == 1 {lead}
by default, pcolormesh picks "round" values for bounds
this results in ugly looking plots with lots of surrounding whitespace

## pcolormesh~4#if:not hasattr(ax, "projection") and x.ndim == 1 and y.ndim == 1/call:ax.set_xlim {lead}
not a cartopy geoaxis

## surface~1#param:row {trail}
no wrap -> primitive

## surface~1#param:col {trail}
no wrap -> primitive

## surface~2#param:col {trail}
wrap -> FacetGrid

## surface~3#param:row {trail}
wrap -> FacetGrid

## surface~4 {doc}

    Surface plot of 2D DataArray.

    Wraps :py:meth:`matplotlib:mpl_toolkits.mplot3d.axes3d.Axes3D.plot_surface`.
    
