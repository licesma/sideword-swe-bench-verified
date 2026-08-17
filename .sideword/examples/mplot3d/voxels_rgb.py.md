---
style: plain
---

## <module> {doc}

==========================================
3D voxel / volumetric plot with rgb colors
==========================================

Demonstrates using `Axes3D.voxels` to visualize parts of a color space.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#assign:r, g, b {lead}
prepare some coordinates, and attach rgb values to each

## sphere {lead}
define a sphere about [0.5, 0.5, 0.5]

## colors {lead}
combine the color components

## fig {lead}
and plot everything

## <module>#call:ax.voxels/arg:edgecolors/arg:2*colors - 0.5 {trail}
brighter
