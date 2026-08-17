---
style: plain
---

## <module> {doc}

======================================================
Controlling view limits using margins and sticky_edges
======================================================

The first figure in this example shows how to zoom in and out of a
plot using `~.Axes.margins` instead of `~.Axes.set_xlim` and
`~.Axes.set_ylim`. The second figure demonstrates the concept of
edge "stickiness" introduced by certain methods and artists and how
to effectively work around that.



## <module>#call:ax1.margins/arg:0.05 {trail}
Default margin is 0.05, value 0 means fit

## <module>#call:ax2.margins/arg:2~1 {trail}
Values >0.0 zoom out

## <module>#call:ax3.margins/arg:x {trail}
Values in (-0.5, 0.0) zooms in to center

## <module>#assign:y, x {lead}
\############################################################################

On the "stickiness" of certain plotting methods
"""""""""""""""""""""""""""""""""""""""""""""""

Some plotting functions make the axis limits "sticky" or immune to the will
of the `~.Axes.margins` methods. For instance, `~.Axes.imshow` and
`~.Axes.pcolor` expect the user to want the limits to be tight around the
pixels shown in the plot. If this behavior is not desired, you need to set
`~.Axes.use_sticky_edges` to `False`. Consider the following example:

## <module>#assign:ax2.use_sticky_edges {lead}
Here we set the stickiness of the axes object...
ax1 we'll leave as the default, which uses sticky edges
and we'll turn off stickiness for ax2

## cells#arg:x {trail}
sticky

## <module>#for:ax, status in zip((ax1, ax2), ('Is', 'Is Not'))/call:ax.add_patch {trail}
not sticky

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.margins` / `matplotlib.pyplot.margins`
   - `matplotlib.axes.Axes.use_sticky_edges`
   - `matplotlib.axes.Axes.pcolor` / `matplotlib.pyplot.pcolor`
   - `matplotlib.patches.Polygon`
