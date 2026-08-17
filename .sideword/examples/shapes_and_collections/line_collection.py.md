---
style: plain
---

## <module> {doc}

===============
Line Collection
===============

Plotting lines with Matplotlib.

`~matplotlib.collections.LineCollection` allows one to plot multiple
lines on a figure. Below we show off some of its properties.


## x {lead}
In order to efficiently plot many lines in a single set of axes,
Matplotlib has the ability to add the lines all at once. Here is a
simple example showing how it is done.

## ys {lead}
Here are many sets of y to plot vs. x

## <module>#assign:segs~2 {lead}
Mask some values to test masked array support:

## <module>#assign:fig, ax~1 {lead}
We need to set the plot limits.

## colors {lead}
*colors* is sequence of rgba tuples.
*linestyle* is a string or dash tuple. Legal string values are
solid|dashed|dashdot|dotted.  The dash tuple is (offset, onoffseq) where
onoffseq is an even length tuple of on and off ink in points.  If linestyle
is omitted, 'solid' is used.
See `matplotlib.collections.LineCollection` for more information.

## N {lead}
\##############################################################################
In order to efficiently plot many lines in a single set of axes,
Matplotlib has the ability to add the lines all at once. Here is a
simple example showing how it is done.

## <module>#assign:ys~2 {lead}
Here are many sets of y to plot vs. x

## <module>#assign:fig, ax~2 {lead}
We need to set the plot limits, they will not autoscale

## <module>#assign:line_segments~2 {lead~1}
colors is sequence of rgba tuples
linestyle is a string or dash tuple. Legal string values are
         solid|dashed|dashdot|dotted.  The dash tuple is (offset, onoffseq)
         where onoffseq is an even length tuple of on and off ink in points.
         If linestyle is omitted, 'solid' is used
See `matplotlib.collections.LineCollection` for more information

## <module>#assign:line_segments~2 {lead~2}
Make a sequence of (x, y) pairs.

## <module>#call:plt.sci/arg:line_segments {trail}
This allows interactive changing of the colormap.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.collections`
   - `matplotlib.collections.LineCollection`
   - `matplotlib.cm.ScalarMappable.set_array`
   - `matplotlib.axes.Axes.add_collection`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.pyplot.sci`
