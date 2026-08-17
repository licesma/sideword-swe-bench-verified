---
style: plain
---

## <module> {doc}

=============================================
Plotting multiple lines with a LineCollection
=============================================

Matplotlib can efficiently draw multiple lines at once using a
`~.LineCollection`, as showcased below.


## ys {lead}
Here are many sets of y to plot vs. x

## <module>#assign:segs~2 {lead}
Mask some values to test masked array support:

## <module>#assign:fig, ax~1 {lead}
We need to set the plot limits, they will not autoscale

## colors {lead}
*colors* is sequence of rgba tuples.
*linestyle* is a string or dash tuple. Legal string values are
solid|dashed|dashdot|dotted.  The dash tuple is (offset, onoffseq) where
onoffseq is an even length tuple of on and off ink in points.  If linestyle
is omitted, 'solid' is used.
See `matplotlib.collections.LineCollection` for more information.

## N {lead}
\##############################################################################
In the following example, instead of passing a list of colors
(``colors=colors``), we pass an array of values (``array=x``) that get
colormapped.

## <module>#assign:ys~2 {trail}
Many sets of y to plot vs. x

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
