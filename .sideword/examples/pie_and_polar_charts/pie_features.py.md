---
style: plain
---

## <module> {doc}

===============
Basic pie chart
===============

Demo of a basic pie chart plus a few additional features.

In addition to the basic pie chart, this demo shows a few optional features:

* slice labels
* auto-labeling the percentage
* offsetting a slice with "explode"
* drop-shadow
* custom start angle

Note about the custom start angle:

The default ``startangle`` is 0, which would start the "Frogs" slice on the
positive x-axis. This example sets ``startangle = 90`` such that everything is
rotated counter-clockwise by 90 degrees, and the frog slice starts on the
positive y-axis.


## labels {lead}
Pie chart, where the slices will be ordered and plotted counter-clockwise:

## explode#item:0~1 {trail}
only "explode" the 2nd slice (i.e. 'Hogs')

## <module>#call:ax1.axis/arg:'equal' {trail}
Equal aspect ratio ensures that pie is drawn as a circle.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.pie` / `matplotlib.pyplot.pie`
