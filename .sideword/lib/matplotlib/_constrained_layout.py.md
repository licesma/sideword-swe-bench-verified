---
style: numpy
---

## <module> {doc}

Adjust subplot layouts so that there are no overlapping axes or axes
decorations.  All axes decorations are dealt with (labels, ticks, titles,
ticklabels) and some dependent artists are also dealt with (colorbar,
suptitle).

Layout is done via `~matplotlib.gridspec`, with one constraint per gridspec,
so it is possible to have overlapping axes if the gridspecs overlap (i.e.
using `~matplotlib.gridspec.GridSpecFromSubplotSpec`).  Axes placed using
``figure.subplots()`` or ``figure.add_subplots()`` will participate in the
layout.  Axes manually placed via ``figure.add_axes()`` will not.

See Tutorial: :doc:`/tutorials/intermediate/constrainedlayout_guide`

General idea:
-------------

First, a figure has a gridspec that divides the figure into nrows and ncols,
with heights and widths set by ``height_ratios`` and ``width_ratios``,
often just set to 1 for an equal grid.

Subplotspecs that are derived from this gridspec can contain either a
``SubPanel``, a ``GridSpecFromSubplotSpec``, or an ``Axes``.  The ``SubPanel``
and ``GridSpecFromSubplotSpec`` are dealt with recursively and each contain an
analogous layout.

Each ``GridSpec`` has a ``_layoutgrid`` attached to it.  The ``_layoutgrid``
has the same logical layout as the ``GridSpec``.   Each row of the grid spec
has a top and bottom "margin" and each column has a left and right "margin".
The "inner" height of each row is constrained to be the same (or as modified
by ``height_ratio``), and the "inner" width of each column is
constrained to be the same (as modified by ``width_ratio``), where "inner"
is the width or height of each column/row minus the size of the margins.

Then the size of the margins for each row and column are determined as the
max width of the decorators on each axes that has decorators in that margin.
For instance, a normal axes would have a left margin that includes the
left ticklabels, and the ylabel if it exists.  The right margin may include a
colorbar, the bottom margin the xaxis decorations, and the top margin the
title.

With these constraints, the solver then finds appropriate bounds for the
columns and rows.  It's possible that the margins take up the whole figure,
in which case the algorithm is not applied and a warning is raised.

See the tutorial doc:`/tutorials/intermediate/constrainedlayout_guide`
for more discussion of the algorithm with examples.


## do_constrained_layout {lead}
\#####################################################

## do_constrained_layout {doc}

    Do the constrained_layout.  Called at draw time in
     ``figure.constrained_layout()``

    Parameters
    ----------
    fig : Figure
        ``Figure`` instance to do the layout in.

    renderer : Renderer
        Renderer to use.

    h_pad, w_pad : float
      Padding around the axes elements in figure-normalized units.

    hspace, wspace : float
       Fraction of the figure to dedicate to space between the
       axes.  These are evenly spread between the gaps between the axes.
       A value of 0.2 for a three-column layout would have a space
       of 0.1 of the figure width between each column.
       If h/wspace < h/w_pad, then the pads are used instead.

    rect : tuple of 4 floats
        Rectangle in figure coordinates to perform constrained layout in
        [left, bottom, width, height], each from 0-1.

    compress : bool
        Whether to shift Axes so that white space in between them is
        removed. This is useful for simple grids of fixed-aspect Axes (e.g.
        a grid of images).

    Returns
    -------
    layoutgrid : private debugging structure
    

## do_constrained_layout#assign:layoutgrids {lead}
make layoutgrid tree...

## do_constrained_layout#for:_ in range(2)/call:make_layout_margins {lead~1}
do the algorithm twice.  This has to be done because decorations
change size after the first re-position (i.e. x/yticklabels get
larger/smaller).  This second reposition tends to be much milder,
so doing twice makes things work OK.

## do_constrained_layout#for:_ in range(2)/call:make_layout_margins {lead~2}
make margins for all the axes and subfigures in the
figure.  Add margins for colorbars...

## do_constrained_layout#for:_ in range(2)/call:match_submerged_margins {lead}
if a layout is such that a columns (or rows) margin has no
constraints, we need to make all such instances in the grid
match in margin size.

## do_constrained_layout#for:_ in range(2)/call:layoutgrids[fig].update_variables {lead}
update all the variables in the layout.

## make_layoutgrids {doc}

    Make the layoutgrid tree.

    (Sub)Figures get a layoutgrid so we can have figure margins.

    Gridspecs that are attached to axes get a layoutgrid so axes
    can have margins.
    

## make_layoutgrids#if:not hasattr(fig, '_parent')/assign:layoutgrids[fig] {lead}
top figure;  pass rect as parent to allow user-specified
margins

## make_layoutgrids#if:not hasattr(fig, '_parent')/else/assign:gs {lead}
subfigure

## make_layoutgrids#if:not hasattr(fig, '_parent')/else/assign:layoutgrids {lead}
it is possible the gridspec containing this subfigure hasn't
been added to the tree yet:

## make_layoutgrids#if:not hasattr(fig, '_parent')/else/assign:parentlb {lead}
add the layoutgrid for the subfigure:

## make_layoutgrids#for:sfig in fig.subfigs {lead}
recursively do all subfigures in this figure...

## make_layoutgrids#for:ax in fig._localaxes {lead}
for each axes at the local level add its gridspec:

## make_layoutgrids_gs {doc}

    Make the layoutgrid for a gridspec (and anything nested in the gridspec)
    

## make_layoutgrids_gs#assign:layoutgrids['hasgrids'] {lead}
in order to do constrained_layout there has to be at least *one*
gridspec in the tree:

## make_layoutgrids_gs#if:not hasattr(gs, '_subplot_spec')/assign:parent {lead}
normal gridspec

## make_layoutgrids_gs#if:not hasattr(gs, '_subplot_spec')/else/assign:subplot_spec {lead}
this is a gridspecfromsubplotspec:

## make_layoutgrids_gs#if:not hasattr(gs, '_subplot_spec')/else/if:parentgs not in layoutgrids {lead}
if a nested gridspec it is possible the parent is not in there yet:

## make_layoutgrids_gs#if:not hasattr(gs, '_subplot_spec')/else/assign:rep {lead}
gridspecfromsubplotspec need an outer container:
get a unique representation:

## check_no_collapsed_axes {doc}

    Check that no axes have collapsed to zero size.
    

## check_no_collapsed_axes#for:ax in fig.axes/if:gs in layoutgrids {trail}
also implies gs is not None.

## get_margin_from_padding#assign:margin {lead}
there are two margins for each direction.  The "cb"
margins are for pads and colorbars, the non-"cb" are
for the axes decorations (labels etc).

## make_layout_margins {doc}

    For each axes, make a margin between the *pos* layoutbox and the
    *axes* layoutbox be a minimum size that can accommodate the
    decorations on the axis.

    Then make room for colorbars.
    

## make_layout_margins#for:sfig in fig.subfigs {trail}
recursively make child panel margins

## make_layout_margins#for:ax in fig._localaxes/assign:margin['left'] {lead}
the margin is the distance between the bounding box of the axes
and its position (plus the padding from above)

## make_layout_margins#for:ax in fig._localaxes/assign:margin['bottom'] {lead}
remember that rows are ordered from top:

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars {lead}
make margin for colorbars.  These margins go in the
padding margin, versus the margin for axes decorators.

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars/assign:pad {lead}
note pad is a fraction of the parent width...

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars/assign:cbp_rspan, cbp_cspan {lead}
colorbars can be child of more than one subplot spec:

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars/if:loc == 'right'/if:cbp_cspan.stop == ss.colspan.stop/assign:margin['rightcb'] {lead}
only increase if the colorbar is on the right edge

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars/if:loc == 'right'/elif:loc == 'left'/if:cbp_cspan.start == ss.colspan.start/assign:margin['leftcb'] {lead}
only increase if the colorbar is on the left edge

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars/if:loc in ['top', 'bottom'] {lead}
If the colorbars are wider than the parent box in the
cross direction

## make_layout_margins#for:ax in fig._localaxes/for:cbax in ax._colorbars/if:loc in ['left', 'right'] {lead}
or taller:

## make_layout_margins#for:ax in fig._localaxes/call:layoutgrids[gs].edit_outer_margin_mins {lead}
pass the new margins down to the layout grid for the solution...

## make_layout_margins#for:leg in fig.legends {lead}
make margins for figure-level legends:

## make_margin_suptitles#param:layoutgrids {post}
Figure out how large the suptitle is and make the
top level figure margin larger.

## make_margin_suptitles#assign:padbox~1 {lead}
get the h_pad and w_pad as distances in the local subfigure coordinates:

## match_submerged_margins {doc}

    Make the margins that are submerged inside an Axes the same size.

    This allows axes that span two columns (or rows) that are offset
    from one another to have the same size.

    This gives the proper layout for something like::
        fig = plt.figure(constrained_layout=True)
        axs = fig.subplot_mosaic("AAAB\nCCDD")

    Without this routine, the axes D will be wider than C, because the
    margin width between the two columns in C has no width by default,
    whereas the margins between the two columns of D are set by the
    width of the margin between A and B. However, obviously the user would
    like C and D to be the same size, so we need to add constraints to these
    "submerged" margins.

    This routine makes all the interior margins the same, and the spacing
    between the three columns in A and the two column in C are all set to the
    margins between the two columns of D.

    See test_constrained_layout::test_constrained_layout12 for an example.
    

## match_submerged_margins#for:ax1 in axs/if:len(ss1.colspan) > 1 {lead}
interior columns:

## match_submerged_margins#for:ax1 in axs/if:len(ss1.rowspan) > 1 {lead}
interior rows:

## get_cb_parent_spans {doc}

    Figure out which subplotspecs this colorbar belongs to:
    

## get_pos_and_bbox {doc}

    Get the position and the bbox for the axes.

    Parameters
    ----------
    ax
    renderer

    Returns
    -------
    pos : Bbox
        Position in figure coordinates.
    bbox : Bbox
        Tight bounding box in figure coordinates.
    

## get_pos_and_bbox#assign:pos~2 {lead}
pos is in panel co-ords, but we need in figure for the layout

## reposition_axes {doc}

    Reposition all the axes based on the new inner bounding box.
    

## reposition_axes#for:ax in fig._localaxes/assign:ss {lead}
grid bbox is in Figure coordinates, but we specify in panel
coordinates...

## reposition_axes#for:ax in fig._localaxes/assign:newbbox {lead}
transform from figure to panel for set_position:

## reposition_axes#for:ax in fig._localaxes/assign:offset {lead}
move the colorbars:
we need to keep track of oldw and oldh if there is more than
one colorbar:

## reposition_colorbar {doc}

    Place the colorbar in its new place.

    Parameters
    ----------
    cbax : Axes
        Axes for the colorbar

    renderer :
    w_pad, h_pad : float
        width and height padding (in fraction of figure)
    hspace, wspace : float
        width and height padding as fraction of figure size divided by
        number of  columns or rows
    margin : array-like
        offset the colorbar needs to be pushed to in order to
        account for multiple colorbars
    

## reposition_colorbar#assign:cbpad {lead}
Colorbar gets put at extreme edge of outer bbox of the subplotspec
It needs to be moved in by: 1) a pad 2) its "margin" 3) by
any colorbars already added at this location:

## reposition_colorbar#if:location in ('left', 'right')/assign:pbcb {lead}
fraction and shrink are fractions of parent

## reposition_colorbar#if:location in ('left', 'right')/if:location == 'right' {lead}
The colorbar is at the left side of the parent.  Need
to translate to right (or left)

## reposition_colorbar#if:location in ('left', 'right')/if:location == 'right'/else/assign:dx~1 {trail}
edge of parent

## reposition_colorbar#if:location in ('left', 'right')/else {trail}
horizontal axes:

## reset_margins {doc}

    Reset the margins in the layoutboxes of fig.

    Margins are usually set as a minimum, so if the figure gets smaller
    the minimum needs to be zero in order for it to grow again.
    

## reset_margins#for:ax in fig.axes/if:ax.get_in_layout()/if:gs in layoutgrids {trail}
also implies gs is not None.
