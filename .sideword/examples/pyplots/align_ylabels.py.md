---
style: plain
---

## <module> {doc}

==============
Align y-labels
==============

Two methods are shown here, one using a short call to `.Figure.align_ylabels`
and the second a manual way to align the labels.



## make_plot#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:fig, axs~1 {lead}
Plot 1:

## <module>#call:fig.align_ylabels {lead}
just align the last column of axes:

## <module>#assign:fig, axs~2 {lead}
\############################################################################

.. seealso::
    `.Figure.align_ylabels` and `.Figure.align_labels` for a direct method
    of doing the same thing.
    Also :doc:`/gallery/subplots_axes_and_figures/align_labels_demo`


Or we can manually align the axis labels between subplots manually using the
`set_label_coords` method of the y-axis object.  Note this requires we know
a good offset value which is hardcoded.

## labelx {trail}
axes coords

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
