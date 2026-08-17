---
style: plain
---

## <module> {doc}

=================
Nested pie charts
=================

The following examples show two ways to build a nested pie chart
in Matplotlib. Such charts are often referred to as donut charts.



## <module>#assign:fig, ax~1 {lead}
\##############################################################################
The most straightforward way to build a pie chart is to use the
:meth:`pie method <matplotlib.axes.Axes.pie>`

In this case, pie takes values corresponding to counts in a group.
We'll first generate some fake data, corresponding to three groups.
In the inner circle, we'll treat each number as belonging to its
own group. In the outer circle, we'll plot them as members of their
original 3 groups.

The effect of the donut shape is achieved by setting a `width` to
the pie's wedges through the `wedgeprops` argument.

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
However, you can accomplish the same output by using a bar plot on
axes with a polar coordinate system. This may give more flexibility on
the exact design of the plot.

In this case, we need to map x-values of the bar chart onto radians of
a circle. The cumulative sum of the values are used as the edges
of the bars.

## valsnorm {lead}
normalize vals to 2 pi

## valsleft {lead}
obtain the ordinates of the bar edges

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
