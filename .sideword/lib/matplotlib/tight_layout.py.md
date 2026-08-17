---
style: numpy
---

## <module> {doc}

This module provides routines to adjust subplot params so that subplots are
nicely fit in the figure. In doing so, only axis labels, tick labels, axes
titles and offsetboxes that are anchored to axes are currently considered.

Internally, it assumes that the margins (left_margin, etc.) which are
differences between ax.get_tightbbox and ax.bbox are independent of axes
position. This may fail if Axes.adjustable is datalim. Also, This will fail
for some cases (for example, left or right margin is affected by xlabel).


## auto_adjust_subplotpars {doc}

    Return a dict of subplot parameters to adjust spacing between subplots
    or ``None`` if resulting axes would have zero height or width.

    Note that this function ignores geometry information of subplot
    itself, but uses what is given by the *nrows_ncols* and *num1num2_list*
    parameters.  Also, the results could be incorrect if some subplots have
    ``adjustable=datalim``.

    Parameters
    ----------
    nrows_ncols : Tuple[int, int]
        Number of rows and number of columns of the grid.
    num1num2_list : List[int]
        List of numbers specifying the area occupied by the subplot
    subplot_list : list of subplots
        List of subplots that will be used to calculate optimal subplot_params.
    pad : float
        Padding between the figure edge and the edges of subplots, as a
        fraction of the font size.
    h_pad, w_pad : float
        Padding (height/width) between edges of adjacent subplots, as a
        fraction of the font size.  Defaults to *pad*.
    rect : Tuple[float, float, float, float]
        [left, bottom, right, top] in normalized (0, 1) figure coordinates.
    

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/call:hspaces[row1 * (cols + 1) + col1].append {lead}
left

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/call:hspaces[row1 * (cols + 1) + (col1 + 1)].append {lead}
right

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/call:vspaces[row1 * cols + col1].append {lead}
top

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/call:vspaces[(row1 + 1) * cols + col1].append {lead}
bottom

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/else/for:row_i in range(row1, row2 + 1)/call:hspaces[row_i * (cols + 1) + col1].append {lead}
left

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/else/for:row_i in range(row1, row2 + 1)/call:hspaces[row_i * (cols + 1) + (col2 + 1)].append {lead}
right

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/else/for:col_i in range(col1, col2 + 1)/call:vspaces[row1 * cols + col_i].append {lead}
top

## auto_adjust_subplotpars#for:subplots, ax_bbox, (num1, num2) in zip(subplot_list, ax_bbox_list, num1num2_list)/if:num2 is None/else/for:col_i in range(col1, col2 + 1)/call:vspaces[(row2 + 1) * cols + col_i].append {lead}
bottom

## auto_adjust_subplotpars#if:not margin_left {lead}
margins can be negative for axes with aspect applied. And we
append + [0] to make minimum margins 0

## auto_adjust_subplotpars#if:cols > 1/assign:h_axes {lead}
axes widths:

## get_renderer#if:fig._cachedRenderer/else/if:canvas and hasattr(canvas, "get_renderer")/else/call:cbook._warn_external {lead}
not sure if this can happen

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
    rect : Tuple[float, float, float, float], optional
        (left, bottom, right, top) rectangle in normalized figure coordinates
        that the whole subplots area (including labels) will fit into.
        Defaults to using the entire figure.

    Returns
    -------
    subplotspec or None
        subplotspec kwargs to be passed to `.Figure.subplots_adjust` or
        None if tight_layout could not be accomplished.

    

## get_tight_layout_figure#assign:subplot_dict {trail}
Multiple axes can share same subplot_interface (e.g.,

## get_tight_layout_figure#assign:subplot_dict {post}
axes_grid1); thus we need to join them together.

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
