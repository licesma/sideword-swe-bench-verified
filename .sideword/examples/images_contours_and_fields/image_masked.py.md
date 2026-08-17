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
use copy so that we do not mutate the global colormap instance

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
plot using 'continuous' color map

## <module>#assign:im~2 {lead}
Plot using a small number of colors, with unevenly spaced boundaries.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown
in this example:
