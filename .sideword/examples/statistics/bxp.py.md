---
style: plain
---

## <module> {doc}

=======================
Boxplot drawer function
=======================

This example demonstrates how to pass pre-computed box plot
statistics to the box plot drawer. The first figure demonstrates
how to remove and add individual components (note that the
mean is the only value not shown by default). The second
figure demonstrates how the styles of the artists can
be customized.

A good general reference on boxplots and their history can be found
here: http://vita.had.co.nz/papers/boxplots.pdf


## <module>#call:np.random.seed {lead}
fake data

## stats {lead}
compute the boxplot stats

## <module>#for:n in range(len(stats)) {lead}
\##############################################################################
After we've computed the stats, we can go through and change anything.
Just to prove it, I'll set the median of each set to the median of all
the data, and double the means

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

   - `matplotlib.axes.Axes.bxp`
   - `matplotlib.cbook.boxplot_stats`
