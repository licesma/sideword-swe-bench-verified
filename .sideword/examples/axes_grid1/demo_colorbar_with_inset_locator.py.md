---
style: plain
---

## <module> {doc}

==============================================================
Controlling the position and size of colorbars with Inset Axes
==============================================================

This example shows how to control the position, height, and width of
colorbars using `~mpl_toolkits.axes_grid1.inset_axes`.

Controlling the placement of the inset axes is done similarly as that of the
legend: either by providing a location option ("upper right", "best", ...), or
by providing a locator with respect to the parent bbox.



## axins1#arg:width {trail}
width = 50% of parent_bbox width

## axins1#arg:height {trail}
height : 5%

## axins#arg:width {trail}
width = 5% of parent_bbox width

## axins#arg:height {trail}
height : 50%

## im {lead}
Controlling the placement of the inset axes is basically same as that
of the legend.  you may want to play with the borderpad value and
the bbox_to_anchor coordinate.
