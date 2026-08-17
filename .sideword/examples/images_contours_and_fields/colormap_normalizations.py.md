---
style: plain
---

## <module> {doc}

=======================
Colormap normalizations
=======================

Demonstration of using norm to map colormaps onto data in non-linear ways.

.. redirect-from:: /gallery/userdemo/colormap_normalizations


## N {lead}
\##############################################################################
Lognorm: Instead of pcolor log10(Z1) you can have colorbars that have
the exponential labels using a norm.

## Z1 {lead}
A low hump with a spike coming out of the top.  Needs to have
z/colour axis on a log scale, so we see both hump and spike.
A linear scale only shows the spike.

## <module>#assign:X, Y~2 {lead}
\##############################################################################
PowerNorm: Here a power-law trend in X partially obscures a rectified
sine wave in Y. We can remove the power law using a PowerNorm.

## <module>#assign:X, Y~3 {lead}
\##############################################################################
SymLogNorm: two humps, one negative and one positive, The positive
with 5-times the amplitude. Linearly, you cannot see detail in the
negative hump.  Here we logarithmically scale the positive and
negative data separately.

Note that colorbar labels do not come out looking very good.

## <module>#assign:X, Y~4 {lead}
\##############################################################################
Custom Norm: An example with a customized normalization.  This one
uses the example above, and normalizes the negative data differently
from the positive.

## MidpointNormalize {lead}
Example of making your own norm.  Also see matplotlib.colors.
From Joe Kington: This one gives two different linear ramps:

## MidpointNormalize.__call__#assign:x, y {lead}
I'm ignoring masked values and all kinds of edge cases to make a
simple example...

## <module>#assign:fig, ax~4 {lead}
\####

## <module>#assign:fig, ax~5 {lead}
\##############################################################################
BoundaryNorm: For this one you provide the boundaries for your colors,
and the Norm puts the first color in between the first pair, the
second color between the second pair, etc.

## bounds {lead}
even bounds gives a contour-like effect

## <module>#assign:bounds~2 {lead}
uneven bounds changes the colormapping:
