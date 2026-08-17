---
style: plain
---

## <module> {doc}

==================================
Scatter Histogram (Locatable Axes)
==================================

Show the marginal distributions of a scatter plot as histograms at the sides of
the plot.

For a nice alignment of the main axes with the marginals, the axes positions
are defined by a ``Divider``, produced via `.make_axes_locatable`.  Note that
the ``Divider`` API allows setting axes sizes and pads in inches, which is its
main feature.

If one wants to set axes sizes and pads relative to the main Figure, see the
:doc:`/gallery/lines_bars_and_markers/scatter_hist` example.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## x {lead}
the random data

## <module>#call:ax.scatter {lead}
the scatter plot:

## <module>#call:ax.set_aspect {lead}
Set aspect of the main axes.

## divider {lead}
create new axes on the right and on the top of the current axes

## ax_histx {lead}
below height and pad are in inches

## <module>#call:ax_histx.xaxis.set_tick_params {lead}
make some labels invisible

## binwidth {lead}
now determine nice limits by hand:

## <module>#call:ax_histx.set_yticks {lead}
the xaxis of ax_histx and yaxis of ax_histy are shared with ax,
thus there is no need to manually adjust the xlim and ylim of these
axis.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `mpl_toolkits.axes_grid1.axes_divider.make_axes_locatable`
   - `matplotlib.axes.Axes.set_aspect`
   - `matplotlib.axes.Axes.scatter`
   - `matplotlib.axes.Axes.hist`
