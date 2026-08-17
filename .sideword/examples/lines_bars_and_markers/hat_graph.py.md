---
style: numpy
---

## <module> {doc}

=========
Hat graph
=========
This example shows how to create a `hat graph`_ and how to annotate it with
labels.

.. _hat graph: https://doi.org/10.1186/s41235-019-0182-3


## hat_graph {doc}

    Create a hat graph.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The Axes to plot into.
    xlabels : list of str
        The category names to be displayed on the x-axis.
    values : (M, N) array-like
        The data values.
        Rows are the groups (len(group_labels) == M).
        Columns are the categories (len(xlabels) == N).
    group_labels : list of str
        The group labels displayed in the legend.
    

## hat_graph.label_bars {doc}
Attach a text label on top of each bar.

## hat_graph.label_bars#for:height, rect in zip(heights, rects)/call:ax.annotate/arg:xytext/item:0 {trail}
4 points vertical offset.

## hat_graph#assign:spacing {trail}
spacing between hat groups

## xlabels {lead}
initialise labels and a numpy array make sure you have
N labels of N number of values in the array

## <module>#call:ax.set_xlabel {lead}
Add some text for labels, title and custom x-axis tick labels, etc.

## <module>#call:plt.show {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.bar` / `matplotlib.pyplot.bar`
   - `matplotlib.axes.Axes.annotate` / `matplotlib.pyplot.annotate`
