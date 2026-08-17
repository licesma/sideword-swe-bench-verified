---
style: numpy
---

## <module> {doc}

Scales define the distribution of data values on an axis, e.g. a log scaling.
They are defined as subclasses of `ScaleBase`.

See also `.axes.Axes.set_xscale` and the scales examples in the documentation.

See :doc:`/gallery/scales/custom_scale` for a full example of defining a custom
scale.

Matplotlib also supports non-separable transformations that operate on both
`~.axis.Axis` at the same time.  They are known as projections, and defined in
`matplotlib.projections`.


## ScaleBase {doc}

    The base class for all scales.

    Scales are separable transformations, working on a single dimension.

    Subclasses should override

    :attr:`name`
        The scale's name.
    :meth:`get_transform`
        A method returning a `.Transform`, which converts data coordinates to
        scaled coordinates.  This transform should be invertible, so that e.g.
        mouse positions can be converted back to data coordinates.
    :meth:`set_default_locators_and_formatters`
        A method that sets default locators and formatters for an `~.axis.Axis`
        that uses this scale.
    :meth:`limit_range_for_scale`
        An optional method that "fixes" the axis range to acceptable values,
        e.g. restricting log-scaled axes to positive values.
    

## ScaleBase.__init__ {doc}

        Construct a new scale.

        Notes
        -----
        The following note is for scale implementors.

        For back-compatibility reasons, scales take an `~matplotlib.axis.Axis`
        object as first argument.  However, this argument should not
        be used: a single scale object should be usable by multiple
        `~matplotlib.axis.Axis`\es at the same time.
        

## ScaleBase.get_transform {doc}

        Return the `.Transform` object associated with this scale.
        

## ScaleBase.set_default_locators_and_formatters {doc}

        Set the locators and formatters of *axis* to instances suitable for
        this scale.
        

## ScaleBase.limit_range_for_scale {doc}

        Return the range *vmin*, *vmax*, restricted to the
        domain supported by this scale (if any).

        *minpos* should be the minimum positive value in the data.
        This is used by log scales to determine a minimum value.
        

## LinearScale {doc}

    The default linear scale.
    

## LinearScale.__init__#param:self {post}
This method is present only to prevent inheritance of the base class'
constructor docstring, which would otherwise end up interpolated into
the docstring of Axis.set_scale.

## LinearScale.__init__ {doc}

        

## LinearScale.set_default_locators_and_formatters#call:axis.set_major_locator {lead}
docstring inherited

## LinearScale.set_default_locators_and_formatters#if:axis.axis_name == 'x' and mpl.rcParams['xtick.minor.visible'] or axis.axis_name == 'y' and mpl.rcParams['ytick.minor.visible'] {lead}
update the minor locator for x and y axis based on rcParams

## LinearScale.get_transform {doc}

        Return the transform for linear scaling, which is just the
        `~matplotlib.transforms.IdentityTransform`.
        

## FuncTransform {doc}

    A simple transform that takes and arbitrary function for the
    forward and inverse transform.
    

## FuncTransform.__init__ {doc}

        Parameters
        ----------
        forward : callable
            The forward function for the transform.  This function must have
            an inverse and, for best behavior, be monotonic.
            It must have the signature::

               def forward(values: array-like) -> array-like

        inverse : callable
            The inverse of the forward function.  Signature as ``forward``.
        

## FuncScale {doc}

    Provide an arbitrary scale with user-supplied function for the axis.
    

## FuncScale.__init__ {doc}

        Parameters
        ----------
        axis : `~matplotlib.axis.Axis`
            The axis for the scale.
        functions : (callable, callable)
            two-tuple of the forward and inverse functions for the scale.
            The forward function must be monotonic.

            Both functions must have the signature::

               def forward(values: array-like) -> array-like
        

## FuncScale.get_transform {doc}
Return the `.FuncTransform` associated with this scale.

## FuncScale.set_default_locators_and_formatters#call:axis.set_major_locator {lead}
docstring inherited

## FuncScale.set_default_locators_and_formatters#if:axis.axis_name == 'x' and mpl.rcParams['xtick.minor.visible'] or axis.axis_name == 'y' and mpl.rcParams['ytick.minor.visible'] {lead}
update the minor locator for x and y axis based on rcParams

## LogTransform.transform_non_affine#with:np.errstate(divide="ignore", invalid="ignore") {lead}
Ignore invalid values due to nans being passed to the transform.

## LogTransform.transform_non_affine#with:np.errstate(divide="ignore", invalid="ignore")/if:log {trail}
If possible, do everything in a single call to NumPy.

## LogTransform.transform_non_affine#with:np.errstate(divide="ignore", invalid="ignore")/if:self._clip/assign:out[a <= 0] {lead}
SVG spec says that conforming viewers must support values up
to 3.4e38 (C float); however experiments suggest that
Inkscape (which uses cairo for rendering) runs into cairo's
24-bit limit (which is apparently shared by Agg).
Ghostscript (used for pdf rendering appears to overflow even
earlier, with the max value around 2 ** 15 for the tests to
pass. On the other hand, in practice, we want to clip beyond
    np.log10(np.nextafter(0, 1)) ~ -323
so 1000 seems safe.

## LogScale {doc}

    A standard logarithmic scale.  Care is taken to only plot positive values.
    

## LogScale.__init__ {doc}

        Parameters
        ----------
        axis : `~matplotlib.axis.Axis`
            The axis for the scale.
        base : float, default: 10
            The base of the logarithm.
        nonpositive : {'clip', 'mask'}, default: 'clip'
            Determines the behavior for non-positive values. They can either
            be masked as invalid, or clipped to a very small positive number.
        subs : sequence of int, default: None
            Where to place the subticks between each major tick.  For example,
            in a log10 scale, ``[2, 3, 4, 5, 6, 7, 8, 9]`` will place 8
            logarithmically spaced minor ticks between each major tick.
        

## LogScale.set_default_locators_and_formatters#call:axis.set_major_locator {lead}
docstring inherited

## LogScale.get_transform {doc}
Return the `.LogTransform` associated with this scale.

## LogScale.limit_range_for_scale {doc}
Limit the domain to positive values.

## LogScale.limit_range_for_scale#if:not np.isfinite(minpos)/assign:minpos {trail}
Should rarely (if ever) have a visible effect.

## FuncScaleLog {doc}

    Provide an arbitrary scale with user-supplied function for the axis and
    then put on a logarithmic axes.
    

## FuncScaleLog.__init__ {doc}

        Parameters
        ----------
        axis : `matplotlib.axis.Axis`
            The axis for the scale.
        functions : (callable, callable)
            two-tuple of the forward and inverse functions for the scale.
            The forward function must be monotonic.

            Both functions must have the signature::

                def forward(values: array-like) -> array-like

        base : float, default: 10
            Logarithmic base of the scale.
        

## FuncScaleLog.base#return {trail}
Base of the LogTransform.

## FuncScaleLog.get_transform {doc}
Return the `.Transform` associated with this scale.

## SymmetricalLogScale {doc}

    The symmetrical logarithmic scale is logarithmic in both the
    positive and negative directions from the origin.

    Since the values close to zero tend toward infinity, there is a
    need to have a range around zero that is linear.  The parameter
    *linthresh* allows the user to specify the size of this range
    (-*linthresh*, *linthresh*).

    Parameters
    ----------
    base : float, default: 10
        The base of the logarithm.

    linthresh : float, default: 2
        Defines the range ``(-x, x)``, within which the plot is linear.
        This avoids having the plot go to infinity around zero.

    subs : sequence of int
        Where to place the subticks between each major tick.
        For example, in a log10 scale: ``[2, 3, 4, 5, 6, 7, 8, 9]`` will place
        8 logarithmically spaced minor ticks between each major tick.

    linscale : float, optional
        This allows the linear range ``(-linthresh, linthresh)`` to be
        stretched relative to the logarithmic range. Its value is the number of
        decades to use for each half of the linear range. For example, when
        *linscale* == 1.0 (the default), the space used for the positive and
        negative halves of the linear range will be equal to one decade in
        the logarithmic range.
    

## SymmetricalLogScale.set_default_locators_and_formatters#call:axis.set_major_locator {lead}
docstring inherited

## SymmetricalLogScale.get_transform {doc}
Return the `.SymmetricalLogTransform` associated with this scale.

## AsinhTransform {doc}
Inverse hyperbolic-sine transformation used by `.AsinhScale`

## InvertedAsinhTransform {doc}
Hyperbolic sine transformation used by `.AsinhScale`

## AsinhScale {doc}

    A quasi-logarithmic scale based on the inverse hyperbolic sine (asinh)

    For values close to zero, this is essentially a linear scale,
    but for large magnitude values (either positive or negative)
    it is asymptotically logarithmic. The transition between these
    linear and logarithmic regimes is smooth, and has no discontinuities
    in the function gradient in contrast to
    the `.SymmetricalLogScale` ("symlog") scale.

    Specifically, the transformation of an axis coordinate :math:`a` is
    :math:`a \\rightarrow a_0 \\sinh^{-1} (a / a_0)` where :math:`a_0`
    is the effective width of the linear region of the transformation.
    In that region, the transformation is
    :math:`a \\rightarrow a + \\mathcal{O}(a^3)`.
    For large values of :math:`a` the transformation behaves as
    :math:`a \\rightarrow a_0 \\, \\mathrm{sgn}(a) \\ln |a| + \\mathcal{O}(1)`.

    .. note::

       This API is provisional and may be revised in the future
       based on early user feedback.
    

## AsinhScale.__init__ {doc}

        Parameters
        ----------
        linear_width : float, default: 1
            The scale parameter (elsewhere referred to as :math:`a_0`)
            defining the extent of the quasi-linear region,
            and the coordinate values beyond which the transformation
            becomes asymptotically logarithmic.
        base : int, default: 10
            The number base used for rounding tick locations
            on a logarithmic scale. If this is less than one,
            then rounding is to the nearest integer multiple
            of powers of ten.
        subs : sequence of int
            Multiples of the number base used for minor ticks.
            If set to 'auto', this will use built-in defaults,
            e.g. (2, 5) for base=10.
        

## LogitTransform.transform_non_affine {doc}
logit transform (base 10), masked or clipped

## LogitTransform.transform_non_affine#if:self._clip {trail}
See LogTransform for choice of clip value.

## LogisticTransform.transform_non_affine {doc}
logistic transform (base 10)

## LogitScale {doc}

    Logit scale for data between zero and one, both excluded.

    This scale is similar to a log scale close to zero and to one, and almost
    linear around 0.5. It maps the interval ]0, 1[ onto ]-infty, +infty[.
    

## LogitScale.__init__ {doc}

        Parameters
        ----------
        axis : `matplotlib.axis.Axis`
            Currently unused.
        nonpositive : {'mask', 'clip'}
            Determines the behavior for values beyond the open interval ]0, 1[.
            They can either be masked as invalid, or clipped to a number very
            close to 0 or 1.
        use_overline : bool, default: False
            Indicate the usage of survival notation (\overline{x}) in place of
            standard notation (1-x) for probability close to one.
        one_half : str, default: r"\frac{1}{2}"
            The string used for ticks formatter to represent 1/2.
        

## LogitScale.get_transform {doc}
Return the `.LogitTransform` associated with this scale.

## LogitScale.set_default_locators_and_formatters#call:axis.set_major_locator {lead}
docstring inherited
..., 0.01, 0.1, 0.5, 0.9, 0.99, ...

## LogitScale.limit_range_for_scale {doc}

        Limit the domain to values between 0 and 1 (excluded).
        

## LogitScale.limit_range_for_scale#if:not np.isfinite(minpos)/assign:minpos {trail}
Should rarely (if ever) have a visible effect.

## get_scale_names {doc}
Return the names of the available scales.

## scale_factory {doc}

    Return a scale class by name.

    Parameters
    ----------
    scale : {%(names)s}
    axis : `matplotlib.axis.Axis`
    

## register_scale {doc}

    Register a new kind of scale.

    Parameters
    ----------
    scale_class : subclass of `ScaleBase`
        The scale to register.
    

## _get_scale_docs {doc}

    Helper function for generating docstrings related to scales.
    
