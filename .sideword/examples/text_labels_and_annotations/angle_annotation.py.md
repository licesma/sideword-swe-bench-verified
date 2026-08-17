---
style: numpy
---

## <module> {doc}

===========================
Scale invariant angle label
===========================

This example shows how to create a scale invariant angle annotation. It is
often useful to mark angles between lines or inside shapes with a circular arc.
While Matplotlib provides an `~.patches.Arc`, an inherent problem when directly
using it for such purposes is that an arc being circular in data space is not
necessarily circular in display space. Also, the arc's radius is often best
defined in a coordinate system which is independent of the actual data
coordinates - at least if you want to be able to freely zoom into your plot
without the annotation growing to infinity.

This calls for a solution where the arc's center is defined in data space, but
its radius in a physical unit like points or pixels, or as a ratio of the Axes
dimension. The following ``AngleAnnotation`` class provides such solution.

The example below serves two purposes:

* It provides a ready-to-use solution for the problem of easily drawing angles
  in graphs.
* It shows how to subclass a Matplotlib artist to enhance its functionality, as
  well as giving a hands-on example on how to use Matplotlib's :doc:`transform
  system </tutorials/advanced/transforms_tutorial>`.

If mainly interested in the former, you may copy the below class and jump to
the :ref:`angle-annotation-usage` section.


## <module> {lead}
\########################################################################
AngleAnnotation class
~~~~~~~~~~~~~~~~~~~~~
The essential idea here is to subclass `~.patches.Arc` and set its transform
to the `~.transforms.IdentityTransform`, making the parameters of the arc
defined in pixel space.
We then override the ``Arc``'s attributes ``_center``, ``theta1``,
``theta2``, ``width`` and ``height`` and make them properties, coupling to
internal methods that calculate the respective parameters each time the
attribute is accessed and thereby ensuring that the arc in pixel space stays
synchronized with the input points and size.
For example, each time the arc's drawing method would query its ``_center``
attribute, instead of receiving the same number all over again, it will
instead receive the result of the ``get_center_in_pixels`` method we defined
in the subclass. This method transforms the center in data coordinates to
pixels via the Axes transform ``ax.transData``. The size and the angles are
calculated in a similar fashion, such that the arc changes its shape
automatically when e.g. zooming or panning interactively.

The functionality of this class allows to annotate the arc with a text. This
text is a `~.text.Annotation` stored in an attribute ``text``. Since the
arc's position and radius are defined only at draw time, we need to update
the text's position accordingly. This is done by reimplementing the ``Arc``'s
``draw()`` method to let it call an updating method for the text.

The arc and the text will be added to the provided Axes at instantiation: it
is hence not strictly necessary to keep a reference to it.

## AngleAnnotation {doc}

    Draws an arc between two vectors which appears circular in display space.
    

## AngleAnnotation.__init__ {doc}

        Parameters
        ----------
        xy, p1, p2 : tuple or array of two floats
            Center position and two points. Angle annotation is drawn between
            the two vectors connecting *p1* and *p2* with *xy*, respectively.
            Units are data coordinates.

        size : float
            Diameter of the angle annotation in units specified by *unit*.

        unit : str
            One of the following strings to specify the unit of *size*:

            * "pixels": pixels
            * "points": points, use points instead of pixels to not have a
              dependence on the DPI
            * "axes width", "axes height": relative units of Axes width, height
            * "axes min", "axes max": minimum or maximum of relative Axes
              width, height

        ax : `matplotlib.axes.Axes`
            The Axes to add the angle annotation to.

        text : str
            The text to mark the angle with.

        textposition : {"inside", "outside", "edge"}
            Whether to show the text in- or outside the arc. "edge" can be used
            for custom positions anchored at the arc's edge.

        text_kw : dict
            Dictionary of arguments passed to the Annotation.

        **kwargs
            Further parameters are passed to `matplotlib.patches.Arc`. Use this
            to specify, color, linewidth etc. of the arc.

        

## AngleAnnotation._xydata {trail}
in data coordinates

## AngleAnnotation.get_center_in_pixels {doc}
return center in pixels

## AngleAnnotation.set_center {doc}
set center in data coordinates

## AngleAnnotation._center {lead}
Redefine attributes of the Arc to always give values in pixel space

## AngleAnnotation.draw {lead}
The following two methods are needed to update the text position.

## <module>#assign:fig, ax {lead}
\########################################################################
.. _angle-annotation-usage:

Usage
~~~~~

Required arguments to ``AngleAnnotation`` are the center of the arc, *xy*,
and two points, such that the arc spans between the two vectors connecting
*p1* and *p2* with *xy*, respectively. Those are given in data coordinates.
Further arguments are the *size* of the arc and its *unit*. Additionally, a
*text* can be specified, that will be drawn either in- or outside of the arc,
according to the value of *textposition*. Usage of those arguments is shown
below.

## <module>#call:fig.canvas.draw~1 {trail}
Need to draw the figure to define renderer

## center {lead}
Plot two crossing lines and label each angle between them with the above
``AngleAnnotation`` tool.

## p {lead}
Showcase some styling options for the angle arc, as well as the text.

## plot_angle {lead~1}
\########################################################################
``AngleLabel`` options
~~~~~~~~~~~~~~~~~~~~~~

The *textposition* and *unit* keyword arguments may be used to modify the
location of the text label, as shown below:

## plot_angle {lead~2}
Helper function to draw angle easily.

## <module>#call:fig.canvas.draw~2 {trail}
Need to draw the figure to define renderer

## <module>#call:ax1.margins {lead}
Showcase different text positions.

## <module>#call:ax2.margins {lead}
Showcase different size units. The effect of this can best be observed
by interactively changing the figure size

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches.Arc`
   - `matplotlib.axes.Axes.annotate` / `matplotlib.pyplot.annotate`
   - `matplotlib.text.Annotation`
   - `matplotlib.transforms.IdentityTransform`
   - `matplotlib.transforms.TransformedBbox`
   - `matplotlib.transforms.Bbox`
