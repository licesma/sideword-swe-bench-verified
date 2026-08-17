---
style: plain
---

## <module> {doc}

=================================
Box plots with custom fill colors
=================================

This plot illustrates how to create two types of box plots
(rectangular and notched), and how to fill them with custom
colors by accessing the properties of the artists of the
box plots. Additionally, the ``labels`` parameter is used to
provide x-tick labels for each sample.

A good general reference on boxplots and their history can be found
here: http://vita.had.co.nz/papers/boxplots.pdf


## <module>#call:np.random.seed {lead}
Random test data

## bplot1 {lead}
rectangular box plot

## bplot1#arg:vert {trail}
vertical box alignment

## bplot1#arg:patch_artist {trail}
fill with color

## bplot1#arg:labels {trail}
will be used to label x-ticks

## bplot2 {lead}
notch shape box plot

## bplot2#arg:notch {trail}
notch shape

## bplot2#arg:vert {trail}
vertical box alignment

## bplot2#arg:patch_artist {trail}
fill with color

## bplot2#arg:labels {trail}
will be used to label x-ticks

## colors {lead}
fill with colors

## <module>#for:ax in [ax1, ax2] {lead}
adding horizontal grid lines

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.boxplot` / `matplotlib.pyplot.boxplot`
