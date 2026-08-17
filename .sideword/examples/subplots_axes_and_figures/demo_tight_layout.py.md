---
style: plain
---

## <module> {doc}

===============================
Resizing axes with tight layout
===============================

`~.figure.Figure.tight_layout` attempts to resize subplots in
a figure so that there are no overlaps between axes objects and labels
on the axes.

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

## <module>#assign:fig, axes {lead}
\##############################################################################

## fig {lead}
\##############################################################################

## <module>#assign:fig~2 {lead}
\##############################################################################

## <module>#assign:fig~3 {lead}
\##############################################################################

## <module>#with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
gs2.tight_layout cannot handle the subplots from the first gridspec
(gs1), so it will raise a warning. We are going to match the gridspecs
manually so we can filter the warning away.

## top {lead}
now match the top and bottom of two gridspecs.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown in this example:
