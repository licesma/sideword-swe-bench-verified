---
style: numpy
---

## triplot {doc}

    Draw an unstructured triangular grid as lines and/or markers.

    Call signatures::

      triplot(triangulation, ...)
      triplot(x, y, [triangles], *, [mask=mask], ...)

    The triangular grid can be specified either by passing a `.Triangulation`
    object as the first parameter, or by passing the points *x*, *y* and
    optionally the *triangles* and a *mask*. If neither of *triangulation* or
    *triangles* are given, the triangulation is calculated on the fly.

    Parameters
    ----------
    triangulation : `.Triangulation`
        An already created triangular grid.
    x, y, triangles, mask
        Parameters defining the triangular grid. See `.Triangulation`.
        This is mutually exclusive with specifying *triangulation*.
    other_parameters
        All other args and kwargs are forwarded to `~.Axes.plot`.

    Returns
    -------
    lines : `~matplotlib.lines.Line2D`
        The drawn triangles edges.
    markers : `~matplotlib.lines.Line2D`
        The drawn marker nodes.
    

## triplot#assign:fmt {lead}
Decode plot format string, e.g., 'ro-'

## triplot#assign:kw {lead}
Insert plot format string into a copy of kwargs (kwargs values prevail).

## triplot#assign:linestyle {lead}
Draw lines without markers.
Note 1: If we drew markers here, most markers would be drawn more than
        once as they belong to several edges.
Note 2: We insert nan values in the flattened edges arrays rather than
        plotting directly (triang.x[edges].T, triang.y[edges].T)
        as it considerably speeds-up code execution.

## triplot#assign:kw_lines/key:marker {trail}
No marker to draw.

## triplot#assign:kw_lines/key:zorder/arg:'zorder' {trail}
Path default zorder is used.

## triplot#assign:marker {lead}
Draw markers separately.

## triplot#assign:kw_markers/key:linestyle {trail}
No line to draw.
