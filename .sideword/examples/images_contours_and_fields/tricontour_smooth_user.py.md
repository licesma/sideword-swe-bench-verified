---
style: plain
---

## <module> {doc}

======================
Tricontour Smooth User
======================

Demonstrates high-resolution tricontouring on user-defined triangular grids
with `matplotlib.tri.UniformTriRefiner`.


## function_z {lead}
----------------------------------------------------------------------------
Analytical test function
----------------------------------------------------------------------------

## n_angles {lead}
----------------------------------------------------------------------------
Creating a Triangulation
----------------------------------------------------------------------------
First create the x and y coordinates of the points.

## triang {lead}
Now create the Triangulation.
(Creating a Triangulation without specifying the triangles results in the
Delaunay triangulation of the points.)

## <module>#call:triang.set_mask {lead}
Mask off unwanted triangles.

## refiner {lead}
----------------------------------------------------------------------------
Refine data
----------------------------------------------------------------------------

## <module>#assign:fig, ax {lead}
----------------------------------------------------------------------------
Plot the triangulation and the high-res iso-contours
----------------------------------------------------------------------------

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.tricontour` / `matplotlib.pyplot.tricontour`
   - `matplotlib.axes.Axes.tricontourf` / `matplotlib.pyplot.tricontourf`
   - `matplotlib.tri`
   - `matplotlib.tri.Triangulation`
   - `matplotlib.tri.UniformTriRefiner`
