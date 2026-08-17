---
style: plain
---

## <module> {doc}

=================================
3D surface with polar coordinates
=================================

Demonstrates plotting a surface defined in polar coordinates.
Uses the reversed version of the YlGnBu colormap.
Also demonstrates writing axis labels with latex math mode.

Example contributed by Armin Moser.


## r {lead}
Create the mesh in polar coordinates and compute corresponding Z.

## <module>#assign:X, Y {lead}
Express the mesh in the cartesian system.

## <module>#call:ax.plot_surface {lead}
Plot the surface.

## <module>#call:ax.set_zlim {lead}
Tweak the limits and add latex math labels.
