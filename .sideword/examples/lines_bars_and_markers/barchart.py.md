---
style: plain
---

## <module> {doc}

=============================
Grouped bar chart with labels
=============================

This example shows a how to create a grouped bar chart and how to annotate
bars with labels.


## x#arg:len(labels)/arg:labels {trail}
the label locations

## width {trail}
the width of the bars

## <module>#call:ax.set_ylabel {lead}
Add some text for labels, title and custom x-axis tick labels, etc.

## autolabel {doc}
Attach a text label above each bar in *rects*, displaying its height.

## autolabel#for:rect in rects/call:ax.annotate/arg:xytext/item:0 {trail}
3 points vertical offset

## <module>#expr:matplotlib.axes.Axes.bar {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown
in this example:
