---
style: numpy
---

## <module> {doc}

==============
Filled polygon
==============

`~.Axes.fill()` draws a filled polygon based on lists of point
coordinates *x*, *y*.

This example uses the `Koch snowflake`_ as an example polygon.

.. _Koch snowflake: https://en.wikipedia.org/wiki/Koch_snowflake



## koch_snowflake {doc}

    Return two lists x, y of point coordinates of the Koch snowflake.

    Parameters
    ----------
    order : int
        The recursion depth.
    scale : float
        The extent of the snowflake (edge length of the base triangle).
    

## koch_snowflake._koch_snowflake_complex#if:order == 0/assign:angles {lead}
initial triangle

## koch_snowflake._koch_snowflake_complex#if:order == 0/else/assign:p1/arg:order - 1 {trail}
start points

## koch_snowflake._koch_snowflake_complex#if:order == 0/else/assign:p2/arg:p1 {trail}
end points

## koch_snowflake._koch_snowflake_complex#if:order == 0/else/assign:dp {trail}
connection vectors

## <module>#assign:x, y~1 {lead}
\##############################################################################
Basic usage:

## <module>#assign:x, y~2 {lead}
\##############################################################################
Use keyword arguments *facecolor* and *edgecolor* to modify the colors
of the polygon. Since the *linewidth* of the edge is 0 in the default
Matplotlib style, we have to set it as well for the edge to become visible.

## <module> {post}
\##############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.fill` / `matplotlib.pyplot.fill`
   - `matplotlib.axes.Axes.axis` / `matplotlib.pyplot.axis`
