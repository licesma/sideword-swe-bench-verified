---
style: plain
---

## <module> {doc}

========================
3D plot projection types
========================

Demonstrates the different camera projections for 3D plots, and the effects of
changing the focal length for a perspective projection. Note that Matplotlib
corrects for the 'zoom' effect of changing the focal length.

The default focal length of 1 corresponds to a Field of View (FOV) of 90 deg.
An increased focal length between 1 and infinity "flattens" the image, while a
decreased focal length between 1 and 0 exaggerates the perspective and gives
the image more apparent depth. In the limiting case, a focal length of
infinity corresponds to an orthographic projection after correction of the
zoom effect.

You can calculate focal length from a FOV via the equation:

.. math::

    1 / \\tan (\\mathrm{FOV} / 2)

Or vice versa:

.. math::

    \\mathrm{FOV} = 2 \\arctan (1 / \\mathrm{focal length})



## <module>#assign:X, Y, Z {lead}
Get the test data

## <module>#for:ax in axs {lead}
Plot the data

## <module>#call:axs[0].set_proj_type {lead}
Set the orthographic projection.

## <module>#call:axs[0].set_proj_type/arg:'ortho' {trail}
FOV = 0 deg

## <module>#call:axs[1].set_proj_type {lead}
Set the perspective projections

## <module>#call:axs[1].set_proj_type/arg:'persp' {trail}
FOV = 90 deg

## <module>#call:axs[2].set_proj_type/arg:'persp' {trail}
FOV = 157.4 deg
