---
style: plain
---

## <module> {doc}

=======================================
Contour plot of irregularly spaced data
=======================================

Comparison of a contour plot of irregularly spaced data interpolated
on a regular grid versus a tricontour plot for an unstructured triangular grid.

Since `~.axes.Axes.contour` and `~.axes.Axes.contourf` expect the data to live
on a regular grid, plotting a contour plot of irregularly spaced data requires
different methods. The two options are:

* Interpolate the data to a regular grid first. This can be done with on-board
  means, e.g. via `~.tri.LinearTriInterpolator` or using external functionality
  e.g. via `scipy.interpolate.griddata`. Then plot the interpolated data with
  the usual `~.axes.Axes.contour`.
* Directly use `~.axes.Axes.tricontour` or `~.axes.Axes.tricontourf` which will
  perform a triangulation internally.

This example shows both methods in action.


## xi {lead~1}
-----------------------
Interpolation on a grid
-----------------------
A contour plot of irregularly spaced data coordinates
via interpolation on a grid.

## xi {lead~2}
Create grid values first.

## triang {lead}
Perform linear interpolation of the data (x,y)
on a grid defined by (xi,yi)

## <module>#call:ax1.contour {lead}
Note that scipy.interpolate provides means to interpolate data on a grid
as well. The following would be an alternative to the four lines above:
from scipy.interpolate import griddata
zi = griddata((x, y), z, (xi[None,:], yi[:,None]), method='linear')

## <module>#call:ax2.tricontour {lead}
----------
Tricontour
----------
Directly supply the unordered, irregularly spaced coordinates
to tricontour.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown in this example:
