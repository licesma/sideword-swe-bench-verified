---
style: plain
---

## <module> {doc}

===============================
Resizing axes with tight layout
===============================

`~.Figure.tight_layout` attempts to resize subplots in a figure so that there
are no overlaps between axes objects and labels on the axes.

See :doc:`/tutorials/intermediate/tight_layout_guide` for more details and
:doc:`/tutorials/intermediate/constrainedlayout_guide` for an alternative.



## <module>#assign:fig, ax {lead}
\##############################################################################

## <module>#assign:fig, ((ax1, ax2), (ax3, ax4)) {lead}
\##############################################################################

## <module>#assign:fig, (ax1, ax2)~1 {lead}
\##############################################################################

## <module>#assign:fig, (ax1, ax2)~2 {lead}
\##############################################################################

## <module>#assign:fig, axs {lead}
\##############################################################################

## <module>#call:plt.figure~1 {lead}
\##############################################################################

## <module>#call:plt.figure~2 {lead}
\##############################################################################

## fig {lead}
\##############################################################################

## <module>#with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
gs2.tight_layout cannot handle the subplots from the first gridspec
(gs1), so it will raise a warning. We are going to match the gridspecs
manually so we can filter the warning away.

## top {lead}
now match the top and bottom of two gridspecs.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.figure.Figure.tight_layout` /
     `matplotlib.pyplot.tight_layout`
   - `matplotlib.figure.Figure.add_gridspec`
   - `matplotlib.figure.Figure.add_subplot`
   - `matplotlib.pyplot.subplot2grid`
