---
style: plain
---

## <module> {doc}

==========
Histograms
==========

Demonstrates how to plot histograms with matplotlib.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## N_points {lead}
\##############################################################################
Generate data and plot a simple histogram
-----------------------------------------

To generate a 1D histogram we only need a single vector of numbers. For a 2D
histogram we'll need a second vector. We'll generate both below, and show
the histogram for each vector.

## x {lead}
Generate a normal distribution, center at x=0 and y=5

## <module>#call:axs[0].hist {lead}
We can set the number of bins with the `bins` kwarg

## <module>#assign:fig, axs~2 {lead}
\##############################################################################
Updating histogram colors
-------------------------

The histogram method returns (among other things) a `patches` object. This
gives us access to the properties of the objects drawn. Using this, we can
edit the histogram to our liking. Let's change the color of each bar
based on its y value.

## <module>#assign:N, bins, patches {lead}
N is the count in each bin, bins is the lower-limit of the bin

## fracs {lead}
We'll color code by height, but you could use any scalar

## norm {lead}
we need to normalize the data to 0..1 for the full range of the colormap

## <module>#for:thisfrac, thispatch in zip(fracs, patches) {lead}
Now, we'll loop through our objects and set the color of each accordingly

## <module>#call:axs[1].hist~2 {lead}
We can also normalize our inputs by the total number of counts

## <module>#call:axs[1].yaxis.set_major_formatter {lead}
Now we format the y-axis to display percentage

## <module>#assign:fig, ax {lead}
\##############################################################################
Plot a 2D histogram
-------------------

To plot a 2D histogram, one only needs two vectors of the same length,
corresponding to each axis of the histogram.

## <module>#assign:fig, axs~3 {lead}
\##############################################################################
Customizing your histogram
--------------------------

Customizing a 2D histogram is similar to the 1D case, you can control
visual components such as the bin size or color normalization.

## <module>#call:axs[0].hist2d {lead}
We can increase the number of bins on each axis

## <module>#call:axs[1].hist2d {lead}
As well as define normalization of the colors

## <module>#call:axs[2].hist2d {lead}
We can also define custom numbers of bins for each axis
