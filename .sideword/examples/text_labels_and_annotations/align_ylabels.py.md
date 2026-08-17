---
style: plain
---

## <module> {doc}

==============
Align y-labels
==============

Two methods are shown here, one using a short call to `.Figure.align_ylabels`
and the second a manual way to align the labels.

.. redirect-from:: /gallery/pyplots/align_ylabels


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
`~.Axis.set_label_coords` method of the y-axis object.  Note this requires
we know a good offset value which is hardcoded.

## labelx {trail}
axes coords

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.figure.Figure.align_ylabels`
   - `matplotlib.axis.Axis.set_label_coords`
   - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
   - `matplotlib.axes.Axes.set_title`
   - `matplotlib.axes.Axes.set_ylabel`
   - `matplotlib.axes.Axes.set_ylim`
