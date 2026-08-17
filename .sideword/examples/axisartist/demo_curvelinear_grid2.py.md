---
style: plain
---

## <module> {doc}

======================
Demo Curvelinear Grid2
======================

Custom grid and ticklines.

This example demonstrates how to use GridHelperCurveLinear to define
custom grids and ticklines by applying a transformation on the grid.
As showcase on the plot, a 5x5 matrix is displayed on the axes.


## curvelinear_test1 {doc}

    grid for custom transform.
    

## curvelinear_test1#assign:extreme_finder/arg:lon_minmax {lead}
(0, np.inf),

## curvelinear_test1#assign:grid_helper/arg:grid_locator1 {lead}
better tick density

## curvelinear_test1#assign:ax1/arg:fig {post}
ax1 will have a ticks and gridlines defined by the given
transform (+ transData of the Axes). Note that the transform of
the Axes itself (i.e., transData) is not affected by the given
transform.
