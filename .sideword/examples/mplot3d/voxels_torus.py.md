---
style: plain
---

## <module> {doc}

=======================================================
3D voxel / volumetric plot with cylindrical coordinates
=======================================================

Demonstrates using the ``x, y, z`` arguments of ``ax.voxels``.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#assign:r, theta, z {lead}
prepare some coordinates, and attach rgb values to each

## sphere {lead}
define a wobbly torus about [0.7, *, 0]

## hsv {lead}
combine the color components

## fig {lead}
and plot everything

## <module>#call:ax.voxels/arg:edgecolors/arg:2*colors - 0.5 {trail}
brighter
