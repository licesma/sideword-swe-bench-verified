---
style: plain
---

## <module> {doc}

Fill Between and Alpha
======================

The `~matplotlib.axes.Axes.fill_between` function generates a shaded
region between a min and max boundary that is useful for illustrating ranges.
It has a very handy ``where`` argument to combine filling with logical ranges,
e.g., to just fill in a curve over some threshold value.

At its most basic level, ``fill_between`` can be used to enhance a graph's
visual appearance. Let's compare two graphs of financial data with a simple
line plot on the left and a filled line on the right.


## r {lead}
load up some sample financial data

## <module>#assign:fig, (ax1, ax2) {lead}
create two subplots with the shared x and y axes

## <module>#call:np.random.seed~1 {lead~1}
\##############################################################################
The alpha channel is not necessary here, but it can be used to soften
colors for more visually appealing plots.  In other examples, as we'll
see below, the alpha channel is functionally useful as the shaded
regions can overlap and alpha allows you to see both.  Note that the
postscript format does not support alpha (this is a postscript
limitation, not a matplotlib limitation), so when using alpha save
your figures in PNG, PDF or SVG.

Our next example computes two populations of random walkers with a
different mean and standard deviation of the normal distributions from
which the steps are drawn.  We use filled regions to plot +/- one
standard deviation of the mean position of the population.  Here the
alpha channel is useful, not just aesthetic.

## <module>#call:np.random.seed~1 {lead~2}
Fixing random state for reproducibility

## S1 {lead}
an (Nsteps x Nwalkers) array of random walk steps

## X1 {lead}
an (Nsteps x Nwalkers) array of random walker positions

## mu1 {lead}
Nsteps length arrays empirical means and standard deviations of both
populations over time

## <module>#assign:fig, ax~1 {lead}
plot it!

## <module>#call:np.random.seed~2 {lead~1}
\##############################################################################
The ``where`` keyword argument is very handy for highlighting certain
regions of the graph.  ``where`` takes a boolean mask the same length
as the x, ymin and ymax arguments, and only fills in the region where
the boolean mask is True.  In the example below, we simulate a single
random walker and compute the analytic mean and standard deviation of
the population positions.  The population mean is shown as the dashed
line, and the plus/minus one sigma deviation from the mean is shown
as the filled region.  We use the where mask ``X > upper_bound`` to
find the region where the walker is outside the one sigma boundary,
and shade that region red.

## <module>#call:np.random.seed~2 {lead~2}
Fixing random state for reproducibility

## S {lead}
the steps and position

## lower_bound {lead}
the 1 sigma upper and lower analytic population bounds

## <module>#call:ax.fill_between~4 {lead}
here we use the where argument to only fill the region where the
walker is above the population 1 sigma boundary

## <module>#call:plt.show {lead}
\##############################################################################
Another handy use of filled regions is to highlight horizontal or vertical
spans of an Axes -- for that Matplotlib has the helper functions
`~matplotlib.axes.Axes.axhspan` and `~matplotlib.axes.Axes.axvspan`.  See
:doc:`/gallery/subplots_axes_and_figures/axhspan_demo`.
