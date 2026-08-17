---
style: plain
---

## <module> {doc}

=====================================
Resizing axes with constrained layout
=====================================

Constrained layout attempts to resize subplots in
a figure so that there are no overlaps between axes objects and labels
on the axes.

See :doc:`/tutorials/intermediate/constrainedlayout_guide` for more details and
:doc:`/tutorials/intermediate/tight_layout_guide` for an alternative.



## <module>#assign:fig, axs~1 {lead}
\##############################################################################
If we don't use constrained_layout, then labels overlap the axes

## <module>#assign:fig, axs~2 {lead}
\##############################################################################
adding ``constrained_layout=True`` automatically adjusts.

## fig {lead}
\##############################################################################
Below is a more complicated example using nested gridspecs.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.gridspec.GridSpec`
   - `matplotlib.gridspec.GridSpecFromSubplotSpec`
