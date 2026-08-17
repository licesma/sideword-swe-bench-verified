---
style: numpy
---

## <module> {doc}

Use this module directly:
    import xarray.plot as xplt

Or use the methods on a DataArray or Dataset:
    DataArray.plot._____
    Dataset.plot._____


## _infer_line_data#if:ndims == 1/if:x is not None/else {trail}
Both x & y are None

## plot {doc}

    Default plot of DataArray using matplotlib.pyplot.

    Calls xarray plotting function based on the dimensions of
    darray.squeeze()

    =============== ===========================
    Dimensions      Plotting function
    --------------- ---------------------------
    1               :py:func:`xarray.plot.line`
    2               :py:func:`xarray.plot.pcolormesh`
    Anything else   :py:func:`xarray.plot.hist`
    =============== ===========================

    Parameters
    ----------
    darray : DataArray
    row : str, optional
        If passed, make row faceted plots on this dimension name
    col : str, optional
        If passed, make column faceted plots on this dimension name
    hue : str, optional
        If passed, make faceted line plots with hue on this dimension name
    col_wrap : int, optional
        Use together with ``col`` to wrap faceted plots
    ax : matplotlib.axes.Axes, optional
        If None, uses the current axis. Not applicable when using facets.
    rtol : float, optional
        Relative tolerance used to determine if the indexes
        are uniformly spaced. Usually a small positive number.
    subplot_kws : dict, optional
        Dictionary of keyword arguments for matplotlib subplots.
    **kwargs : optional
        Additional keyword arguments to matplotlib

    

## line {lead}
This function signature should not change so that it can use
matplotlib format strings

## line {doc}

    Line plot of DataArray index against values

    Wraps :func:`matplotlib:matplotlib.pyplot.plot`

    Parameters
    ----------
    darray : DataArray
        Must be 1 dimensional
    figsize : tuple, optional
        A tuple (width, height) of the figure in inches.
        Mutually exclusive with ``size`` and ``ax``.
    aspect : scalar, optional
        Aspect ratio of plot, so that ``aspect * size`` gives the width in
        inches. Only used if a ``size`` is provided.
    size : scalar, optional
        If provided, create a new figure for the plot with the given size.
        Height (in inches) of each plot. See also: ``aspect``.
    ax : matplotlib axes object, optional
        Axis on which to plot this figure. By default, use the current axis.
        Mutually exclusive with ``size`` and ``figsize``.
    hue : string, optional
        Dimension or coordinate for which you want multiple lines plotted.
        If plotting against a 2D coordinate, ``hue`` must be a dimension.
    x, y : string, optional
        Dimension, coordinate or MultiIndex level for x, y axis.
        Only one of these may be specified.
        The other coordinate plots values from the DataArray on which this
        plot method is called.
    xscale, yscale : 'linear', 'symlog', 'log', 'logit', optional
        Specifies scaling for the x- and y-axes respectively
    xticks, yticks : Specify tick locations for x- and y-axes
    xlim, ylim : Specify x- and y-axes limits
    xincrease : None, True, or False, optional
        Should the values on the x axes be increasing from left to right?
        if None, use the default for the matplotlib function.
    yincrease : None, True, or False, optional
        Should the values on the y axes be increasing from top to bottom?
        if None, use the default for the matplotlib function.
    add_legend : bool, optional
        Add legend with y axis coordinates (2D inputs only).
    *args, **kwargs : optional
        Additional arguments to matplotlib.pyplot.plot
    

## line#if:row or col {lead}
Handle facetgrids first

## line#if:args == () {lead}
The allargs dict passed to _easy_facetgrid above contains args

## line#assign:xplt_val, yplt_val, xlabel, ylabel, kwargs {lead}
Remove pd.Intervals if contained in xplt.values and/or yplt.values.

## line#if:np.issubdtype(xplt.dtype, np.datetime64) {lead}
Rotate dates on xlabels
Do this without calling autofmt_xdate so that x-axes ticks
on other subplots (if any) are not deleted.
https://stackoverflow.com/questions/17430105/autofmt-xdate-deletes-x-axis-labels-of-all-subplots

## step {doc}

    Step plot of DataArray index against values

    Similar to :func:`matplotlib:matplotlib.pyplot.step`

    Parameters
    ----------
    where : {"pre", "post", "mid"}, default: "pre"
        Define where the steps should be placed:

        - "pre": The y value is continued constantly to the left from
          every *x* position, i.e. the interval ``(x[i-1], x[i]]`` has the
          value ``y[i]``.
        - "post": The y value is continued constantly to the right from
          every *x* position, i.e. the interval ``[x[i], x[i+1])`` has the
          value ``y[i]``.
        - "mid": Steps occur half-way between the *x* positions.

        Note that this parameter is ignored if one coordinate consists of
        :py:func:`pandas.Interval` values, e.g. as a result of
        :py:func:`xarray.Dataset.groupby_bins`. In this case, the actual
        boundaries of the interval are used.

    *args, **kwargs : optional
        Additional arguments following :py:func:`xarray.plot.line`
    

## hist {doc}

    Histogram of DataArray

    Wraps :func:`matplotlib:matplotlib.pyplot.hist`

    Plots N dimensional arrays by first flattening the array.

    Parameters
    ----------
    darray : DataArray
        Can be any dimension
    figsize : tuple, optional
        A tuple (width, height) of the figure in inches.
        Mutually exclusive with ``size`` and ``ax``.
    aspect : scalar, optional
        Aspect ratio of plot, so that ``aspect * size`` gives the width in
        inches. Only used if a ``size`` is provided.
    size : scalar, optional
        If provided, create a new figure for the plot with the given size.
        Height (in inches) of each plot. See also: ``aspect``.
    ax : matplotlib.axes.Axes, optional
        Axis on which to plot this figure. By default, use the current axis.
        Mutually exclusive with ``size`` and ``figsize``.
    **kwargs : optional
        Additional keyword arguments to matplotlib.pyplot.hist

    

## _PlotMethods {lead}
MUST run before any 2d plotting functions are defined since
_plot2d decorator adds them as methods here.

## _PlotMethods {doc}

    Enables use of xarray.plot functions as attributes on a DataArray.
    For example, DataArray.plot.imshow
    

## _PlotMethods#assign:__doc__ {lead}
we can't use functools.wraps here since that also modifies the name / qualname

## _plot2d {doc}

    Decorator for common 2d plotting logic

    Also adds the 2d plot method to class _PlotMethods
    

## _plot2d#assign:plotfunc.__doc__ {lead}
Build on the original docstring

## _plot2d.newplotfunc#param:kwargs {post}
All 2d plots in xarray share this function signature.
Method signature below should be consistent.

## _plot2d.newplotfunc#if:add_colorbar is None {lead}
Decide on a default for the colorbar before facetgrids

## _plot2d.newplotfunc#if:imshow_rgb~1/assign:add_colorbar {lead}
Don't add a colorbar when showing an image with explicit colors

## _plot2d.newplotfunc#if:imshow_rgb~1/if:robust or vmax is not None or vmin is not None {lead}
Matplotlib does not support normalising RGB data, so do it here.
See eg. https://github.com/matplotlib/matplotlib/pull/10220

## _plot2d.newplotfunc#if:row or col {lead}
Handle facetgrids first

## _plot2d.newplotfunc#if:row or col/assign:allargs["plotfunc"] {lead}
Need the decorated plotting function

## _plot2d.newplotfunc#assign:xval {lead}
better to pass the ndarrays directly to plotting functions

## _plot2d.newplotfunc#if:xval.ndim < yval.ndim {lead}
check if we need to broadcast one dimension

## _plot2d.newplotfunc#if:imshow_rgb~2 {lead}
May need to transpose for correct x, y labels
xlab may be the name of a coord, we have to check for dim names

## _plot2d.newplotfunc#if:imshow_rgb~2/assign:yx_dims {lead}
For RGB[A] images, matplotlib requires the color dimension
to be last.  In Xarray the order should be unimportant, so
we transpose to (y, x, color) to make this work.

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

## _plot2d.plotmethod#decorator:functools.wraps {lead}
For use as DataArray.plot.plotmethod

## _plot2d.plotmethod {doc}

        The method should have the same signature as the function.

        This just makes the method work on Plotmethods objects,
        and passes all the other arguments straight through.
        

## _plot2d#call:setattr {lead}
Add to class _PlotMethods

## imshow#try~1 {lead}
Centering the pixels- Assumes uniform spacing

## imshow#try~1/except:IndexError/assign:xstep {lead}
Arbitrary default value, similar to matplotlib behaviour

## imshow#if:not hasattr(ax, "projection")/assign:defaults["aspect"] {lead}
not for cartopy geoaxes

## imshow#call:defaults.update {lead}
Allow user to override these defaults

## imshow#if:z.ndim == 3/if:z.shape[-1] == 3 {lead}
matplotlib imshow uses black for missing data, but Xarray makes
missing data transparent.  We therefore add an alpha channel if
there isn't one, and set it to transparent where data is masked.

## pcolormesh#assign:x {lead}
decide on a default for infer_intervals (GH781)

## pcolormesh#if:infer_intervals and ( (np.shape(x)[0] == np.shape(z)[1]) or ((x.ndim > 1) and (np.shape(x)[1] == np.shape(z)[1])) )/if:len(x.shape) == 1/else/assign:x~1 {lead}
we have to infer the intervals on both axes

## pcolormesh#if:infer_intervals and (np.shape(y)[0] == np.shape(z)[0])/if:len(y.shape) == 1/else/assign:y~1 {lead}
we have to infer the intervals on both axes

## pcolormesh#if:not hasattr(ax, "projection") and x.ndim == 1 and y.ndim == 1 {lead}
by default, pcolormesh picks "round" values for bounds
this results in ugly looking plots with lots of surrounding whitespace

## pcolormesh#if:not hasattr(ax, "projection") and x.ndim == 1 and y.ndim == 1/call:ax.set_xlim {lead}
not a cartopy geoaxis
