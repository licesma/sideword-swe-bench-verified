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

## fmt {lead~1}
\##############################################################################
Make contour labels with custom level formatters

## fmt {lead~2}
This custom formatter removes trailing zeros, e.g. "1.0" becomes "1", and
then adds a percent sign.

## <module>#assign:fig, ax {lead}
Basic contour plot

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

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.axes.Axes.clabel` / `matplotlib.pyplot.clabel`
   - `matplotlib.ticker.LogFormatterMathtext`
   - `matplotlib.ticker.TickHelper.create_dummy_axis`
