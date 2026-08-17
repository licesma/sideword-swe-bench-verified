---
style: plain
---

## <module> {doc}

===============
Axes box aspect
===============

This demo shows how to set the aspect of an Axes box directly via
`~.Axes.set_box_aspect`. The box aspect is the ratio between axes height
and axes width in physical units, independent of the data limits.
This is useful to e.g. produce a square plot, independent of the data it
contains, or to have a usual plot with the same axes dimensions next to
an image plot with fixed (data-)aspect.

The following lists a few use cases for `~.Axes.set_box_aspect`.


## <module>#import:numpy {lead}
\###########################################################################
A square axes, independent of data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Produce a square axes, no matter what the data limits are.

## <module>#assign:fig2, (ax, ax2) {lead}
\###########################################################################
Shared square axes
~~~~~~~~~~~~~~~~~~

Produce shared subplots that are squared in size.


## <module>#assign:fig3, ax {lead}
\###########################################################################
Square twin axes
~~~~~~~~~~~~~~~~

Produce a square axes, with a twin axes. The twinned axes takes over the
box aspect of the parent.


## <module>#assign:fig4, (ax, ax2) {lead}
\###########################################################################
Normal plot next to image
~~~~~~~~~~~~~~~~~~~~~~~~~

When creating an image plot with fixed data aspect and the default
``adjustable="box"`` next to a normal plot, the axes would be unequal in
height. `~.Axes.set_box_aspect` provides an easy solution to that by allowing
to have the normal plot's axes use the images dimensions as box aspect.

This example also shows that ``constrained_layout`` interplays nicely with
a fixed box aspect.

## <module>#call:np.random.seed~1/arg:19680801 {trail}
Fixing random state for reproducibility

## <module>#assign:fig5, axs {lead}
\###########################################################################
Square joint/marginal plot
~~~~~~~~~~~~~~~~~~~~~~~~~~

It may be desirable to show marginal distributions next to a plot of joint
data. The following creates a square plot with the box aspect of the
marginal axes being equal to the width- and height-ratios of the gridspec.
This ensures that all axes align perfectly, independent on the size of the
figure.

## <module>#call:np.random.seed~2/arg:19680801 {trail}
Fixing random state for reproducibility

## <module>#assign:fig6, ax {lead}
\###########################################################################
Square joint/marginal plot
~~~~~~~~~~~~~~~~~~~~~~~~~~

When setting the box aspect, one may still set the data aspect as well.
Here we create an Axes with a box twice as long as tall and use an "equal"
data aspect for its contents, i.e. the circle actually stays circular.

## <module>#assign:fig7, axs {lead}
\###########################################################################
Box aspect for many subplots
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

It is possible to pass the box aspect to an Axes at initialization. The
following creates a 2 by 3 subplot grid with all square Axes.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.set_box_aspect`
