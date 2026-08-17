---
style: plain
---

## <module> {doc}

=================================
Artist customization in box plots
=================================

This example demonstrates how to use the various keyword arguments to fully
customize box plots. The first figure demonstrates how to remove and add
individual components (note that the mean is the only value not shown by
default). The second figure demonstrates how the styles of the artists can be
customized. It also demonstrates how to set the limit of the whiskers to
specific percentiles (lower right axes)

A good general reference on boxplots and their history can be found here:
https://vita.had.co.nz/papers/boxplots.pdf



## <module>#call:np.random.seed {lead}
fake data

## fs {trail}
fontsize

## <module>#assign:fig, axs~1 {lead}
\##############################################################################
Demonstrate how to toggle the display of different elements:

## boxprops {lead}
\##############################################################################
Demonstrate how to customize the display different elements:

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.boxplot` / `matplotlib.pyplot.boxplot`
