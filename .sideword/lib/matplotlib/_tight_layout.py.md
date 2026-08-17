---
style: numpy
---

## <module> {doc}

Routines to adjust subplot params so that subplots are
nicely fit in the figure. In doing so, only axis labels, tick labels, axes
titles and offsetboxes that are anchored to axes are currently considered.

Internally, this module assumes that the margins (left margin, etc.) which are
differences between ``Axes.get_tightbbox`` and ``Axes.bbox`` are independent of
Axes position. This may fail if ``Axes.adjustable`` is ``datalim`` as well as
such cases as when left or right margin are affected by xlabel.


## _auto_adjust_subplotpars {doc}

    Return a dict of subplot parameters to adjust spacing between subplots
    or ``None`` if resulting axes would have zero height or width.

    Note that this function ignores geometry information of subplot itself, but
    uses what is given by the *shape* and *subplot_list* parameters.  Also, the
    results could be incorrect if some subplots have ``adjustable=datalim``.

    Parameters
    ----------
    shape : tuple[int, int]
        Number of rows and columns of the grid.
    span_pairs : list[tuple[slice, slice]]
        List of rowspans and colspans occupied by each subplot.
    subplot_list : list of subplots
        List of subplots that will be used to calculate optimal subplot_params.
    pad : float
        Padding between the figure edge and the edges of subplots, as a
        fraction of the font size.
    h_pad, w_pad : float
        Padding (height/width) between edges of adjacent subplots, as a
        fraction of the font size.  Defaults to *pad*.
    rect : tuple[float, float, float, float]
        [left, bottom, right, top] in normalized (0, 1) figure coordinates.
    

## _auto_adjust_subplotpars#for:subplots, ax_bbox, (rowspan, colspan) in zip( subplot_list, ax_bbox_list, span_pairs)/assign:hspaces[rowspan, colspan.start] {trail}
l

## _auto_adjust_subplotpars#for:subplots, ax_bbox, (rowspan, colspan) in zip( subplot_list, ax_bbox_list, span_pairs)/assign:hspaces[rowspan, colspan.stop] {trail}
r

## _auto_adjust_subplotpars#for:subplots, ax_bbox, (rowspan, colspan) in zip( subplot_list, ax_bbox_list, span_pairs)/assign:vspaces[rowspan.start, colspan] {trail}
t

## _auto_adjust_subplotpars#for:subplots, ax_bbox, (rowspan, colspan) in zip( subplot_list, ax_bbox_list, span_pairs)/assign:vspaces[rowspan.stop, colspan] {trail}
b

## _auto_adjust_subplotpars#if:not margin_left {lead}
margins can be negative for axes with aspect applied, so use max(, 0) to
make them nonnegative.

## _auto_adjust_subplotpars#if:cols > 1/assign:h_axes {lead}
axes widths:

## auto_adjust_subplotpars {doc}

    Return a dict of subplot parameters to adjust spacing between subplots
    or ``None`` if resulting axes would have zero height or width.

    Note that this function ignores geometry information of subplot
    itself, but uses what is given by the *nrows_ncols* and *num1num2_list*
    parameters.  Also, the results could be incorrect if some subplots have
    ``adjustable=datalim``.

    Parameters
    ----------
    nrows_ncols : tuple[int, int]
        Number of rows and number of columns of the grid.
    num1num2_list : list[tuple[int, int]]
        List of numbers specifying the area occupied by the subplot
    subplot_list : list of subplots
        List of subplots that will be used to calculate optimal subplot_params.
    pad : float
        Padding between the figure edge and the edges of subplots, as a
        fraction of the font size.
    h_pad, w_pad : float
        Padding (height/width) between edges of adjacent subplots, as a
        fraction of the font size.  Defaults to *pad*.
    rect : tuple[float, float, float, float]
        [left, bottom, right, top] in normalized (0, 1) figure coordinates.
    

## get_subplotspec_list {doc}

    Return a list of subplotspec from the given list of axes.

    For an instance of axes that does not support subplotspec, None is inserted
    in the list.

    If grid_spec is given, None is inserted for those not from the given
    grid_spec.
    

## get_tight_layout_figure {doc}

    Return subplot parameters for tight-layouted-figure with specified padding.

    Parameters
    ----------
    fig : Figure
    axes_list : list of Axes
    subplotspec_list : list of `.SubplotSpec`
        The subplotspecs of each axes.
    renderer : renderer
    pad : float
        Padding between the figure edge and the edges of subplots, as a
        fraction of the font size.
    h_pad, w_pad : float
        Padding (height/width) between edges of adjacent subplots.  Defaults to
        *pad*.
    rect : tuple[float, float, float, float], optional
        (left, bottom, right, top) rectangle in normalized figure coordinates
        that the whole subplots area (including labels) will fit into.
        Defaults to using the entire figure.

    Returns
    -------
    subplotspec or None
        subplotspec kwargs to be passed to `.Figure.subplots_adjust` or
        None if tight_layout could not be accomplished.
    

## get_tight_layout_figure#assign:ss_to_subplots {lead}
Multiple axes can share same subplotspec (e.g., if using axes_grid1);
we need to group them together.

## get_tight_layout_figure#call:ss_to_subplots.pop/arg:None~1 {trail}
Skip subplotspec == None.

## get_tight_layout_figure#for:ss in ss_to_subplots/assign:rows, cols {lead}
The intent here is to support axes from different gridspecs where
one's nrows (or ncols) is a multiple of the other (e.g. 2 and 4),
but this doesn't actually work because the computed wspace, in
relative-axes-height, corresponds to different physical spacings for
the 2-row grid and the 4-row grid.  Still, this code is left, mostly
for backcompat.

## get_tight_layout_figure#if:rect is not None and kwargs is not None {lead}
kwargs can be none if tight_layout fails...

## get_tight_layout_figure#if:rect is not None and kwargs is not None/assign:left, bottom, right, top {lead}
if rect is given, the whole subplots area (including
labels) will fit into the rect instead of the
figure. Note that the rect argument of
*auto_adjust_subplotpars* specify the area that will be
covered by the total area of axes.bbox. Thus we call
auto_adjust_subplotpars twice, where the second run
with adjusted rect parameters.
