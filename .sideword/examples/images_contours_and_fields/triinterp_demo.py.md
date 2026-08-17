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

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
