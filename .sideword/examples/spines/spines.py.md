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

.. redirect-from:: /gallery/spines/spines_bounds



## <module>#assign:fig, (ax0, ax1, ax2) {lead}
Constrained layout makes sure the labels don't overlap the axes.

## <module>#call:ax1.spines.right.set_visible {lead}
Hide the right and top spines

## <module>#call:ax2.spines.bottom.set_bounds {lead}
Only draw spines for the data range, not in the margins

## <module>#call:ax2.spines.right.set_visible {lead}
Hide the right and top spines

## <module> {post}
.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.spines.Spine.set_visible`
   - `matplotlib.spines.Spine.set_bounds`
