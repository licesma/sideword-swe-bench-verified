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


## fig {lead}
make figure and assign axis objects

## ratios {lead}
pie chart parameters

## angle {lead}
rotate so that first wedge is split by the x-axis

## xpos {lead}
bar chart parameters

## <module>#assign:theta1, theta2 {lead}
use ConnectionPatch to draw lines between the two plots
get the wedge data

## x {lead}
draw top connecting line

## <module>#assign:x~2 {lead}
draw bottom connecting line

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
