---
style: plain
---

## <module> {doc}

===========
Pcolor Demo
===========

Generating images with :meth:`~.axes.Axes.pcolor`.

Pcolor allows you to generate 2-D image-style plots. Below we will show how
to do so in Matplotlib.


## Z {lead}
\##############################################################################
A simple pcolor demo
--------------------

## <module>#assign:dx, dy {lead~1}
\##############################################################################
Comparing pcolor with similar functions
---------------------------------------

Demonstrates similarities between :meth:`~.axes.Axes.pcolor`,
:meth:`~.axes.Axes.pcolormesh`, :meth:`~.axes.Axes.imshow` and
:meth:`~.axes.Axes.pcolorfast` for drawing quadrilateral grids.

## <module>#assign:dx, dy {lead~2}
make these smaller to increase the resolution

## <module>#assign:y, x {lead}
generate 2 2d grids for the x & y bounds

## <module>#assign:z~2 {lead}
x and y are bounds, so z should be the value *inside* those bounds.
Therefore, remove the last value from the z array.

## N {lead}
\##############################################################################
Pcolor with a log scale
-----------------------

The following shows pcolor plots with a log scale.

## Z1 {lead}
A low hump with a spike coming out.
Needs to have z/colour axis on a log scale so we see both hump and spike.
linear scale only shows the spike.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown
in this example:
