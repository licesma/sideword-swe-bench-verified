---
style: plain
---

## <module> {doc}

==========================
Triangular 3D contour plot
==========================

Contour plots of unstructured triangular grids.

The data used is the same as in the second plot of trisurf3d_demo2.
tricontourf3d_demo shows the filled version of this example.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## radii {lead}
Create the mesh in polar coordinates and compute x, y, z.

## triang {lead}
Create a custom triangulation.

## <module>#call:triang.set_mask {lead}
Mask off unwanted triangles.

## <module>#call:ax.view_init {lead}
Customize the view angle so it's easier to understand the plot.
