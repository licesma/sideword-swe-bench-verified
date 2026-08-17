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

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.axes.Axes.contourf` / `matplotlib.pyplot.contourf`
