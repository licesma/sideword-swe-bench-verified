---
style: numpy
---

## <module> {doc}

This module provides the routine to adjust subplot layouts so that there are
no overlapping axes or axes decorations.  All axes decorations are dealt with
(labels, ticks, titles, ticklabels) and some dependent artists are also dealt
with (colorbar, suptitle, legend).

Layout is done via :meth:`~matplotlib.gridspec`, with one constraint per
gridspec, so it is possible to have overlapping axes if the gridspecs
overlap (i.e. using :meth:`~matplotlib.gridspec.GridSpecFromSubplotSpec`).
Axes placed using ``figure.subplots()`` or ``figure.add_subplots()`` will
participate in the layout.  Axes manually placed via ``figure.add_axes()``
will not.

See Tutorial: :doc:`/tutorials/intermediate/constrainedlayout_guide`



## <module> {lead}
Development Notes:

## <module>#import:logging {lead}
What gets a layoutbox:
 - figure
   - gridspec
     - subplotspec
       EITHER:
        - axes + pos for the axes (i.e. the total area taken by axis and
           the actual "position" argument that needs to be sent to
            ax.set_position.)
          - The axes layout box will also encompass the legend, and that is
            how legends get included (axes legends, not figure legends)
        - colorbars are siblings of the axes if they are single-axes
          colorbars
       OR:
        - a gridspec can be inside a subplotspec.
          - subplotspec
          EITHER:
           - axes...
          OR:
           - gridspec... with arbitrary nesting...
     - colorbars are siblings of the subplotspecs if they are multi-axes
       colorbars.
  - suptitle:
     - right now suptitles are just stacked atop everything else in figure.
       Could imagine suptitles being gridspec suptitles, but not implemented

  Todo:    AnchoredOffsetbox connected to gridspecs or axes.  This would
       be more general way to add extra-axes annotations.

## _axes_all_finite_sized {doc}

    helper function to make sure all axes in the
    figure have a finite width and height.  If not, return False
    

## do_constrained_layout {lead}
\#####################################################

## do_constrained_layout {doc~1}

    Do the constrained_layout.  Called at draw time in
     ``figure.constrained_layout()``

    Parameters
    ----------


    fig : Figure
      is the ``figure`` instance to do the layout in.

    renderer : Renderer
      the renderer to use.

     h_pad, w_pad : float
       are in figure-normalized units, and are a padding around the axes
       elements.

     hspace, wspace : float
        are in fractions of the subplot sizes.

    

## do_constrained_layout {doc~2}
  Steps:

    1. get a list of unique gridspecs in this figure.  Each gridspec will be
    constrained separately.
    2. Check for gaps in the gridspecs.  i.e. if not every axes slot in the
    gridspec has been filled.  If empty, add a ghost axis that is made so
    that it cannot be seen (though visible=True).  This is needed to make
    a blank spot in the layout.
    3. Compare the tight_bbox of each axes to its `position`, and assume that
    the difference is the space needed by the elements around the edge of
    the axes (decorations) like the title, ticklabels, x-labels, etc.  This
    can include legends who overspill the axes boundaries.
    4. Constrain gridspec elements to line up:
        a) if colnum0 != colnumC, the two subplotspecs are stacked next to
        each other, with the appropriate order.
        b) if colnum0 == colnumC, line up the left or right side of the
        _poslayoutbox (depending if it is the min or max num that is equal).
        c) do the same for rows...
    5. The above doesn't constrain relative sizes of the _poslayoutboxes at
    all, and indeed zero-size is a solution that the solver often finds more
    convenient than expanding the sizes.  Right now the solution is to compare
    subplotspec sizes (i.e. drowsC and drows0) and constrain the larger
    _poslayoutbox to be larger than the ratio of the sizes.  i.e. if drows0 >
    drowsC,  then ax._poslayoutbox > axc._poslayoutbox * drowsC / drows0. This
    works fine *if* the decorations are similar between the axes.  If the
    larger subplotspec has much larger axes decorations, then the constraint
    above is incorrect.

    We need the greater than in the above, in general, rather than an equals
    sign.  Consider the case of the left column having 2 rows, and the right
    column having 1 row.  We want the top and bottom of the _poslayoutboxes to
    line up. So that means if there are decorations on the left column axes
    they will be smaller than half as large as the right hand axis.

    This can break down if the decoration size for the right hand axis (the
    margins) is very large.  There must be a math way to check for this case.

    

## do_constrained_layout#assign:gss {lead}
list of unique gridspecs that contain child axes:

## do_constrained_layout#if:fig._layoutbox.constrained_layout_called < 1/for:gs in gss/call:_make_ghost_gridspec_slots {lead}
fill in any empty gridspec slots w/ ghost axes...

## do_constrained_layout#for:nnn in range(2)/for:ax in fig.axes {lead}
do the algorithm twice.  This has to be done because decorators
change size after the first re-position (i.e. x/yticklabels get
larger/smaller).  This second reposition tends to be much milder,
so doing twice makes things work OK.

## do_constrained_layout#for:nnn in range(2)/for:ax in fig.axes/if:ax._layoutbox is not None/call:_make_layout_margins {lead}
make margins for each layout box based on the size of
the decorators.

## do_constrained_layout#for:nnn in range(2)/assign:suptitle {lead}
do layout for suptitle.

## do_constrained_layout#for:nnn in range(2)/if:do_suptitle/if:np.isfinite(height)/call:suptitle._layoutbox.edit_height {lead}
reserve at top of figure include an h_pad above and below

## do_constrained_layout#for:nnn in range(2)/if:fig._layoutbox.constrained_layout_called < 1 {lead}
OK, the above lines up ax._poslayoutbox with ax._layoutbox
now we need to
  1) arrange the subplotspecs.  We do it at this level because
     the subplotspecs are meant to contain other dependent axes
     like colorbars or legends.
  2) line up the right and left side of the ax._poslayoutbox
     that have the same subplotspec maxes.

## do_constrained_layout#for:nnn in range(2)/if:fig._layoutbox.constrained_layout_called < 1/assign:figlb {lead}
arrange the subplotspecs...  This is all done relative to each
other.  Some subplotspecs contain axes, and others contain
gridspecs the ones that contain gridspecs are a set proportion
of their parent gridspec.  The ones that contain axes are
not so constrained.

## do_constrained_layout#for:nnn in range(2)/if:fig._layoutbox.constrained_layout_called < 1/for:child in figlb.children/if:child._is_gridspec_layoutbox()/call:_arrange_subplotspecs {lead}
This routine makes all the subplot spec containers
have the correct arrangement.  It just stacks the
subplot layoutboxes in the correct order...

## do_constrained_layout#for:nnn in range(2)/if:_axes_all_finite_sized(fig) {lead}
check if any axes collapsed to zero.  If not, don't change positions:

## do_constrained_layout#for:nnn in range(2)/if:_axes_all_finite_sized(fig)/for:ax in fig.axes {lead}
Now set the position of the axes...

## do_constrained_layout#for:nnn in range(2)/if:_axes_all_finite_sized(fig)/for:ax in fig.axes/if:ax._layoutbox is not None/call:ax._set_position {lead}
Now set the new position.
ax.set_position will zero out the layout for
this axis, allowing users to hard-code the position,
so this does the same w/o zeroing layout.

## _make_ghost_gridspec_slots {doc}

    Check for unoccupied gridspec slots and make ghost axes for these
    slots...  Do for each gs separately.  This is a pretty big kludge
    but shouldn't have too much ill effect.  The worst is that
    someone querying the figure will wonder why there are more
    axes than they thought.
    

## _make_ghost_gridspec_slots#for:nn, hss in enumerate(hassubplotspec)/if:not hss/assign:ax {lead}
this gridspec slot doesn't have an axis so we
make a "ghost".

## _make_layout_margins {doc}

    For each axes, make a margin between the *pos* layoutbox and the
    *axes* layoutbox be a minimum size that can accommodate the
    decorations on the axis.
    

## _make_layout_margins#if:not (np.isfinite(bbox.width) and np.isfinite(bbox.height)) {lead}
this can go wrong:

## _make_layout_margins#if:not (np.isfinite(bbox.width) and np.isfinite(bbox.height))/return {lead}
just abort, this is likely a bad set of co-ordinates that
is transitory...

## _make_layout_margins#assign:h_padt {lead}
use stored h_pad if it exists

## _make_layout_margins#if:fig._layoutbox.constrained_layout_called < 1 {lead}
Sometimes its possible for the solver to collapse
rather than expand axes, so they all have zero height
or width.  This stops that...  It *should* have been
taken into account w/ pref_width...

## _align_spines {doc}

    - Align right/left and bottom/top spines of appropriate subplots.
    - Compare size of subplotspec including height and width ratios
       and make sure that the axes spines are at least as large
       as they should be.
    

## _align_spines#assign:nrows, ncols {lead}
for each gridspec...

## _align_spines#assign:axs {lead}
get axes in this gridspec....

## _align_spines#for:nn, ax in enumerate(axs[:-1])/assign:rownum0min, colnum0min {lead}
now compare ax to all the axs:

If the subplotspecs have the same colnumXmax, then line
up their right sides.  If they have the same min, then
line up their left sides (and vertical equivalents).

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignleft and colnum0min == colnumCmin {lead}
Horizontally align axes spines if they have the
same min or max:

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignleft and colnum0min == colnumCmin/call:layoutbox.align {lead}
we want the _poslayoutboxes to line up on left
side of the axes spines...

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignright and colnum0max == colnumCmax/call:layoutbox.align {lead}
line up right sides of _poslayoutbox

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not aligntop and rownum0min == rownumCmin {lead}
Vertically align axes spines if they have the
same min or max:

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not aligntop and rownum0min == rownumCmin/call:_log.debug {lead}
line up top of _poslayoutbox

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignbot and rownum0max == rownumCmax/call:_log.debug {lead}
line up bottom of _poslayoutbox

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignbot and rownum0max == rownumCmax {post}
\##########
Now we make the widths and heights of position boxes
similar. (i.e the spine locations)
This allows vertically stacked subplots to have
different sizes if they occupy different amounts
of the gridspec:  i.e.
gs = gridspec.GridSpec(3,1)
ax1 = gs[0,:]
ax2 = gs[1:,:]
then drows0 = 1, and drowsC = 2, and ax2
should be at least twice as large as ax1.
But it can be more than twice as large because
it needs less room for the labeling.

For height, this only needs to be done if the
subplots share a column.  For width if they
share a row.

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignheight and drows0 == drowsC/elif:_in_same_column(colnum0min, colnum0max, colnumCmin, colnumCmax)/if:height0 > heightC/call:axc._poslayoutbox.constrain_height_min {lead}
these constraints stop the smaller axes from
being allowed to go to zero height...

## _align_spines#for:nn, ax in enumerate(axs[:-1])/for:mm in range(nn+1, len(axs))/if:not alignwidth and dcols0 == dcolsC {lead}
widths...

## _arrange_subplotspecs {doc}

    arrange the subplotspec children of this gridspec, and then recursively
    do the same of any gridspec children of those gridspecs...
    

## _arrange_subplotspecs#for:child in gs.children/if:child._is_subplotspec_layoutbox()/for:child2 in child.children/if:child2._is_gridspec_layoutbox() {lead}
check for gridspec children...

## _arrange_subplotspecs#for:child0 in sschildren {lead}
now arrange the subplots...

## _arrange_subplotspecs#for:child0 in sschildren/for:childc in sschildren/assign:thepad~1 {lead}
OK, this tells us the relative layout of ax
with axc

## _arrange_subplotspecs#for:child0 in sschildren/for:childc in sschildren/assign:thepad~2 {lead}
\###
vertical alignment

## layoutcolorbarsingle {doc}

    Do the layout for a colorbar, to not overly pollute colorbar.py

    `pad` is in fraction of the original axis size.
    

## layoutcolorbarsingle#if:location in ('left', 'right')/if:location == 'right'/call:layoutbox.hstack {lead}
arrange to right of parent axis

## layoutcolorbarsingle#if:location in ('left', 'right')/call:layoutbox.match_heights {lead}
constrain the height and center...

## layoutcolorbarsingle#if:location in ('left', 'right')/call:lbpos.constrain_width {lead}
set the width of the pos box

## layoutcolorbarsingle#if:location in ('left', 'right')/elif:location in ('bottom', 'top')/call:layoutbox.match_widths {lead}
constrain the height and center...

## layoutcolorbarsingle#if:location in ('left', 'right')/elif:location in ('bottom', 'top')/call:lbpos.constrain_height {lead}
set the height of the pos box

## _getmaxminrowcolumn#assign:maxrow {lead}
helper to get the min/max rows and columns of a list of axes.

## layoutcolorbargridspec {doc}

    Do the layout for a colorbar, to not overly pollute colorbar.py

    `pad` is in fraction of the original axis size.
    

## layoutcolorbargridspec#assign:gslb {lead}
parent layout box....

## layoutcolorbargridspec#assign:(minrow, maxrow, minax_row, maxax_row, mincol, maxcol, minax_col, maxax_col) {lead}
figure out the row and column extent of the parents.

## layoutcolorbargridspec#if:location in ('left', 'right')/for:ax in parents {post}
constrain the height and center...
This isn't quite right.  We'd like the colorbar
pos to line up w/ the axes poss, not the size of the
gs.

## layoutcolorbargridspec#if:location in ('left', 'right')/for:ch in gslb.children {lead}
Horizontal Layout: need to check all the axes in this gridspec

## layoutcolorbargridspec#if:location in ('left', 'right')/for:ch in gslb.children/if:location == 'right'/if:col_stop <= maxcol/assign:order/item:subspec._layoutbox {post}
arrange to right of the parents

## layoutcolorbargridspec#if:location in ('left', 'right')/assign:maxposlb {lead}
Vertical layout:

## layoutcolorbargridspec#if:location in ('left', 'right')/call:lbpos.constrain_height {lead}
now we want the height of the colorbar pos to be
set by the top and bottom of the min/max axes...
bottom            top
    b             t
h = (top-bottom)*shrink
b = bottom + (top-bottom - h) / 2.

## layoutcolorbargridspec#if:location in ('left', 'right')/call:lbpos.constrain_width {lead}
set the width of the pos box

## layoutcolorbargridspec#if:location in ('left', 'right')/elif:location in ('bottom', 'top')/for:ch in gslb.children {lead}
Vertical Layout: need to check all the axes in this gridspec

## layoutcolorbargridspec#if:location in ('left', 'right')/elif:location in ('bottom', 'top')/assign:maxposlb {lead}
Do horizontal layout...

## layoutcolorbargridspec#if:location in ('left', 'right')/elif:location in ('bottom', 'top')/call:lbpos.constrain_height {lead}
set the height of the pos box
