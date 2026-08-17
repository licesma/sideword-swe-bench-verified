---
style: numpy
---

## tripcolor {doc}

    Create a pseudocolor plot of an unstructured triangular grid.

    Call signatures::

      tripcolor(triangulation, c, *, ...)
      tripcolor(x, y, c, *, [triangles=triangles], [mask=mask], ...)

    The triangular grid can be specified either by passing a `.Triangulation`
    object as the first parameter, or by passing the points *x*, *y* and
    optionally the *triangles* and a *mask*. See `.Triangulation` for an
    explanation of these parameters.

    It is possible to pass the triangles positionally, i.e.
    ``tripcolor(x, y, triangles, c, ...)``. However, this is discouraged.
    For more clarity, pass *triangles* via keyword argument.

    If neither of *triangulation* or *triangles* are given, the triangulation
    is calculated on the fly. In this case, it does not make sense to provide
    colors at the triangle faces via *c* or *facecolors* because there are
    multiple possible triangulations for a group of points and you don't know
    which triangles will be constructed.

    Parameters
    ----------
    triangulation : `.Triangulation`
        An already created triangular grid.
    x, y, triangles, mask
        Parameters defining the triangular grid. See `.Triangulation`.
        This is mutually exclusive with specifying *triangulation*.
    c : array-like
        The color values, either for the points or for the triangles. Which one
        is automatically inferred from the length of *c*, i.e. does it match
        the number of points or the number of triangles. If there are the same
        number of points and triangles in the triangulation it is assumed that
        color values are defined at points; to force the use of color values at
        triangles use the keyword argument ``facecolors=c`` instead of just
        ``c``.
        This parameter is position-only.
    facecolors : array-like, optional
        Can be used alternatively to *c* to specify colors at the triangle
        faces. This parameter takes precedence over *c*.
    shading : {'flat', 'gouraud'}, default: 'flat'
        If  'flat' and the color values *c* are defined at points, the color
        values used for each triangle are from the mean c of the triangle's
        three points. If *shading* is 'gouraud' then color values must be
        defined at points.
    other_parameters
        All other parameters are the same as for `~.Axes.pcolor`.
    

## tripcolor#if:facecolors is not None {lead}
Parse the color to be in one of (the other variable will be None):
- facecolors: if specified at the triangle faces
- point_colors: if specified at the points

## tripcolor#if:facecolors is not None/else/if:not args {lead}
Color from positional parameter c

## tripcolor#if:facecolors is not None/else/if:len(c) == len(tri.x)/assign:point_colors {lead}
having this before the len(tri.triangles) comparison gives
precedence to nodes if there are as many nodes as triangles

## tripcolor#assign:linewidths {lead}
Handling of linewidths, shading, edgecolors and antialiased as
in Axes.pcolor

## tripcolor#if:shading == 'gouraud'/else {trail}
'flat'

## tripcolor#if:shading == 'gouraud'/else/assign:maskedTris {lead}
Vertices of triangles.

## tripcolor#if:shading == 'gouraud'/else/if:facecolors is None {lead}
Color values.

## tripcolor#if:shading == 'gouraud'/else/if:facecolors is None/assign:colors {lead}
One color per triangle, the mean of the 3 vertex color values.

## tripcolor#if:shading == 'gouraud'/else/if:facecolors is None/elif:tri.mask is not None/assign:colors {lead}
Remove color values of masked triangles.
