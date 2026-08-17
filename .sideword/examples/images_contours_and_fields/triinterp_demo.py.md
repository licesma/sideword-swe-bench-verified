---
style: plain
---

## <module> {doc}

==============
Triinterp Demo
==============

Interpolation from triangular grid to quad grid.


## x {lead}
Create triangulation.

## z {lead}
Interpolate to regularly-spaced quad grid.

## <module>#assign:fig, axs {lead}
Set up the figure

## <module>#call:axs[0].tricontourf {lead}
Plot the triangulation.

## <module>#call:axs[1].contourf {lead}
Plot linear interpolation to quad grid.

## <module>#call:axs[2].contourf {lead}
Plot cubic interpolation to quad grid, kind=geom

## <module>#call:axs[3].contourf {lead}
Plot cubic interpolation to quad grid, kind=min_E

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.tricontourf` / `matplotlib.pyplot.tricontourf`
   - `matplotlib.axes.Axes.triplot` / `matplotlib.pyplot.triplot`
   - `matplotlib.axes.Axes.contourf` / `matplotlib.pyplot.contourf`
   - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
   - `matplotlib.tri`
   - `matplotlib.tri.LinearTriInterpolator`
   - `matplotlib.tri.CubicTriInterpolator`
   - `matplotlib.tri.Triangulation`
