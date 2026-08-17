---
style: plain
---

## <module> {doc}

=================
Placing Colorbars
=================

Colorbars indicate the quantitative extent of image data.  Placing in
a figure is non-trivial because room needs to be made for them.

The simplest case is just attaching a colorbar to each axes:


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:fig, axs~2 {lead}
\#####################################################################
The first column has the same type of data in both rows, so it may
be desirable to combine the colorbar which we do by calling
`.Figure.colorbar` with a list of axes instead of a single axes.

## <module>#assign:fig, axs~3 {lead}
\#####################################################################
Relatively complicated colorbar layouts are possible using this
paradigm.  Note that this example works far better with
``constrained_layout=True``

## <module>#assign:fig, axs~4 {lead}
\#####################################################################
Colorbars with fixed-aspect-ratio axes
======================================

Placing colorbars for axes with a fixed aspect ratio pose a particular
challenge as the parent axes changes size depending on the data view.

## <module>#assign:fig, axs~5 {lead}
\#####################################################################
One way around this issue is to use an `.Axes.inset_axes` to locate the
axes in axes coordinates.  Note that if you zoom in on the axes, and
change the shape of the axes, the colorbar will also change position.
