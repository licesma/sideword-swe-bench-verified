---
style: plain
---

## triplot {doc}

    Draw a unstructured triangular grid as lines and/or markers.

    The triangulation to plot can be specified in one of two ways;
    either::

      triplot(triangulation, ...)

    where triangulation is a :class:`matplotlib.tri.Triangulation`
    object, or

    ::

      triplot(x, y, ...)
      triplot(x, y, triangles, ...)
      triplot(x, y, triangles=triangles, ...)
      triplot(x, y, mask=mask, ...)
      triplot(x, y, triangles, mask=mask, ...)

    in which case a Triangulation object will be created.  See
    :class:`~matplotlib.tri.Triangulation` for a explanation of these
    possibilities.

    The remaining args and kwargs are the same as for
    :meth:`~matplotlib.axes.Axes.plot`.

    Return a list of 2 :class:`~matplotlib.lines.Line2D` containing
    respectively:

        - the lines plotted for triangles edges
        - the markers plotted for triangles nodes
    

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
