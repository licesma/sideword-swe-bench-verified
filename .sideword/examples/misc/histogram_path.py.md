---
style: plain
---

## <module> {doc}

========================================================
Building histograms using Rectangles and PolyCollections
========================================================

Using a path patch to draw rectangles.
The technique of using lots of Rectangle instances, or
the faster method of using PolyCollections, were implemented before we
had proper paths with moveto/lineto, closepoly etc in mpl.  Now that
we have them, we can draw collections of regularly shaped objects with
homogeneous properties more efficiently with a PathCollection. This
example makes a histogram -- it's more work to set up the vertex arrays
at the outset, but it should be much faster for large numbers of
objects.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## data {lead}
histogram our data with numpy

## left {lead}
get the corners of the rectangles for the histogram

## XY {lead}
we need a (numrects x numsides x 2) numpy array for the path helper
function to build a compound path

## barpath {lead}
get the Path object

## patch {lead}
make a patch out of it

## <module>#call:ax.set_xlim {lead}
update the view limits

## nrects {lead}
\############################################################################
It should be noted that instead of creating a three-dimensional array and
using `~.path.Path.make_compound_path_from_polys`, we could as well create
the compound path directly using vertices and codes as shown below

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches`
   - `matplotlib.patches.PathPatch`
   - `matplotlib.path`
   - `matplotlib.path.Path`
   - `matplotlib.path.Path.make_compound_path_from_polys`
   - `matplotlib.axes.Axes.add_patch`
   - `matplotlib.collections.PathCollection`

   This example shows an alternative to

   - `matplotlib.collections.PolyCollection`
   - `matplotlib.axes.Axes.hist`
