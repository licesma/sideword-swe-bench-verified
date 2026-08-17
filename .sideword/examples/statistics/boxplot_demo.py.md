---
style: plain
---

## <module> {doc}

========
Boxplots
========

Visualizing boxplots with matplotlib.

The following examples show off how to visualize boxplots with
Matplotlib. There are many options to control their appearance and
the statistics that they use to summarize the data.

.. redirect-from:: /gallery/pyplots/boxplot_demo_pyplot


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## spread {lead}
fake up some data

## <module>#call:axs[0, 0].boxplot {lead}
basic plot

## <module>#call:axs[0, 1].boxplot {lead}
notched plot

## <module>#call:axs[0, 2].boxplot {lead}
change outlier point symbols

## <module>#call:axs[1, 0].boxplot {lead}
don't show outlier points

## <module>#call:axs[1, 1].boxplot {lead}
horizontal boxes

## <module>#call:axs[1, 2].boxplot {lead}
change whisker length

## <module>#assign:spread~2 {lead}
fake up some more data

## <module>#assign:data~2 {lead}
Making a 2-D array only works if all the columns are the
same length.  If they are not, then use a list instead.
This is actually more efficient because boxplot converts
a 2-D array into a list of vectors internally anyway.

## <module>#assign:fig, ax~1 {lead}
Multiple box plots on one Axes

## random_dists {lead}
\##############################################################################
Below we'll generate data from five different probability distributions,
each with different characteristics. We want to play with how an IID
bootstrap resample of the data preserves the distributional
properties of the original sample, and a boxplot is one visual tool
to make this assessment

## bootstrap_indices {lead}
Generate some random indices that we'll use to resample the original data
arrays. For code brevity, just use the same random indices for each array

## <module>#call:ax1.yaxis.grid {lead}
Add a horizontal grid to the plot, but make it very light in color
so we can use it for reading data values but not be distracting

## <module>#call:ax1.set/arg:axisbelow {trail}
Hide the grid behind plot objects

## box_colors {lead}
Now fill the boxes with desired colors

## <module>#for:i in range(num_boxes)/call:ax1.add_patch {lead}
Alternate between Dark Khaki and Royal Blue

## med {lead}
Now draw the median lines back over what we just filled in

## <module>#for:i in range(num_boxes)/call:ax1.plot {lead}
Finally, overplot the sample averages, with horizontal alignment
in the center of each box

## <module>#call:ax1.set_xlim {lead}
Set the axes ranges and axes labels

## pos {lead}
Due to the Y-axis scale being different across samples, it can be
hard to compare differences in medians across the samples. Add upper
X-axis tick labels with the sample medians to aid in comparison
(just use two decimal places of precision)

## <module>#call:fig.text~1 {lead}
Finally, add a basic legend

## fake_bootstrapper {lead}
\##############################################################################
Here we write a custom function to bootstrap confidence intervals.
We can then use the boxplot along with this function to show these intervals.

## fake_bootstrapper {doc}

    This is just a placeholder for the user's method of
    bootstrapping the median and its confidence intervals.

    Returns an arbitrary median and confidence interval packed into a tuple.
    

## x {lead}
\##############################################################################
Here we customize the widths of the caps .

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.boxplot` / `matplotlib.pyplot.boxplot`
   - `matplotlib.artist.Artist.set` / `matplotlib.pyplot.setp`
