---
style: plain
---

## <module> {doc}

==========
pcolormesh
==========

`.axes.Axes.pcolormesh` allows you to generate 2D image-style plots.  Note it
is faster than the similar `~.axes.Axes.pcolor`.



## <module>#call:np.random.seed {lead}
\##############################################################################
Basic pcolormesh
----------------

We usually specify a pcolormesh by defining the edge of quadrilaterals and
the value of the quadrilateral.  Note that here *x* and *y* each have one
extra element than Z in the respective dimension.

## x#arg:-0.5 {trail}
len = 11

## y#arg:4.5 {trail}
len = 7

## <module>#assign:x~2 {lead}
\##############################################################################
Non-rectilinear pcolormesh
--------------------------

Note that we can also specify matrices for *X* and *Y* and have
non-rectilinear quadrilaterals.

## <module>#assign:x~2/arg:-0.5 {trail}
len = 11

## <module>#assign:y~2/arg:4.5 {trail}
len = 7

## X {trail}
tilt the coordinates.

## <module>#assign:x~3 {lead}
\##############################################################################
Centered Coordinates
---------------------

Often a user wants to pass *X* and *Y* with the same sizes as *Z* to
`.axes.Axes.pcolormesh`. This is also allowed if ``shading='auto'`` is
passed (default set by :rc:`pcolor.shading`). Pre Matplotlib 3.3,
``shading='flat'`` would drop the last column and row of *Z*; while that
is still allowed for back compatibility purposes, a DeprecationWarning is
raised. If this is really what you want, then simply drop the last row and
column of Z manually:

## <module>#assign:x~3/arg:10 {trail}
len = 10

## <module>#assign:y~3/arg:6 {trail}
len = 6

## <module>#assign:dx, dy {lead~1}
\##############################################################################
Making levels using Norms
-------------------------

Shows how to combine Normalization and Colormap instances to draw
"levels" in `.axes.Axes.pcolor`, `.axes.Axes.pcolormesh`
and `.axes.Axes.imshow` type plots in a similar
way to the levels keyword argument to contour/contourf.

## <module>#assign:dx, dy {lead~2}
make these smaller to increase the resolution

## <module>#assign:y, x {lead}
generate 2 2d grids for the x & y bounds

## <module>#assign:z~2 {lead}
x and y are bounds, so z should be the value *inside* those bounds.
Therefore, remove the last value from the z array.

## cmap {lead}
pick the desired colormap, sensible levels, and define a normalization
instance which takes data values and translates those into levels.

## cf {lead}
contours are *point* based plots, so convert our bound into point
centers

## <module>#call:fig.tight_layout {lead}
adjust spacing between subplots so `ax1` title and `ax0` tick labels
don't overlap

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.pcolormesh` / `matplotlib.pyplot.pcolormesh`
   - `matplotlib.axes.Axes.contourf` / `matplotlib.pyplot.contourf`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors.BoundaryNorm`
   - `matplotlib.ticker.MaxNLocator`
