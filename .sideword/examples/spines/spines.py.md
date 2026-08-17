---
style: plain
---

## <module> {doc}

======
Spines
======

This demo compares:

- normal Axes, with spines on all four sides;
- an Axes with spines only on the left and bottom;
- an Axes using custom bounds to limit the extent of the spine.

Each `.axes.Axes` has a list of `.Spine` objects, accessible
via the container ``ax.spines``.


## <module>#assign:fig, (ax0, ax1, ax2) {lead}
Constrained layout makes sure the labels don't overlap the axes.

## <module>#call:ax1.spines.right.set_visible {lead}
Hide the right and top spines

## <module>#call:ax1.yaxis.set_ticks_position {lead}
Only show ticks on the left and bottom spines

## <module>#call:ax2.spines.left.set_bounds {lead}
Only draw spine between the y-ticks

## <module>#call:ax2.spines.right.set_visible {lead}
Hide the right and top spines

## <module>#call:ax2.yaxis.set_ticks_position {lead}
Only show ticks on the left and bottom spines

## <module> {post}
.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.Spines.set_visible`
   - `matplotlib.Spines.set_bounds`
   - `matplotlib.axis.set_ticks_position`
