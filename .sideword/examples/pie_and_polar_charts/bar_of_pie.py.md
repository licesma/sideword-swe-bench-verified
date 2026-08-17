---
style: plain
---

## <module> {doc}

==========
Bar of pie
==========

Make a "bar of pie" chart where the first slice of the pie is
"exploded" into a bar chart with a further breakdown of said slice's
characteristics. The example demonstrates using a figure with multiple
sets of axes and using the axes patches list to add two ConnectionPatches
to link the subplot charts.


## <module>#assign:fig, (ax1, ax2) {lead}
make figure and assign axis objects

## overall_ratios {lead}
pie chart parameters

## angle {lead}
rotate so that first wedge is split by the x-axis

## age_ratios {lead}
bar chart parameters

## <module>#for:j, (height, label) in enumerate(reversed([*zip(age_ratios, age_labels)])) {lead}
Adding from the top matches the legend.

## <module>#assign:theta1, theta2 {lead}
use ConnectionPatch to draw lines between the two plots

## x {lead}
draw top connecting line

## <module>#assign:x~2 {lead}
draw bottom connecting line

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.bar` / `matplotlib.pyplot.bar`
   - `matplotlib.axes.Axes.pie` / `matplotlib.pyplot.pie`
   - `matplotlib.patches.ConnectionPatch`
