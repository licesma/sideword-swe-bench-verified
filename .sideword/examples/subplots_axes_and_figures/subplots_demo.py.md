---
style: plain
---

## <module> {doc}

=================================================
Creating multiple subplots using ``plt.subplots``
=================================================

`.pyplot.subplots` creates a figure and a grid of subplots with a single call,
while providing reasonable control over how the individual plots are created.
For more advanced use cases you can use `.GridSpec` for a more general subplot
layout or `.Figure.add_subplot` for adding subplots at arbitrary locations
within the figure.


## x {lead}
Some example data to display

## <module>#assign:fig, ax {lead}
\##############################################################################
A figure with just one subplot
""""""""""""""""""""""""""""""

``subplots()`` without arguments returns a `.Figure` and a single
`~.axes.Axes`.

This is actually the simplest and recommended way of creating a single
Figure and Axes.

## <module>#assign:fig, axs~1 {lead}
\##############################################################################
Stacking subplots in one direction
""""""""""""""""""""""""""""""""""

The first two optional arguments of `.pyplot.subplots` define the number of
rows and columns of the subplot grid.

When stacking in one direction only, the returned ``axs`` is a 1D numpy array
containing the list of created Axes.

## <module>#assign:fig, (ax1, ax2)~1 {lead}
\##############################################################################
If you are creating just a few Axes, it's handy to unpack them immediately to
dedicated variables for each Axes. That way, we can use ``ax1`` instead of
the more verbose ``axs[0]``.

## <module>#assign:fig, (ax1, ax2)~2 {lead}
\##############################################################################
To obtain side-by-side subplots, pass parameters ``1, 2`` for one row and two
columns.

## <module>#assign:fig, axs~2 {lead}
\##############################################################################
Stacking subplots in two directions
"""""""""""""""""""""""""""""""""""

When stacking in two directions, the returned ``axs`` is a 2D NumPy array.

If you have to set parameters for each subplot it's handy to iterate over
all subplots in a 2D grid using ``for ax in axs.flat:``.

## <module>#for:ax in axs.flat~2 {lead}
Hide x labels and tick labels for top plots and y ticks for right plots.

## <module>#assign:fig, ((ax1, ax2), (ax3, ax4)) {lead}
\##############################################################################
You can use tuple-unpacking also in 2D to assign all subplots to dedicated
variables:

## <module>#assign:fig, (ax1, ax2)~3 {lead}
\##############################################################################
Sharing axes
""""""""""""

By default, each Axes is scaled individually. Thus, if the ranges are
different the tick values of the subplots do not align.

## <module>#assign:fig, (ax1, ax2)~4 {lead}
\##############################################################################
You can use *sharex* or *sharey* to align the horizontal or vertical axis.

## <module>#assign:fig, axs~3 {lead}
\##############################################################################
Setting *sharex* or *sharey* to ``True`` enables global sharing across the
whole grid, i.e. also the y-axes of vertically stacked subplots have the
same scale when using ``sharey=True``.

## fig {lead}
\##############################################################################
For subplots that are sharing axes one set of tick labels is enough. Tick
labels of inner Axes are automatically removed by *sharex* and *sharey*.
Still there remains an unused empty space between the subplots.

To precisely control the positioning of the subplots, one can explicitly
create a `.GridSpec` with `.Figure.add_gridspec`, and then call its
`~.GridSpecBase.subplots` method.  For example, we can reduce the height
between vertical subplots using ``add_gridspec(hspace=0)``.

`.label_outer` is a handy method to remove labels and ticks from subplots
that are not at the edge of the grid.

## <module>#for:ax in axs {lead}
Hide x labels and tick labels for all but bottom plot.

## <module>#assign:fig~2 {lead}
\##############################################################################
Apart from ``True`` and ``False``, both *sharex* and *sharey* accept the
values 'row' and 'col' to share the values only per row or column.

## <module>#assign:fig, axs~4 {lead}
\##############################################################################
If you want a more complex sharing structure, you can first create the
grid of axes with no sharing, and then call `.axes.Axes.sharex` or
`.axes.Axes.sharey` to add sharing info a posteriori.

## <module>#assign:fig, (ax1, ax2)~5 {lead}
\##############################################################################
Polar axes
""""""""""

The parameter *subplot_kw* of `.pyplot.subplots` controls the subplot
properties (see also `.Figure.add_subplot`). In particular, this can be used
to create a grid of polar Axes.
