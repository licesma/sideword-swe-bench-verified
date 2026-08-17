---
style: plain
---

## <module> {doc}

============
Custom scale
============

Create a custom scale, by implementing the scaling use for latitude data in a
Mercator Projection.

Unless you are making special use of the `~.Transform` class, you probably
don't need to use this verbose method, and instead can use
`~.matplotlib.scale.FuncScale` and the ``'function'`` option of
`~.matplotlib.axes.Axes.set_xscale` and `~.matplotlib.axes.Axes.set_yscale`.
See the last example in :doc:`/gallery/scales/scales`.


## <module>#assign:rcParams['axes.axisbelow'] {lead}
BUG: this example fails with any other setting of axisbelow

## MercatorLatitudeScale {doc}

    Scales data in range -pi/2 to pi/2 (-90 to 90 degrees) using
    the system used to scale latitudes in a Mercator projection.

    The scale function:
      ln(tan(y) + sec(y))

    The inverse scale function:
      atan(sinh(y))

    Since the Mercator scale tends to infinity at +/- 90 degrees,
    there is user-defined threshold, above and below which nothing
    will be plotted.  This defaults to +/- 85 degrees.

    source:
    http://en.wikipedia.org/wiki/Mercator_projection
    

## MercatorLatitudeScale.name {lead}
The scale class must have a member ``name`` that defines the string used
to select the scale.  For example, ``gca().set_yscale("mercator")`` would
be used to select this scale.

## MercatorLatitudeScale.__init__ {doc}

        Any keyword arguments passed to ``set_xscale`` and ``set_yscale`` will
        be passed along to the scale's constructor.

        thresh: The degree above which to crop the data.
        

## MercatorLatitudeScale.get_transform {doc}

        Override this method to return a new instance that does the
        actual transformation of the data.

        The MercatorLatitudeTransform class is defined below as a
        nested class of this one.
        

## MercatorLatitudeScale.set_default_locators_and_formatters {doc}

        Override to set up the locators and formatters to use with the
        scale.  This is only required if the scale requires custom
        locators and formatters.  Writing custom locators and
        formatters is rather outside the scope of this example, but
        there are many helpful examples in ``ticker.py``.

        In our case, the Mercator example uses a fixed locator from
        -90 to 90 degrees and a custom formatter class to put convert
        the radians to degrees and put a degree symbol after the
        value::
        

## MercatorLatitudeScale.limit_range_for_scale {doc}

        Override to limit the bounds of the axis to the domain of the
        transform.  In the case of Mercator, the bounds should be
        limited to the threshold that was passed in.  Unlike the
        autoscaling provided by the tick locators, this range limiting
        will always be adhered to, whether the axis range is set
        manually, determined automatically or changed through panning
        and zooming.
        

## MercatorLatitudeScale.MercatorLatitudeTransform.input_dims {lead}
There are two value members that must be defined.
``input_dims`` and ``output_dims`` specify number of input
dimensions and output dimensions to the transformation.
These are used by the transformation framework to do some
error checking and prevent incompatible transformations from
being connected together.  When defining transforms for a
scale, which are, by definition, separable and have only one
dimension, these members should always be set to 1.

## MercatorLatitudeScale.MercatorLatitudeTransform.transform_non_affine {doc}

            This transform takes an Nx1 ``numpy`` array and returns a
            transformed copy.  Since the range of the Mercator scale
            is limited by the user-specified threshold, the input
            array must be masked to contain only valid values.
            ``matplotlib`` will handle masked arrays and remove the
            out-of-range data from the plot.  Importantly, the
            ``transform`` method *must* return an array that is the
            same shape as the input array, since these values need to
            remain synchronized with values in the other dimension.
            

## MercatorLatitudeScale.MercatorLatitudeTransform.inverted {doc}

            Override this method so matplotlib knows how to get the
            inverse transform for this transform.
            

## <module>#call:mscale.register_scale {lead}
Now that the Scale class has been defined, it must be registered so
that ``matplotlib`` can find it.
