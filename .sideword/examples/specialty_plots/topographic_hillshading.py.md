---
style: plain
---

## <module> {doc}

=======================
Topographic hillshading
=======================

Demonstrates the visual effect of varying blend mode and vertical exaggeration
on "hillshaded" plots.

Note that the "overlay" and "soft" blend modes work well for complex surfaces
such as this example, while the default "hsv" blend mode works best for smooth
surfaces such as many mathematical functions.

In most cases, hillshading is used purely for visual purposes, and *dx*/*dy*
can be safely ignored. In that case, you can tweak *vert_exag* (vertical
exaggeration) by trial and error to give the desired visual effect. However,
this example demonstrates how to use the *dx* and *dy* kwargs to ensure that
the *vert_exag* parameter is the true vertical exaggeration.


## <module>#with:np.load(get_sample_data('jacksboro_fault_dem.npz'))/assign:dx, dy {lead}
-- Optional dx and dy for accurate vertical exaggeration ----------------
If you need topographically accurate vertical exaggeration, or you don't
want to guess at what *vert_exag* should be, you'll need to specify the
cellsize of the grid (i.e. the *dx* and *dy* parameters).  Otherwise, any
*vert_exag* value you specify will be relative to the grid spacing of
your input data (in other words, *dx* and *dy* default to 1.0, and
*vert_exag* is calculated relative to those parameters).  Similarly, *dx*
and *dy* are assumed to be in the same units as your input z-values.
Therefore, we'll need to convert the given dx and dy from decimal degrees
to meters.

## dx {post}
-------------------------------------------------------------------------

## ls {lead}
Shade from the northwest, with the sun 45 degrees from horizontal

## <module>#for:col, ve in zip(axes.T, [0.1, 1, 10]) {lead}
Vary vertical exaggeration and blend mode and plot all combinations

## <module>#for:col, ve in zip(axes.T, [0.1, 1, 10])/call:col[0].imshow {lead}
Show the hillshade intensity image in the first row

## <module>#for:col, ve in zip(axes.T, [0.1, 1, 10])/for:ax, mode in zip(col[1:], ['hsv', 'overlay', 'soft']) {lead}
Place hillshaded plots with different blend modes in the rest of the rows

## <module>#for:ax, ve in zip(axes[0], [0.1, 1, 10]) {lead}
Label rows and columns

## <module>#call:axes[0, 1].annotate {lead}
Group labels...
