---
style: plain
---

## <module> {doc}

=====================================
DivergingNorm colormap normalization
=====================================

Sometimes we want to have a different colormap on either side of a
conceptual center point, and we want those two colormaps to have
different linear scales.  An example is a topographic map where the land
and ocean have a center at zero, but land typically has a greater
elevation range than the water has depth range, and they are often
represented by a different colormap.


## colors_undersea {lead}
make a colormap that has land and ocean clearly delineated and of the
same length (256 + 256)

## divnorm {lead}
make the norm:  Note the center is offset so that the land has more
dynamic range:
