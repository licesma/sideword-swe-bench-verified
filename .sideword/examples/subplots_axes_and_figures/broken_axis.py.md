---
style: plain
---

## <module> {doc}

===========
Broken Axis
===========

Broken axis example, where the y-axis will have a portion cut out.


## <module>#assign:pts[[3, 14]] {lead}
Now let's make two outlier points which are far away from everything.

## <module>#assign:fig, (ax1, ax2) {lead}
If we were to simply plot pts, we'd lose most of the interesting
details due to the outliers. So let's 'break' or 'cut-out' the y-axis
into two portions - use the top (ax1) for the outliers, and the bottom
(ax2) for the details of the majority of our data

## <module>#call:fig.subplots_adjust/arg:hspace {trail}
adjust space between axes

## <module>#call:ax1.plot~1 {lead}
plot the same data on both axes

## <module>#call:ax1.set_ylim {lead}
zoom-in / limit the view to different portions of the data

## <module>#call:ax1.set_ylim/arg:.78 {trail}
outliers only

## <module>#call:ax2.set_ylim/arg:0 {trail}
most of the data

## <module>#call:ax1.spines.bottom.set_visible {lead}
hide the spines between ax and ax2

## <module>#call:ax1.tick_params/arg:labeltop {trail}
don't put tick labels at the top

## d {lead}
Now, let's turn towards the cut-out slanted lines.
We create line objects in axes coordinates, in which (0,0), (0,1),
(1,0), and (1,1) are the four corners of the axes.
The slanted lines themselves are markers at those locations, such that the
lines keep their angle and position, independent of the axes size or scale
Finally, we need to disable clipping.

## d {trail}
proportion of vertical to horizontal extent of the slanted line
