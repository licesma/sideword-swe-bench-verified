---
style: plain
---

## <module> {doc}

============
Layer Images
============

Layer images above one another using alpha blending


## <module>#assign:dx, dy {lead}
make these smaller to increase the resolution

## extent {lead}
when layering multiple images, the images need to have the same
extent.  This does not mean they need to have the same shape, but
they both need to render to the same coordinate system determined by
xmin, xmax, ymin, ymax.  Note if you use different interpolations
for the images their apparent extent could be different due to
interpolation edge effects

## Z1 {trail}
chessboard

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
