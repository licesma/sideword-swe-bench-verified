---
style: plain
---

## <module> {doc}

==============================
Filling the area between lines
==============================

This example shows how to use ``fill_between`` to color between lines based on
user-defined logic.


## <module>#assign:fig, (ax1, ax2, ax3) {lead}
\##############################################################################

## <module>#assign:fig, (ax, ax1) {lead}
\##############################################################################
Now fill between y1 and y2 where a logical condition is met.  Note
this is different than calling
``fill_between(x[where], y1[where], y2[where] ...)``
because of edge effects over multiple contiguous regions.

## <module>#assign:y2~2 {lead}
Test support for masked arrays.

## <module>#assign:fig, ax {lead~1}
\##############################################################################
This example illustrates a problem; because of the data
gridding, there are undesired unfilled triangles at the crossover
points.  A brute-force solution would be to interpolate all
arrays to a very fine grid before plotting.

## <module>#assign:fig, ax {lead~2}
\##############################################################################
Use transforms to create axes spans where a certain condition is satisfied:

## <module>#import:matplotlib.transforms {lead}
use data coordinates for the x-axis and the axes coordinates for the y-axis
