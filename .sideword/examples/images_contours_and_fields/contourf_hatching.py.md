---
style: plain
---

## <module> {doc}

=================
Contourf Hatching
=================

Demo filled contour plots with hatched patterns.


## x {lead}
invent some numbers, turning the x and y arrays into simple
2d arrays, which make combining them together easier.

## <module>#assign:x, y {lead}
we no longer need x and y to be 2 dimensional, so flatten them.

## <module>#assign:fig1, ax1 {lead}
\##############################################################################
Plot 1: the simplest hatched plot with a colorbar

## <module>#assign:fig2, ax2 {lead}
\##############################################################################
Plot 2: a plot of hatches without color with a legend

## <module>#assign:artists, labels {lead}
create a legend for the contour set

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.axes.Axes.contourf` / `matplotlib.pyplot.contourf`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
   - `matplotlib.contour.ContourSet`
   - `matplotlib.contour.ContourSet.legend_elements`
