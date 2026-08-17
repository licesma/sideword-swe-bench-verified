---
style: plain
---

## <module> {doc}

============================
Affine transform of an image
============================


Prepending an affine transformation (`~.transforms.Affine2D`) to the :ref:`data
transform <data-coords>` of an image allows to manipulate the image's shape and
orientation.  This is an example of the concept of :ref:`transform chaining
<transformation-pipeline>`.

The image of the output should have its boundary match the dashed yellow
rectangle.


## do_plot#assign:x1, x2, y1, y2 {lead}
display intended extent of the image

## <module>#assign:fig, ((ax1, ax2), (ax3, ax4)) {lead}
prepare image and figure

## <module>#call:do_plot~1 {lead}
image rotation

## <module>#call:do_plot~2 {lead}
image skew

## <module>#call:do_plot~3 {lead}
scale and reflection

## <module>#call:do_plot~4 {lead}
everything and a translation

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.transforms.Affine2D`
