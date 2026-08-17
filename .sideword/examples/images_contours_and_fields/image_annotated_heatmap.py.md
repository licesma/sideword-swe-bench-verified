---
style: numpy
---

## <module> {doc}

===========================
Creating annotated heatmaps
===========================

It is often desirable to show data which depends on two independent
variables as a color coded image plot. This is often referred to as a
heatmap. If the data is categorical, this would be called a categorical
heatmap.
Matplotlib's :meth:`imshow <matplotlib.axes.Axes.imshow>` function makes
production of such plots particularly easy.

The following examples show how to create a heatmap with annotations.
We will start with an easy example and expand it to be usable as a
universal function.


## <module>#import:numpy {lead}
\#############################################################################

A simple categorical heatmap
----------------------------

We may start by defining some data. What we need is a 2D list or array
which defines the data to color code. We then also need two lists or arrays
of categories; of course the number of elements in those lists
need to match the data along the respective axes.
The heatmap itself is an :meth:`imshow <matplotlib.axes.Axes.imshow>` plot
with the labels set to the categories we have.
Note that it is important to set both, the tick locations
(:meth:`set_xticks<matplotlib.axes.Axes.set_xticks>`) as well as the
tick labels (:meth:`set_xticklabels<matplotlib.axes.Axes.set_xticklabels>`),
otherwise they would become out of sync. The locations are just
the ascending integer numbers, while the ticklabels are the labels to show.
Finally we can label the data itself by creating a
:class:`~matplotlib.text.Text` within each cell showing the value of
that cell.

## <module>#call:ax.set_xticks {lead}
We want to show all ticks...

## <module>#call:ax.set_xticklabels {lead}
... and label them with the respective list entries

## <module>#call:plt.setp {lead}
Rotate the tick labels and set their alignment.

## <module>#for:i in range(len(vegetables)) {lead}
Loop over data dimensions and create text annotations.

## heatmap {lead}
\############################################################################
Using the helper function code style
------------------------------------

As discussed in the :ref:`Coding styles <coding_styles>`
one might want to reuse such code to create some kind of heatmap
for different input data and/or on different axes.
We create a function that takes the data and the row and column labels as
input, and allows arguments that are used to customize the plot

Here, in addition to the above we also want to create a colorbar and
position the labels above of the heatmap instead of below it.
The annotations shall get different colors depending on a threshold
for better contrast against the pixel color.
Finally, we turn the surrounding axes spines off and create
a grid of white lines to separate the cells.

## heatmap {doc}

    Create a heatmap from a numpy array and two lists of labels.

    Parameters
    ----------
    data
        A 2D numpy array of shape (N, M).
    row_labels
        A list or array of length N with the labels for the rows.
    col_labels
        A list or array of length M with the labels for the columns.
    ax
        A `matplotlib.axes.Axes` instance to which the heatmap is plotted.  If
        not provided, use current axes or create a new one.  Optional.
    cbar_kw
        A dictionary with arguments to `matplotlib.Figure.colorbar`.  Optional.
    cbarlabel
        The label for the colorbar.  Optional.
    **kwargs
        All other arguments are forwarded to `imshow`.
    

## heatmap#assign:im {lead}
Plot the heatmap

## heatmap#assign:cbar {lead}
Create colorbar

## heatmap#call:ax.set_xticks~1 {lead}
We want to show all ticks...

## heatmap#call:ax.set_xticklabels {lead}
... and label them with the respective list entries.

## heatmap#call:ax.tick_params~1 {lead}
Let the horizontal axes labeling appear on top.

## heatmap#call:plt.setp {lead}
Rotate the tick labels and set their alignment.

## heatmap#for:edge, spine in ax.spines.items() {lead}
Turn spines off and create white grid.

## annotate_heatmap {doc}

    A function to annotate a heatmap.

    Parameters
    ----------
    im
        The AxesImage to be labeled.
    data
        Data used to annotate.  If None, the image's data is used.  Optional.
    valfmt
        The format of the annotations inside the heatmap.  This should either
        use the string format method, e.g. "$ {x:.2f}", or be a
        `matplotlib.ticker.Formatter`.  Optional.
    textcolors
        A list or array of two color specifications.  The first is used for
        values below a threshold, the second for those above.  Optional.
    threshold
        Value in data units according to which the colors from textcolors are
        applied.  If None (the default) uses the middle of the colormap as
        separation.  Optional.
    **kwargs
        All other arguments are forwarded to each call to `text` used to create
        the text labels.
    

## annotate_heatmap#if:threshold is not None {lead}
Normalize the threshold to the images color range.

## annotate_heatmap#assign:kw {lead}
Set default alignment to center, but allow it to be
overwritten by textkw.

## annotate_heatmap#if:isinstance(valfmt, str) {lead}
Get the formatter in case a string is supplied

## annotate_heatmap#assign:texts {lead}
Loop over the data and create a `Text` for each "pixel".
Change the text's color depending on the data.

## <module>#assign:fig, ax~2 {lead}
\#########################################################################
The above now allows us to keep the actual plot creation pretty compact.


## <module>#call:np.random.seed {lead}
\############################################################################
Some more complex heatmap examples
----------------------------------

In the following we show the versatility of the previously created
functions by applying it in different cases and using different arguments.


## <module>#assign:im, _~1 {lead}
Replicate the above example with a different font size and colormap.

## data {lead}
Create some new data, give further arguments to imshow (vmin),
use an integer format on the annotations and provide some colors.

## <module>#assign:data~2 {lead}
Sometimes even the data itself is categorical. Here we use a
:class:`matplotlib.colors.BoundaryNorm` to get the data into classes
and use this to colorize the plot, but also to obtain the class
labels from an array of classes.

## corr_matrix {lead}
We can nicely plot a correlation matrix. Since this is bound by -1 and 1,
we use those as vmin and vmax. We may also remove leading zeros and hide
the diagonal elements (which are all 1) by using a
:class:`matplotlib.ticker.FuncFormatter`.

## <module>#expr:matplotlib.axes.Axes.imshow {lead}
\############################################################################

------------

References
""""""""""

The usage of the following functions and methods is shown in this example:
