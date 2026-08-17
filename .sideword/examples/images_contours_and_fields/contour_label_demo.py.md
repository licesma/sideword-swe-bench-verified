---
style: plain
---

## <module> {doc}

==================
Contour Label Demo
==================

Illustrate some of the more advanced things that one can do with
contour labels.

See also the :doc:`contour demo example
</gallery/images_contours_and_fields/contour_demo>`.


## delta {lead}
\##############################################################################
Define our surface

## nf {lead~1}
\##############################################################################
Make contour labels using creative float classes
Follows suggestion of Manuel Metz

## nf {lead~2}
Define a class that forces representation of float to look a certain way
This remove trailing zero so '1.0' becomes '1'

## <module>#assign:fig, ax {lead}
Basic contour plot

## <module>#assign:CS.levels {lead}
Recast levels to new class

## <module>#if:plt.rcParams["text.usetex"] {lead}
Label levels with specially formatted floats

## <module>#assign:fig1, ax1 {lead}
\##############################################################################
Label contours with arbitrary strings using a dictionary

## CS1 {lead}
Basic contour plot

## <module>#call:ax1.clabel {lead}
Label every other level using strings

## <module>#assign:fig2, ax2 {lead}
\##############################################################################
Use a Formatter

## <module>#expr:matplotlib.axes.Axes.contour {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown
in this example:
