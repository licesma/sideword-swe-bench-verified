---
style: plain
---

## tripcolor {doc}

    Create a pseudocolor plot of an unstructured triangular grid.

    The triangulation can be specified in one of two ways; either::

      tripcolor(triangulation, ...)

    where triangulation is a :class:`matplotlib.tri.Triangulation`
    object, or

    ::

      tripcolor(x, y, ...)
      tripcolor(x, y, triangles, ...)
      tripcolor(x, y, triangles=triangles, ...)
      tripcolor(x, y, mask=mask, ...)
      tripcolor(x, y, triangles, mask=mask, ...)

    in which case a Triangulation object will be created.  See
    :class:`~matplotlib.tri.Triangulation` for a explanation of these
    possibilities.

    The next argument must be *C*, the array of color values, either
    one per point in the triangulation if color values are defined at
    points, or one per triangle in the triangulation if color values
    are defined at triangles. If there are the same number of points
    and triangles in the triangulation it is assumed that color
    values are defined at points; to force the use of color values at
    triangles use the kwarg ``facecolors=C`` instead of just ``C``.

    *shading* may be 'flat' (the default) or 'gouraud'. If *shading*
    is 'flat' and C values are defined at points, the color values
    used for each triangle are from the mean C of the triangle's
    three points. If *shading* is 'gouraud' then color values must be
    defined at points.

    The remaining kwargs are the same as for
    :meth:`~matplotlib.axes.Axes.pcolor`.
    

## tripcolor#if:facecolors is not None {lead}
C is the colors array defined at either points or faces (i.e. triangles).
If facecolors is None, C are defined at points.
If facecolors is not None, C are defined at faces.

## tripcolor#if:facecolors is None and len(C) == len(tri.triangles) and len(C) != len(tri.x) and shading != 'gouraud' {lead}
If there are a different number of points and triangles in the
triangulation, can omit facecolors kwarg as it is obvious from
length of C whether it refers to points or faces.
Do not do this for gouraud shading.

## tripcolor#if:(facecolors is None and len(C) != len(tri.x)) or (facecolors is not None and len(C) != len(tri.triangles)) {lead}
Check length of C is OK.

## tripcolor#assign:linewidths {lead}
Handling of linewidths, shading, edgecolors and antialiased as
in Axes.pcolor

## tripcolor#if:shading == 'gouraud'/else/assign:maskedTris {lead}
Vertices of triangles.

## tripcolor#if:shading == 'gouraud'/else/if:facecolors is None {lead}
Color values.

## tripcolor#if:shading == 'gouraud'/else/if:facecolors is None/assign:C {lead}
One color per triangle, the mean of the 3 vertex color values.

## tripcolor#if:shading == 'gouraud'/else/if:facecolors is None/elif:tri.mask is not None/assign:C {lead}
Remove color values of masked triangles.
