---
style: plain
---

## <module> {doc}

==================
Rotating a 3D plot
==================

A very simple animation of a rotating 3D plot about all three axes.

See :doc:`wire3d_animation_sgskip` for another example of animating a 3D plot.

(This example is skipped when building the documentation gallery because it
intentionally takes a long time to run)


## <module>#assign:X, Y, Z {lead}
Grab some example data and plot a basic wireframe.

## <module>#call:ax.set_xlabel {lead}
Set the axis labels

## <module>#for:angle in range(0, 360*4 + 1) {lead}
Rotate the axes and update

## angle_norm {lead}
Normalize the angle to the range [-180, 180] for display

## <module>#for:angle in range(0, 360*4 + 1)/assign:elev {lead}
Cycle through a full rotation of elevation, then azimuth, roll, and all

## <module>#for:angle in range(0, 360*4 + 1)/call:ax.view_init {lead}
Update the axis view and title
