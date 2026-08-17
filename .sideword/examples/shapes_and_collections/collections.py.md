---
style: plain
---

## <module> {doc}

=========================================================
Line, Poly and RegularPoly Collection with autoscaling
=========================================================

For the first two subplots, we will use spirals.  Their
size will be set in plot units, not data units.  Their positions
will be set in data units by using the "offsets" and "transOffset"
kwargs of the `~.collections.LineCollection` and
`~.collections.PolyCollection`.

The third subplot will make regular polygons, with the same
type of scaling and positioning as in the first two.

The last subplot illustrates the use of "offsets=(xo,yo)",
that is, a single tuple instead of a list of tuples, to generate
successively offset curves, with the offset given in data
units.  This behavior is available only for the LineCollection.



## r {lead}
Make some spirals

## rs {lead}
Fixing random state for reproducibility

## xyo {lead}
Make some offsets

## colors {lead}
Make a list of colors cycling through the default series.

## <module>#assign:((ax1, ax2), (ax3, ax4)) {trail}
unpack the axes

## <module>#call:col.set_transform~1/arg:trans {trail}
the points to pixels transform

## <module>#call:ax1.add_collection {lead}
Note: the first argument to the collection initializer
must be a list of sequences of x,y tuples; we have only
one sequence, but we still have to put it in a list.

## <module>#call:ax1.add_collection/arg:col {post}
autolim=True enables autoscaling.  For collections with
offsets like this, it is neither efficient nor accurate,
but it is good enough to generate a plot that you can use
as a starting point.  If you know beforehand the range of
x and y that you want to show, it is better to set them
explicitly, leave out the autolim kwarg (or set it to False),
and omit the 'ax1.autoscale_view()' call below.

## <module>#call:col.set_color~1 {lead}
Make a transform for the line segments such that their size is
given in points:

## <module>#call:ax1.autoscale_view {trail}
See comment above, after ax1.add_collection.

## <module>#assign:col~2 {lead}
The same data as above, but fill the curves.

## <module>#call:col.set_transform~2/arg:trans {trail}
the points to pixels transform

## <module>#assign:col~3 {lead}
7-sided regular polygons

## <module>#call:col.set_transform~3/arg:trans {trail}
the points to pixels transform

## <module>#assign:nverts~2 {lead}
Simulate a series of ocean current profiles, successively
offset by 0.1 m/s so that they form what is sometimes called
a "waterfall" plot or a "stagger" plot.

## <module>#call:ax4.set_ylim {lead}
Reverse the y-axis so depth increases downward

## <module>#import:matplotlib~2 {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
