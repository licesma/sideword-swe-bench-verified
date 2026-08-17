---
style: plain
---

## <module> {doc}

================
Trigradient Demo
================

Demonstrates computation of gradient with
`matplotlib.tri.CubicTriInterpolator`.


## dipole_potential {lead}
----------------------------------------------------------------------------
Electrical potential of a dipole
----------------------------------------------------------------------------

## dipole_potential {doc}
The electric dipole potential V, at position *x*, *y*.

## n_angles {lead}
----------------------------------------------------------------------------
Creating a Triangulation
----------------------------------------------------------------------------
First create the x and y coordinates of the points.

## triang {lead}
Create the Triangulation; no triangles specified so Delaunay triangulation
created.

## <module>#call:triang.set_mask {lead}
Mask off unwanted triangles.

## refiner {lead}
----------------------------------------------------------------------------
Refine data - interpolates the electrical potential V
----------------------------------------------------------------------------

## tci {lead}
----------------------------------------------------------------------------
Computes the electrical field (Ex, Ey) as gradient of electrical potential
----------------------------------------------------------------------------

## <module>#assign:(Ex, Ey) {lead}
Gradient requested here at the mesh nodes but could be anywhere else:

## <module>#assign:fig, ax {lead}
----------------------------------------------------------------------------
Plot the triangulation, the potential iso-contours and the vector field
----------------------------------------------------------------------------

## <module>#assign:ax.use_sticky_edges {lead}
Enforce the margins, and enlarge them to give room for the vectors.

## <module>#call:ax.quiver {lead}
Plots direction of the electrical vector field

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.tricontour` / `matplotlib.pyplot.tricontour`
   - `matplotlib.axes.Axes.triplot` / `matplotlib.pyplot.triplot`
   - `matplotlib.tri`
   - `matplotlib.tri.Triangulation`
   - `matplotlib.tri.CubicTriInterpolator`
   - `matplotlib.tri.CubicTriInterpolator.gradient`
   - `matplotlib.tri.UniformTriRefiner`
   - `matplotlib.axes.Axes.quiver` / `matplotlib.pyplot.quiver`
