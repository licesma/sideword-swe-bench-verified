---
style: plain
---

## <module> {doc}

======================================
Thresholding an Image with RangeSlider
======================================

Using the RangeSlider widget to control the thresholding of an image.

The RangeSlider widget can be used similarly to the `.widgets.Slider`
widget. The major difference is that RangeSlider's ``val`` attribute
is a tuple of floats ``(lower val, upper val)`` rather than a single float.

See :doc:`/gallery/widgets/slider_demo` for an example of using
a ``Slider`` to control a single float.

See :doc:`/gallery/widgets/slider_snap_demo` for an example of having
the ``Slider`` snap to discrete values.


## <module>#call:np.random.seed {lead}
generate a fake image

## slider_ax {lead}
Create the RangeSlider

## lower_limit_line {lead}
Create the Vertical lines on the histogram

## update#param:val {post}
The val passed to a callback by the RangeSlider will
be a tuple of (min, max)

## update#assign:im.norm.vmin {lead}
Update the image's colormap

## update#call:lower_limit_line.set_xdata {lead}
Update the position of the vertical lines

## update#call:fig.canvas.draw_idle {lead}
Redraw the figure to ensure it updates

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.widgets.RangeSlider`
