---
style: plain
---

## <module> {doc}

============
Contour Demo
============

Illustrate simple contour plotting, contours on an image with
a colorbar for the contours, and labelled contours.

See also the :doc:`contour image example
</gallery/images_contours_and_fields/contour_image>`.


## <module>#assign:fig, ax~1 {lead}
\##############################################################################
Create a simple contour plot with labels using default colors.  The inline
argument to clabel will control whether the labels are draw over the line
segments of the contour, removing the lines beneath the label.

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
Contour labels can be placed manually by providing list of positions (in data
coordinate).  See :doc:`/gallery/event_handling/ginput_manual_clabel_sgskip`
for interactive placement.

## <module>#assign:fig, ax~3 {lead}
\##############################################################################
You can force all the contours to be the same color.

## <module>#assign:CS~3/arg:X {trail}
Negative contours default to dashed.

## <module>#assign:plt.rcParams['contour.negative_linestyle'] {lead}
\##############################################################################
You can set negative contours to be solid instead of dashed:

## <module>#assign:CS~4/arg:X {trail}
Negative contours default to dashed.

## <module>#assign:fig, ax~5 {lead}
\##############################################################################
And you can manually specify the colors of the contour

## <module>#assign:fig, ax~6 {lead}
\##############################################################################
Or you can use a colormap to specify the colors; the default
colormap will be used for the contour lines

## <module>#call:CS.collections[6].set_linewidth {lead}
Thicken the zero contour.

## <module>#call:ax.clabel~6/arg:CS {trail}
label every second level

## CB {lead}
make a colorbar for the contour lines

## CBI {lead}
We can still add a colorbar for the image, too.

## <module>#assign:l, b, w, h {lead}
This makes the original colorbar look a bit out of place,
so let's improve its position.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.axes.Axes.clabel` / `matplotlib.pyplot.clabel`
   - `matplotlib.axes.Axes.get_position`
   - `matplotlib.axes.Axes.set_position`
