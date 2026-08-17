---
style: plain
---

## <module> {doc}

===========================
More triangular 3D surfaces
===========================

Two additional examples of plotting surfaces with triangular mesh.

The first demonstrates use of plot_trisurf's triangles argument, and the
second sets a Triangulation object's mask and passes the object directly
to plot_trisurf.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## u {lead~1}
============
First plot
============

## u {lead~2}
Make a mesh in the space of parameterisation variables u and v

## x {lead}
This is the Mobius mapping, taking a u, v pair and returning an x, y, z
triple

## tri {lead}
Triangulate parameter space to determine the triangles

## ax {lead}
Plot the surface.  The triangles in parameter space determine which x, y, z
points are connected by an edge.

## n_angles {lead~1}
============
Second plot
============

## n_angles {lead~2}
Make parameter spaces radii and angles.

## <module>#assign:x~2 {lead}
Map radius, angle pairs to x, y, z points.

## triang {lead}
Create the Triangulation; no triangles so Delaunay triangulation created.

## xmid {lead}
Mask off unwanted triangles.

## <module>#assign:ax~2 {lead}
Plot the surface.
