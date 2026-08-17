---
style: plain
---

## <module> {doc}

============
Triplot Demo
============

Creating and plotting unstructured triangular grids.


## n_angles {lead~1}
\##############################################################################
Creating a Triangulation without specifying the triangles results in the
Delaunay triangulation of the points.

## n_angles {lead~2}
First create the x and y coordinates of the points.

## triang {lead}
Create the Triangulation; no triangles so Delaunay triangulation created.

## <module>#call:triang.set_mask {lead}
Mask off unwanted triangles.

## <module>#assign:fig1, ax1 {lead}
\##############################################################################
Plot the triangulation.

## xy {lead}
\##############################################################################
You can specify your own triangulation rather than perform a Delaunay
triangulation of the points, where each triangle is given by the indices of
the three points that make up the triangle, ordered in either a clockwise or
anticlockwise manner.

## <module>#assign:fig2, ax2 {lead}
\##############################################################################
Rather than create a Triangulation object, can simply pass x, y and triangles
arrays to triplot directly.  It would be better to use a Triangulation object
if the same triangulation was to be used more than once to save duplicated
calculations.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.triplot` / `matplotlib.pyplot.triplot`
   - `matplotlib.tri`
   - `matplotlib.tri.Triangulation`
