---
style: plain
---

## <module> {doc}

=====================
Curvilinear grid demo
=====================

Custom grid and ticklines.

This example demonstrates how to use
`~.grid_helper_curvelinear.GridHelperCurveLinear` to define custom grids and
ticklines by applying a transformation on the grid.  This can be used, as
shown on the second plot, to create polar projections in a rectangular box.


## curvelinear_test1 {doc}

    Grid for custom transform.
    

## curvelinear_test1#assign:ax1/arg:fig {post}
ax1 will have a ticks and gridlines defined by the given
transform (+ transData of the Axes). Note that the transform of
the Axes itself (i.e., transData) is not affected by the given
transform.

## curvelinear_test2 {doc}

    Polar projection, but in a rectangular box.
    

## curvelinear_test2#assign:tr {lead}
PolarAxes.PolarTransform takes radian. However, we want our coordinate
system in degree

## curvelinear_test2#assign:extreme_finder {lead}
Polar projection, which involves cycle, and also has limits in
its coordinates, needs a special method to find the extremes
(min, max of the coordinate within the view).

## curvelinear_test2#assign:extreme_finder/arg:nx {trail}
Number of sampling points in each direction.

## curvelinear_test2#assign:grid_locator1 {lead}
Find grid values appropriate for the coordinate (degree, minute, second).

## curvelinear_test2#assign:tick_formatter1 {lead}
Use an appropriate formatter.  Note that the acceptable Locator and
Formatter classes are a bit different than that of Matplotlib, which
cannot directly be used here (this may be possible in the future).

## curvelinear_test2#call:ax1.axis["right"].major_ticklabels.set_visible {lead}
make ticklabels of right and top axis visible.

## curvelinear_test2#assign:ax1.axis["right"].get_helper().nth_coord_ticks {lead}
let right axis shows ticklabels for 1st coordinate (angle)

## curvelinear_test2#assign:ax1.axis["bottom"].get_helper().nth_coord_ticks {lead}
let bottom axis shows ticklabels for 2nd coordinate (radius)

## curvelinear_test2#assign:ax2 {lead}
A parasite axes with given transform

## curvelinear_test2#call:ax1.parasites.append {lead}
note that ax2.transData == tr + ax1.transData
Anything you draw in ax2 will match the ticks and grids of ax1.
