---
style: plain
---

## <module> {doc}

============================
Scatter plot with histograms
============================

Show the marginal distributions of a scatter plot as histograms at the sides of
the plot.

For a nice alignment of the main axes with the marginals, two options are shown
below:

.. contents::
   :local:

While `.Axes.inset_axes` may be a bit more complex, it allows correct handling
of main axes with a fixed aspect ratio.

An alternative method to produce a similar figure using the ``axes_grid1``
toolkit is shown in the :doc:`/gallery/axes_grid1/scatter_hist_locatable_axes`
example.  Finally, it is also possible to position all axes in absolute
coordinates using `.Figure.add_axes` (not shown here).

Let us first define a function that takes x and y data as input, as well
as three axes, the main axes for the scatter, and two marginal axes. It will
then create the scatter and histograms inside the provided axes.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## x {lead}
some random data

## scatter_hist#call:ax_histx.tick_params {lead}
no labels

## scatter_hist#call:ax.scatter {lead}
the scatter plot:

## scatter_hist#assign:binwidth {lead}
now determine nice limits by hand:

## fig {lead~1}
\############################################################################

Defining the axes positions using a gridspec
--------------------------------------------

We define a gridspec with unequal width- and height-ratios to achieve desired
layout.  Also see the :doc:`/tutorials/intermediate/arranging_axes` tutorial.

## fig {lead~2}
Start with a square Figure.

## gs {lead}
Add a gridspec with two rows and two columns and a ratio of 1 to 4 between
the size of the marginal axes and the main axes in both directions.
Also adjust the subplot parameters for a square plot.

## ax {lead}
Create the Axes.

## <module>#call:scatter_hist~1 {lead}
Draw the scatter plot and marginals.

## <module>#assign:fig~2 {lead~1}
\############################################################################

Defining the axes positions using inset_axes
--------------------------------------------

`~.Axes.inset_axes` can be used to position marginals *outside* the main
axes.  The advantage of doing so is that the aspect ratio of the main axes
can be fixed, and the marginals will always be drawn relative to the position
of the axes.

## <module>#assign:fig~2 {lead~2}
Create a Figure, which doesn't have to be square.

## <module>#assign:ax~2 {lead}
Create the main axes, leaving 25% of the figure space at the top and on the
right to position marginals.

## <module>#call:ax.set {lead}
The main axes' aspect can be fixed.

## <module>#assign:ax_histx~2 {lead}
Create marginal axes, which have 25% of the size of the main axes.  Note that
the inset axes are positioned *outside* (on the right and the top) of the
main axes, by specifying axes coordinates greater than 1.  Axes coordinates
less than 0 would likewise specify positions on the left and the bottom of
the main axes.

## <module>#call:scatter_hist~2 {lead}
Draw the scatter plot and marginals.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.figure.Figure.add_subplot`
   - `matplotlib.figure.Figure.add_gridspec`
   - `matplotlib.axes.Axes.inset_axes`
   - `matplotlib.axes.Axes.scatter`
   - `matplotlib.axes.Axes.hist`
