---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _move_tuple_axes_first {doc}

    Bottleneck can only take integer axis, not tuple, so this function
    takes all the axes to be operated on and combines them into the
    first dimension of the array so that we can then use axis=0.
    

## _move_tuple_axes_first#assign:naxis {lead}
Figure out how many axes we are operating over

## _move_tuple_axes_first#assign:axis {lead}
Add remaining axes to the axis tuple

## _move_tuple_axes_first#assign:destination {lead}
The new position of each axis is just in order

## _move_tuple_axes_first#assign:array_new~1 {lead}
Reorder the array so that the axes being operated on are at the
beginning

## _move_tuple_axes_first#assign:array_new~2 {lead}
Collapse the dimensions being operated on into a single dimension
so that we can then use axis=0 with the bottleneck functions

## _nanmean {doc}
Bottleneck nanmean function that handle tuple axis.

## _nanmedian {doc}
Bottleneck nanmedian function that handle tuple axis.

## _nanstd {doc}
Bottleneck nanstd function that handle tuple axis.

## _nanmadstd {doc}
mad_std function that ignores NaNs by default.

## SigmaClip.__init__#if:self.grow {lead}
This just checks that SciPy is available, to avoid failing
later than necessary if __call__ needs it:

## SigmaClip._compute_bounds#with:warnings.catch_warnings() {lead}
ignore RuntimeWarning if the array (or along an axis) has only
NaNs

## SigmaClip._sigmaclip_fast {doc}

        Fast C implementation for simple use cases.
        

## SigmaClip._sigmaclip_fast#if:not isiterable(axis)/else/assign:axis~1 {lead}
The gufunc implementation does not handle non-scalar axis
so we combine the dimensions together as the last
dimension and set axis=-1

## SigmaClip._sigmaclip_fast#if:transposed_shape is not None/assign:mask~1 {lead}
Get mask in shape of data.

## SigmaClip._sigmaclip_noaxis {doc}

        Sigma clip when ``axis`` is None and ``grow`` is not >0.

        In this simple case, we remove clipped elements from the
        flattened array during each iteration.
        

## SigmaClip._sigmaclip_noaxis#if:isinstance(filtered_data, np.ma.MaskedArray) {lead}
remove masked values and convert to ndarray

## SigmaClip._sigmaclip_noaxis#assign:good_mask {lead}
remove invalid values

## SigmaClip._sigmaclip_noaxis#if:masked/assign:filtered_data {lead}
return a masked array and optional bounds

## SigmaClip._sigmaclip_noaxis#if:masked/with:np.errstate(invalid='ignore') {lead}
update the mask in place, ignoring RuntimeWarnings for
comparisons with NaN data values

## SigmaClip._sigmaclip_withaxis {doc}

        Sigma clip the data when ``axis`` or ``grow`` is specified.

        In this case, we replace clipped values with NaNs as placeholder
        values.
        

## SigmaClip._sigmaclip_withaxis#assign:filtered_data {lead}
float array type is needed to insert nans into the array

## SigmaClip._sigmaclip_withaxis#assign:filtered_data/arg:float {trail}
also makes a copy

## SigmaClip._sigmaclip_withaxis#assign:bad_mask {lead}
remove invalid values

## SigmaClip._sigmaclip_withaxis#if:isinstance(filtered_data, np.ma.MaskedArray) {lead}
remove masked values and convert to plain ndarray

## SigmaClip._sigmaclip_withaxis#if:axis is not None/if:not isiterable(axis) {lead}
convert negative axis/axes

## SigmaClip._sigmaclip_withaxis#if:axis is not None/assign:mshape {lead}
define the shape of min/max arrays so that they can be broadcast
with the data

## SigmaClip._sigmaclip_withaxis#if:self.grow/assign:cenidx {lead}
Construct a growth kernel from the specified radius in
pixels (consider caching this for re-use by subsequent
calls?):

## SigmaClip._sigmaclip_withaxis#if:self.grow/if:axis is not None/for:n, dim in enumerate(indices)/if:n not in axis {lead}
For any axes that we're not clipping over, set
their indices outside the growth radius, so masked
points won't "grow" in that dimension:

## SigmaClip._sigmaclip_withaxis#while:nchanged != 0 and (iteration < self.maxiters)/with:np.errstate(invalid='ignore')/assign:new_mask {lead}
Since these comparisons are always False for NaNs, the
resulting mask contains only newly-rejected pixels and
we can dilate it without growing masked pixels more
than once.

## SigmaClip._sigmaclip_withaxis#if:masked/if:copy {lead}
create an output masked array

## SigmaClip._sigmaclip_withaxis#if:masked/if:copy/else/with:np.errstate(invalid='ignore') {lead}
ignore RuntimeWarnings for comparisons with NaN data values

## SigmaClip.__call__ {doc}

        Perform sigma clipping on the provided data.

        Parameters
        ----------
        data : array-like or `~numpy.ma.MaskedArray`
            The data to be sigma clipped.

        axis : None or int or tuple of int, optional
            The axis or axes along which to sigma clip the data. If
            `None`, then the flattened data will be used. ``axis`` is
            passed to the ``cenfunc`` and ``stdfunc``. The default is
            `None`.

        masked : bool, optional
            If `True`, then a `~numpy.ma.MaskedArray` is returned, where
            the mask is `True` for clipped values. If `False`, then a
            `~numpy.ndarray` is returned. The default is `True`.

        return_bounds : bool, optional
            If `True`, then the minimum and maximum clipping bounds are
            also returned.

        copy : bool, optional
            If `True`, then the ``data`` array will be copied. If
            `False` and ``masked=True``, then the returned masked array
            data will contain the same array as the input ``data`` (if
            ``data`` is a `~numpy.ndarray` or `~numpy.ma.MaskedArray`).
            If `False` and ``masked=False``, the input data is modified
            in-place. The default is `True`.

        Returns
        -------
        result : array-like
            If ``masked=True``, then a `~numpy.ma.MaskedArray` is
            returned, where the mask is `True` for clipped values and
            where the input mask was `True`.

            If ``masked=False``, then a `~numpy.ndarray` is returned.

            If ``return_bounds=True``, then in addition to the masked
            array or array above, the minimum and maximum clipping
            bounds are returned.

            If ``masked=False`` and ``axis=None``, then the output
            array is a flattened 1D `~numpy.ndarray` where the clipped
            values have been removed. If ``return_bounds=True`` then the
            returned minimum and maximum thresholds are scalars.

            If ``masked=False`` and ``axis`` is specified, then the
            output `~numpy.ndarray` will have the same shape as the
            input ``data`` and contain ``np.nan`` where values were
            clipped. If the input ``data`` was a masked array, then the
            output `~numpy.ndarray` will also contain ``np.nan`` where
            the input mask was `True`. If ``return_bounds=True`` then
            the returned minimum and maximum clipping thresholds will be
            be `~numpy.ndarray`\\s.
        

## SigmaClip.__call__#if:self.cenfunc in ('mean', 'median') and self.stdfunc in ('std', 'mad_std') and axis is not None and not self.grow {lead}
Shortcut for common cases where a fast C implementation can be
used.

## SigmaClip.__call__#if:axis is None and not self.grow {lead}
These two cases are treated separately because when
``axis=None`` we can simply remove clipped values from the
array. This is not possible when ``axis`` or ``grow`` is
specified.

## sigma_clipped_stats {doc}

    Calculate sigma-clipped statistics on the provided data.

    Parameters
    ----------
    data : array-like or `~numpy.ma.MaskedArray`
        Data array or object that can be converted to an array.

    mask : `numpy.ndarray` (bool), optional
        A boolean mask with the same shape as ``data``, where a `True`
        value indicates the corresponding element of ``data`` is masked.
        Masked pixels are excluded when computing the statistics.

    mask_value : float, optional
        A data value (e.g., ``0.0``) that is ignored when computing the
        statistics. ``mask_value`` will be masked in addition to any
        input ``mask``.

    sigma : float, optional
        The number of standard deviations to use for both the lower
        and upper clipping limit. These limits are overridden by
        ``sigma_lower`` and ``sigma_upper``, if input. The default is 3.

    sigma_lower : float or None, optional
        The number of standard deviations to use as the lower bound for
        the clipping limit. If `None` then the value of ``sigma`` is
        used. The default is `None`.

    sigma_upper : float or None, optional
        The number of standard deviations to use as the upper bound for
        the clipping limit. If `None` then the value of ``sigma`` is
        used. The default is `None`.

    maxiters : int or None, optional
        The maximum number of sigma-clipping iterations to perform or
        `None` to clip until convergence is achieved (i.e., iterate
        until the last iteration clips nothing). If convergence is
        achieved prior to ``maxiters`` iterations, the clipping
        iterations will stop. The default is 5.

    cenfunc : {'median', 'mean'} or callable, optional
        The statistic or callable function/object used to compute
        the center value for the clipping. If using a callable
        function/object and the ``axis`` keyword is used, then it must
        be able to ignore NaNs (e.g., `numpy.nanmean`) and it must have
        an ``axis`` keyword to return an array with axis dimension(s)
        removed. The default is ``'median'``.

    stdfunc : {'std', 'mad_std'} or callable, optional
        The statistic or callable function/object used to compute the
        standard deviation about the center value. If using a callable
        function/object and the ``axis`` keyword is used, then it must
        be able to ignore NaNs (e.g., `numpy.nanstd`) and it must have
        an ``axis`` keyword to return an array with axis dimension(s)
        removed. The default is ``'std'``.

    std_ddof : int, optional
        The delta degrees of freedom for the standard deviation
        calculation. The divisor used in the calculation is ``N -
        std_ddof``, where ``N`` represents the number of elements. The
        default is 0.

    axis : None or int or tuple of int, optional
        The axis or axes along which to sigma clip the data. If `None`,
        then the flattened data will be used. ``axis`` is passed to the
        ``cenfunc`` and ``stdfunc``. The default is `None`.

    grow : float or `False`, optional
        Radius within which to mask the neighbouring pixels of those
        that fall outwith the clipping limits (only applied along
        ``axis``, if specified). As an example, for a 2D image a value
        of 1 will mask the nearest pixels in a cross pattern around each
        deviant pixel, while 1.5 will also reject the nearest diagonal
        neighbours and so on.

    Notes
    -----
    The best performance will typically be obtained by setting
    ``cenfunc`` and ``stdfunc`` to one of the built-in functions
    specified as as string. If one of the options is set to a string
    while the other has a custom callable, you may in some cases see
    better performance if you have the `bottleneck`_ package installed.

    .. _bottleneck:  https://github.com/pydata/bottleneck

    Returns
    -------
    mean, median, stddev : float
        The mean, median, and standard deviation of the sigma-clipped
        data.

    See Also
    --------
    SigmaClip, sigma_clip
    
