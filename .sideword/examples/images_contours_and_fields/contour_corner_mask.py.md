---
style: plain
---

## <module> {doc}

===================
Contour Corner Mask
===================

Illustrate the difference between ``corner_mask=False`` and
``corner_mask=True`` for masked contour plots.


## <module>#assign:x, y {lead}
Data to plot.

## mask {lead}
Mask various z values.

## <module>#for:ax, corner_mask in zip(axs, corner_masks)/call:ax.grid {lead}
Plot grid.

## <module>#for:ax, corner_mask in zip(axs, corner_masks)/call:ax.plot {lead}
Indicate masked points with red circles.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown
in this example:
