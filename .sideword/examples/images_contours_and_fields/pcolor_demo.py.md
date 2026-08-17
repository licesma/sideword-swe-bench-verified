---
style: plain
---

## <module> {doc}

===========
Pcolor demo
===========

Generating images with `~.axes.Axes.pcolor`.

Pcolor allows you to generate 2D image-style plots. Below we will show how
to do so in Matplotlib.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## Z {lead}
\##############################################################################
A simple pcolor demo
--------------------

## <module>#assign:dx, dy {lead~1}
\##############################################################################
Comparing pcolor with similar functions
---------------------------------------

Demonstrates similarities between `~.axes.Axes.pcolor`,
`~.axes.Axes.pcolormesh`, `~.axes.Axes.imshow` and
`~.axes.Axes.pcolorfast` for drawing quadrilateral grids.
Note that we call ``imshow`` with ``aspect="auto"`` so that it doesn't force
the data pixels to be square (the default is ``aspect="equal"``).

## <module>#assign:dx, dy {lead~2}
make these smaller to increase the resolution

## <module>#assign:y, x {lead}
generate 2 2d grids for the x & y bounds

## <module>#assign:z~2 {lead}
x and y are bounds, so z should be the value *inside* those bounds.
Therefore, remove the last value from the z array.

## N {lead}
\##############################################################################
Pcolor with a log scale
-----------------------

The following shows pcolor plots with a log scale.

## Z1 {lead}
A low hump with a spike coming out.
Needs to have z/colour axis on a log scale, so we see both hump and spike.
A linear scale only shows the spike.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.pcolor` / `matplotlib.pyplot.pcolor`
   - `matplotlib.axes.Axes.pcolormesh` / `matplotlib.pyplot.pcolormesh`
   - `matplotlib.axes.Axes.pcolorfast`
   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors.LogNorm`
