---
style: plain
---

## <module> {doc}

============
Image Masked
============

imshow with masked array input and out-of-range colors.

The second subplot illustrates the use of BoundaryNorm to
get a filled contour effect.


## <module>#assign:x0, x1 {lead}
compute some interesting data

## palette {lead}
Set up a colormap:

## Zm {lead}
Alternatively, we could use
palette.set_bad(alpha = 0.0)
to make the bad region transparent.  This is the default.
If you comment out all the palette.set* lines, you will see
all the defaults; under and over will be colored with the
first and last colors in the palette, respectively.

## <module>#assign:fig, (ax1, ax2) {lead~1}
By setting vmin and vmax in the norm, we establish the
range to which the regular palette color scale is applied.
Anything above that range is colored based on palette.set_over, etc.

## <module>#assign:fig, (ax1, ax2) {lead~2}
set up the Axes objects

## im {lead}
plot using 'continuous' colormap

## <module>#assign:im~2 {lead}
Plot using a small number of colors, with unevenly spaced boundaries.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors.BoundaryNorm`
   - `matplotlib.colorbar.Colorbar.set_label`
