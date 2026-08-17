---
style: plain
---

## <module> {doc}

=============================
Customized Colorbars Tutorial
=============================

This tutorial shows how to build and customize standalone colorbars, i.e.
without an attached plot.

Customized Colorbars
====================

A `~.Figure.colorbar` needs a "mappable" (`matplotlib.cm.ScalarMappable`)
object (typically, an image) which indicates the colormap and the norm to be
used.  In order to create a colorbar without an attached image, one can instead
use a `.ScalarMappable` with no associated data.

Basic continuous colorbar
-------------------------

Here we create a basic continuous colorbar with ticks and labels.

The arguments to the `~.Figure.colorbar` call are the `.ScalarMappable`
(constructed using the *norm* and *cmap* arguments), the axes where the
colorbar should be drawn, and the colorbar's orientation.

For more information see the :mod:`~matplotlib.colorbar` API.


## <module>#assign:fig, ax~2 {lead}
\##############################################################################
Extended colorbar with continuous colorscale
--------------------------------------------

The second example shows how to make a discrete colorbar based on a
continuous cmap. With the "extend" keyword argument the appropriate colors
are chosen to fill the colorspace, including the extensions:

## <module>#assign:fig, ax~3 {lead}
\##############################################################################
Discrete intervals colorbar
---------------------------

The third example illustrates the use of a
:class:`~matplotlib.colors.ListedColormap` which generates a colormap from a
set of listed colors, `.colors.BoundaryNorm` which generates a colormap
index based on discrete intervals and extended ends to show the "over" and
"under" value colors. Over and under are used to display data outside of the
normalized [0, 1] range. Here we pass colors as gray shades as a string
encoding a float in the 0-1 range.

If a :class:`~matplotlib.colors.ListedColormap` is used, the length of the
bounds array must be one greater than the length of the color list. The
bounds must be monotonically increasing.

This time we pass additional arguments to
`~.Figure.colorbar`. For the out-of-range values to display on the colorbar
without using the *extend* keyword with
`.colors.BoundaryNorm`, we have to use the *extend* keyword argument directly
in the colorbar call.  Here we also
use the spacing argument to make
the length of each colorbar segment proportional to its corresponding
interval.

## <module>#assign:fig, ax~4 {lead}
\##############################################################################
Colorbar with custom extension lengths
--------------------------------------

Here we illustrate the use of custom length colorbar extensions, on a
colorbar with discrete intervals. To make the length of each extension the
same as the length of the interior colors, use ``extendfrac='auto'``.
