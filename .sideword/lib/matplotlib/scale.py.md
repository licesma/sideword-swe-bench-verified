---
style: numpy
---

## ScaleBase {doc}

    The base class for all scales.

    Scales are separable transformations, working on a single dimension.

    Any subclasses will want to override:

      - :attr:`name`
      - :meth:`get_transform`
      - :meth:`set_default_locators_and_formatters`

    And optionally:
      - :meth:`limit_range_for_scale`
    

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

        Return the :class:`~matplotlib.transforms.Transform` object
        associated with this scale.
        

## ScaleBase.set_default_locators_and_formatters {doc}

        Set the :class:`~matplotlib.ticker.Locator` and
        :class:`~matplotlib.ticker.Formatter` objects on the given
        axis to match this scale.
        

## ScaleBase.limit_range_for_scale {doc}

        Returns the range *vmin*, *vmax*, possibly limited to the
        domain supported by this scale.

        *minpos* should be the minimum positive value in the data.
         This is used by log scales to determine a minimum value.
        

## LinearScale {doc}

    The default linear scale.
    

## LinearScale.__init__#call:super().__init__ {lead}
This method is present only to prevent inheritance of the base class'
constructor docstring, which would otherwise end up interpolated into
the docstring of Axis.set_scale.

## LinearScale.__init__ {doc}

        

## LinearScale.set_default_locators_and_formatters {doc}

        Set the locators and formatters to reasonable defaults for
        linear scaling.
        

## LinearScale.set_default_locators_and_formatters#if:axis.axis_name == 'x' and rcParams['xtick.minor.visible'] or axis.axis_name == 'y' and rcParams['ytick.minor.visible'] {lead}
update the minor locator for x and y axis based on rcParams

## LinearScale.get_transform {doc}

        The transform for linear scaling is just the
        :class:`~matplotlib.transforms.IdentityTransform`.
        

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

        axis: the axis for the scale

        functions : (callable, callable)
            two-tuple of the forward and inverse functions for the scale.
            The forward function must be monotonic.

            Both functions must have the signature::

               def forward(values: array-like) -> array-like
        

## FuncScale.get_transform {doc}

        The transform for arbitrary scaling
        

## FuncScale.set_default_locators_and_formatters {doc}

        Set the locators and formatters to the same defaults as the
        linear scale.
        

## FuncScale.set_default_locators_and_formatters#if:axis.axis_name == 'x' and rcParams['xtick.minor.visible'] or axis.axis_name == 'y' and rcParams['ytick.minor.visible'] {lead}
update the minor locator for x and y axis based on rcParams

## LogTransform.transform_non_affine#with:np.errstate(divide="ignore", invalid="ignore") {lead}
Ignore invalid values due to nans being passed to the transform.

## LogTransform.transform_non_affine#with:np.errstate(divide="ignore", invalid="ignore")/if:log {trail}
If possible, do everything in a single call to Numpy.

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
    

## LogScale.LogTransformBase {lead}
compatibility shim

## LogScale.__init__ {doc}

        *basex*/*basey*:
           The base of the logarithm

        *nonposx*/*nonposy*: {'mask', 'clip'}
          non-positive values in *x* or *y* can be masked as
          invalid, or clipped to a very small positive number

        *subsx*/*subsy*:
           Where to place the subticks between each major tick.
           Should be a sequence of integers.  For example, in a log10
           scale: ``[2, 3, 4, 5, 6, 7, 8, 9]``

           will place 8 logarithmically spaced minor ticks between
           each major tick.
        

## LogScale.set_default_locators_and_formatters {doc}

        Set the locators and formatters to specialized versions for
        log scaling.
        

## LogScale.get_transform {doc}

        Return a :class:`~matplotlib.transforms.Transform` instance
        appropriate for the given logarithm base.
        

## LogScale.limit_range_for_scale {doc}

        Limit the domain to positive values.
        

## LogScale.limit_range_for_scale#if:not np.isfinite(minpos)/assign:minpos {trail}
This value should rarely if ever

## LogScale.limit_range_for_scale#if:not np.isfinite(minpos)/assign:minpos {post}
end up with a visible effect.

## FuncScaleLog {doc}

    Provide an arbitrary scale with user-supplied function for the axis and
    then put on a logarithmic axes.
    

## FuncScaleLog.__init__ {doc}

        Parameters
        ----------

        axis: the axis for the scale

        functions : (callable, callable)
            two-tuple of the forward and inverse functions for the scale.
            The forward function must be monotonic.

            Both functions must have the signature::

                def forward(values: array-like) -> array-like

        base : float
            logarithmic base of the scale (default = 10)

        

## FuncScaleLog.base#return {trail}
Base of the LogTransform.

## FuncScaleLog.get_transform {doc}

        The transform for arbitrary scaling
        

## SymmetricalLogScale {doc}

    The symmetrical logarithmic scale is logarithmic in both the
    positive and negative directions from the origin.

    Since the values close to zero tend toward infinity, there is a
    need to have a range around zero that is linear.  The parameter
    *linthresh* allows the user to specify the size of this range
    (-*linthresh*, *linthresh*).

    Parameters
    ----------
    basex, basey : float
        The base of the logarithm. Defaults to 10.

    linthreshx, linthreshy : float
        Defines the range ``(-x, x)``, within which the plot is linear.
        This avoids having the plot go to infinity around zero. Defaults to 2.

    subsx, subsy : sequence of int
        Where to place the subticks between each major tick.
        For example, in a log10 scale: ``[2, 3, 4, 5, 6, 7, 8, 9]`` will place
        8 logarithmically spaced minor ticks between each major tick.

    linscalex, linscaley : float, optional
        This allows the linear range ``(-linthresh, linthresh)`` to be
        stretched relative to the logarithmic range. Its value is the number of
        decades to use for each half of the linear range. For example, when
        *linscale* == 1.0 (the default), the space used for the positive and
        negative halves of the linear range will be equal to one decade in
        the logarithmic range.
    

## SymmetricalLogScale.SymmetricalLogTransform {lead}
compatibility shim

## SymmetricalLogScale.set_default_locators_and_formatters {doc}

        Set the locators and formatters to specialized versions for
        symmetrical log scaling.
        

## SymmetricalLogScale.get_transform {doc}

        Return a :class:`SymmetricalLogTransform` instance.
        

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

        *nonpos*: {'mask', 'clip'}
          values beyond ]0, 1[ can be masked as invalid, or clipped to a number
          very close to 0 or 1
        

## LogitScale.get_transform {doc}

        Return a :class:`LogitTransform` instance.
        

## LogitScale.set_default_locators_and_formatters#call:axis.set_major_locator {lead}
..., 0.01, 0.1, 0.5, 0.9, 0.99, ...

## LogitScale.limit_range_for_scale {doc}

        Limit the domain to values between 0 and 1 (excluded).
        

## LogitScale.limit_range_for_scale#if:not np.isfinite(minpos)/assign:minpos {trail}
This value should rarely if ever

## LogitScale.limit_range_for_scale#if:not np.isfinite(minpos)/assign:minpos {post}
end up with a visible effect.

## scale_factory {doc}

    Return a scale class by name.

    Parameters
    ----------
    scale : {%(names)s}
    axis : Axis
    

## register_scale {doc}

    Register a new kind of scale.

    *scale_class* must be a subclass of :class:`ScaleBase`.
    

## get_scale_docs {doc}

    Helper function for generating docstrings related to scales.
    

## _get_scale_docs {doc}

    Helper function for generating docstrings related to scales.
    
