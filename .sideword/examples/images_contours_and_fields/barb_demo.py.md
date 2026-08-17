---
style: plain
---

## <module> {doc}

==========
Wind Barbs
==========

Demonstration of wind barb plots.


## <module>#call:axs1[0, 0].barbs {lead}
Default parameters, uniform grid

## <module>#call:axs1[0, 1].barbs {lead}
Arbitrary set of vectors, make them longer and change the pivot point
(point around which they're rotated) to be the middle

## <module>#call:axs1[1, 0].barbs {lead}
Showing colormapping with uniform grid.  Fill the circle for an empty barb,
don't round the values, and change some of the size parameters

## <module>#call:axs1[1, 1].barbs {lead}
Change colors as well as the increments for parts of the barbs

## masked_u {lead}
Masked arrays are also supported

## <module>#assign:masked_u[4]~1 {trail}
Bad value that should not be plotted when masked

## <module>#assign:fig2, ax2 {lead}
\############################################################################
Identical plot to panel 2 in the first figure, but with the point at
(0.5, 0.25) missing (masked)

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.barbs` / `matplotlib.pyplot.barbs`
