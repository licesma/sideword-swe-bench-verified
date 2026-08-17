---
style: plain
---

## <module> {doc}

==========
pcolormesh
==========

Shows how to combine Normalization and Colormap instances to draw
"levels" in :meth:`~.axes.Axes.pcolor`, :meth:`~.axes.Axes.pcolormesh`
and :meth:`~.axes.Axes.imshow` type plots in a similar
way to the levels keyword argument to contour/contourf.



## <module>#assign:dx, dy {lead}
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

## <module>#expr:matplotlib.axes.Axes.pcolormesh {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown in this example:
