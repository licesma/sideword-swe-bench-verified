---
style: plain
---

## <module> {doc}

===========================
Scatter plots with a legend
===========================

To create a scatter plot with a legend one may use a loop and create one
`~.Axes.scatter` plot per item to appear in the legend and set the ``label``
accordingly.

The following also demonstrates how transparency of the markers
can be adjusted by giving ``alpha`` a value between 0 and 1.


## N {lead}
\#############################################################################
.. _automatedlegendcreation:

Automated legend creation
-------------------------

Another option for creating a legend for a scatter is to use the
`.PathCollection.legend_elements` method.  It will automatically try to
determine a useful number of legend entries to be shown and return a tuple of
handles and labels. Those can be passed to the call to `~.axes.Axes.legend`.

## legend1 {lead}
produce a legend with the unique colors from the scatter

## <module>#assign:handles, labels {lead}
produce a legend with a cross-section of sizes from the scatter

## volume {lead}
\#############################################################################
Further arguments to the `.PathCollection.legend_elements` method
can be used to steer how many legend entries are to be created and how they
should be labeled. The following shows how to use some of them.

## <module>#assign:scatter~2 {lead}
Because the price is much too small when being provided as size for ``s``,
we normalize it to some useful point sizes, s=0.3*(price*3)**2

## <module>#assign:legend1~2 {lead}
Produce a legend for the ranking (colors). Even though there are 40 different
rankings, we only want to show 5 of them in the legend.

## kw {lead}
Produce a legend for the price (sizes). Because we want to show the prices
in dollars, we use the *func* argument to supply the inverse of the function
used to calculate the sizes from above. The *fmt* ensures to show the price
in dollars. Note how we target at 5 elements here, but obtain only 4 in the
created legend due to the automatic round prices that are chosen for us.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.scatter` / `matplotlib.pyplot.scatter`
   - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
   - `matplotlib.collections.PathCollection.legend_elements`
