---
style: plain
---

## <module> {doc}

=================================
3D surface with polar coordinates
=================================

Demonstrates plotting a surface defined in polar coordinates.
Uses the reversed version of the YlGnBu color map.
Also demonstrates writing axis labels with latex math mode.

Example contributed by Armin Moser.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## r {lead}
Create the mesh in polar coordinates and compute corresponding Z.

## <module>#assign:X, Y {lead}
Express the mesh in the cartesian system.

## <module>#call:ax.plot_surface {lead}
Plot the surface.

## <module>#call:ax.set_zlim {lead}
Tweak the limits and add latex math labels.
