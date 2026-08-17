---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __doctest_skip__ {lead}
Disabling all doctests in this module until a better way of handling warnings
in doctests can be determined

## convolve {doc}

    Convolve an array with a kernel.

    This routine differs from `scipy.ndimage.convolve` because
    it includes a special treatment for ``NaN`` values. Rather than
    including ``NaN`` values in the array in the convolution calculation, which
    causes large ``NaN`` holes in the convolved array, ``NaN`` values are
    replaced with interpolated values using the kernel as an interpolation
    function.

    Parameters
    ----------
    array : `numpy.ndarray` or `~astropy.nddata.NDData`
        The array to convolve. This should be a 1, 2, or 3-dimensional array
        or a list or a set of nested lists representing a 1, 2, or
        3-dimensional array.  If an `~astropy.nddata.NDData`, the ``mask`` of
        the `~astropy.nddata.NDData` will be used as the ``mask`` argument.
    kernel : `numpy.ndarray` or `~astropy.convolution.Kernel`
        The convolution kernel. The number of dimensions should match those for
        the array, and the dimensions should be odd in all directions.  If a
        masked array, the masked values will be replaced by ``fill_value``.
    boundary : str, optional
        A flag indicating how to handle boundaries:
            * `None`
                Set the ``result`` values to zero where the kernel
                extends beyond the edge of the array (default).
            * 'fill'
                Set values outside the array boundary to ``fill_value``.
            * 'wrap'
                Periodic boundary that wrap to the other side of ``array``.
            * 'extend'
                Set values outside the array to the nearest ``array``
                value.
    fill_value : float, optional
        The value to use outside the array when using ``boundary='fill'``
    normalize_kernel : bool, optional
        Whether to normalize the kernel to have a sum of one prior to
        convolving
    nan_treatment : 'interpolate', 'fill'
        interpolate will result in renormalization of the kernel at each
        position ignoring (pixels that are NaN in the image) in both the image
        and the kernel.
        'fill' will replace the NaN pixels with a fixed numerical value (default
        zero, see ``fill_value``) prior to convolution
        Note that if the kernel has a sum equal to zero, NaN interpolation
        is not possible and will raise an exception
    preserve_nan : bool
        After performing convolution, should pixels that were originally NaN
        again become NaN?
    mask : `None` or `numpy.ndarray`
        A "mask" array.  Shape must match ``array``, and anything that is masked
        (i.e., not 0/`False`) will be set to NaN for the convolution.  If
        `None`, no masking will be performed unless ``array`` is a masked array.
        If ``mask`` is not `None` *and* ``array`` is a masked array, a pixel is
        masked of it is masked in either ``mask`` *or* ``array.mask``.
    normalization_zero_tol: float, optional
        The absolute tolerance on whether the kernel is different than zero.
        If the kernel sums to zero to within this precision, it cannot be
        normalized. Default is "1e-8".

    Returns
    -------
    result : `numpy.ndarray`
        An array with the same dimensions and as the input array,
        convolved with kernel.  The data type depends on the input
        array type.  If array is a floating point type, then the
        return array keeps the same data type, otherwise the type
        is ``numpy.float``.

    Notes
    -----
    For masked arrays, masked values are treated as NaNs.  The convolution
    is always done at ``numpy.float`` precision.
    

## convolve#if:isinstance(kernel, Kernel) {lead~1}
The cython routines all need float type inputs (so, a particular
bit size, endianness, etc.).  So we have to convert, which also
has the effect of making copies so we don't modify the inputs.
After this, the variables we work with will be array_internal, and
kernel_internal.  However -- we do want to keep track of what type
the input array was so we can cast the result to that at the end
if it's a floating point type.  Don't bother with this for lists --
just always push those as float.
It is always necessary to make a copy of kernel (since it is modified),
but, if we just so happen to be lucky enough to have the input array
have exactly the desired type, we just alias to array_internal

## convolve#if:isinstance(kernel, Kernel) {lead~2}
Check if kernel is kernel instance

## convolve#if:isinstance(kernel, Kernel)/if:isinstance(array, Kernel) {lead}
Check if array is also kernel instance, if so convolve and
return new kernel instance

## convolve#if:isinstance(array, list) {lead}
Check that the arguments are lists or Numpy arrays

## convolve#if:isinstance(array, list)/elif:isinstance(array, np.ndarray)/assign:array_dtype {lead}
Note this won't copy if it doesn't have to -- which is okay
because none of what follows modifies array_internal.

## convolve#if:isinstance(kernel, list)/elif:isinstance(kernel, np.ndarray)/assign:kernel_internal {lead}
Note this always makes a copy, since we will be modifying it

## convolve#if:array_internal.ndim != kernel_internal.ndim {lead}
Check that the number of dimensions is compatible

## convolve#assign:array_internal_copied {lead}
anything that's masked must be turned into NaNs for the interpolation.
This requires copying the array_internal

## convolve#if:mask is not None/assign:array_internal[mask != 0] {lead}
mask != 0 yields a bool mask for all ints/floats/bool

## convolve#if:np.ma.is_masked(kernel)/assign:kernel_internal {lead}
*kernel* doesn't support NaN interpolation, so instead we just fill it

## convolve#if:preserve_nan~1 {lead}
Mark the NaN values so we can replace them later if interpolate_nan is
not set

## convolve#assign:kernel_sum {lead}
Because the Cython routines have to normalize the kernel on the fly, we
explicitly normalize the kernel here, and then scale the image at the
end if normalization was not requested.

## convolve#if:not normalize_kernel and not kernel_sums_to_zero {lead}
If normalization was not requested, we need to scale the array (since
the kernel is effectively normalized within the cython functions)

## convolve#if:array_dtype.kind == 'f' {lead}
Try to preserve the input type if it's a floating point type

## convolve#if:array_dtype.kind == 'f'/try {lead}
Avoid making another copy if possible

## convolve_fft#if:isinstance(kernel, Kernel) {lead~1}
Checking copied from convolve.py - however, since FFTs have real &
complex components, we change the types.  Only the real part will be
returned! Note that this always makes a copy.

## convolve_fft#if:isinstance(kernel, Kernel) {lead~2}
Check kernel is kernel instance

## convolve_fft#assign:array {lead}
Convert array dtype to complex
and ensure that list inputs become arrays

## convolve_fft#if:array.ndim != kernel.ndim {lead}
Check that the number of dimensions is compatible

## convolve_fft#if:np.ma.is_masked(array) {lead}
mask catching - masks must be turned into NaNs for use later in the image

## convolve_fft#if:np.ma.is_masked(array)/elif:mask is not None/assign:array {lead}
copying here because we have to mask it below.  But no need to copy
if mask is None because we won't modify it.

## convolve_fft#if:mask is not None/assign:array[mask != 0] {lead}
mask != 0 yields a bool mask for all ints/floats/bool

## convolve_fft#if:np.ma.is_masked(kernel) {lead}
the *kernel* doesn't support NaN interpolation, so instead we just fill it

## convolve_fft#assign:nanmaskarray {lead}
NaN and inf catching

## convolve_fft#if:normalize_kernel is True/assign:kernel_scale~2 {trail}
if we want to normalize it, leave it normed!

## convolve_fft#if:normalize_kernel is True/elif:normalize_kernel/assign:kernel_scale {lead}
try this.  If a function is not passed, the code will just crash... I
think type checking would be better but PEPs say otherwise...

## convolve_fft#if:normalize_kernel is True/else/if:np.abs(kernel_scale) < normalization_zero_tol/if:nan_treatment == 'interpolate'/else/assign:kernel_scale {lead}
the kernel's sum is near-zero, so it can't be scaled

## convolve_fft#if:normalize_kernel is True/else/if:np.abs(kernel_scale) < normalization_zero_tol/else/assign:normalized_kernel {lead}
the kernel is normalizable; we'll temporarily normalize it
now and undo the normalization later.

## convolve_fft#if:boundary is None/elif:boundary == 'fill'/if:psf_pad is False {lead}
create a boundary region at least as large as the kernel

## convolve_fft#if:boundary is None/elif:boundary == 'fill'/if:fft_pad is None/assign:fft_pad {lead}
default is 'True' according to the docstring

## convolve_fft#if:boundary is None/elif:boundary == 'wrap'/assign:fill_value {trail}
force zero; it should not be used

## convolve_fft#if:fft_pad {lead}
find ideal size (power of 2) for fft.
Can add shapes because they are tuples

## convolve_fft#if:fft_pad {trail}
default=True

## convolve_fft#if:fft_pad/if:psf_pad {trail}
default=False

## convolve_fft#if:fft_pad/if:psf_pad/assign:fsize {lead}
add the dimensions and then take the max (bigger)

## convolve_fft#if:fft_pad/if:psf_pad/else/assign:fsize {lead}
add the shape lists (max of a list of length 4) (smaller)
also makes the shapes square

## convolve_fft#if:fft_pad/else/if:psf_pad/assign:newshape {lead}
just add the biggest dimensions

## convolve_fft#assign:array_size_C {lead}
perform a second check after padding

## convolve_fft#assign:arrayslices {lead~1}
For future reference, this can be used to predict "almost exactly"
how much *additional* memory will be used.
size * (array + kernel + kernelfft + arrayfft +
        (kernel*array)fft +
        optional(weight image + weight_fft + weight_ifft) +
        optional(returned_fft))
total_memory_used_GB = (np.product(newshape)*np.dtype(complex_dtype).itemsize
                       * (5 + 3*((interpolate_nan or ) and kernel_is_normalized))
                       + (1 + (not return_fft)) *
                         np.product(arrayshape)*np.dtype(complex_dtype).itemsize
                       + np.product(arrayshape)*np.dtype(bool).itemsize
                       + np.product(kernshape)*np.dtype(bool).itemsize)
                       ) / 1024.**3

## convolve_fft#assign:arrayslices {lead~2}
separate each dimension by the padding size...  this is to determine the
appropriate slice size to get back to the input dimensions

## convolve_fft#assign:kernfft {lead}
need to shift the kernel so that, e.g., [0,0,1,0] -> [1,0,0,0] = unity

## convolve_fft#if:interpolate_nan~1/assign:wtfftmult {lead}
You can only get to this point if kernel_is_normalized

## convolve_fft#if:interpolate_nan~1/assign:bigimwt[arrayslices]~2 {lead}
need to re-zero weights outside of the image (if it is padded, we
still don't weight those regions)

## convolve_fft#if:np.isnan(fftmult).any()/raise:ValueError {lead}
this check should be unnecessary; call it an insanity check

## convolve_fft#assign:array[nanmaskarray]~2 {lead}
restore NaNs in original image (they were modified inplace earlier)
We don't have to worry about masked arrays - if input was masked, it was
copied

## convolve_fft#if:interpolate_nan~2/if:not np.isscalar(bigimwt)/if:min_wt > 0./else/assign:rifft[bigimwt < 10 * np.finfo(bigimwt.dtype).eps] {lead}
Set anything with no weight to zero (taking into account
slight offsets due to floating-point errors).

## interpolate_replace_nans {doc}

    Given a data set containing NaNs, replace the NaNs by interpolating from
    neighboring data points with a given kernel.

    Parameters
    ----------
    array : `numpy.ndarray`
        Array to be convolved with ``kernel``.  It can be of any
        dimensionality, though only 1, 2, and 3d arrays have been tested.
    kernel : `numpy.ndarray` or `astropy.convolution.Kernel`
        The convolution kernel. The number of dimensions should match those
        for the array.  The dimensions *do not* have to be odd in all directions,
        unlike in the non-fft `convolve` function.  The kernel will be
        normalized if ``normalize_kernel`` is set.  It is assumed to be centered
        (i.e., shifts may result if your kernel is asymmetric).  The kernel
        *must be normalizable* (i.e., its sum cannot be zero).
    convolve : `convolve` or `convolve_fft`
        One of the two convolution functions defined in this package.

    Returns
    -------
    newarray : `numpy.ndarray`
        A copy of the original array with NaN pixels replaced with their
        interpolated counterparts
    

## convolve_models {doc}

    Convolve two models using `~astropy.convolution.convolve_fft`.

    Parameters
    ----------
    model : `~astropy.modeling.core.Model`
        Functional model
    kernel : `~astropy.modeling.core.Model`
        Convolution kernel
    mode : str
        Keyword representing which function to use for convolution.
            * 'convolve_fft' : use `~astropy.convolution.convolve_fft` function.
            * 'convolve' : use `~astropy.convolution.convolve`.
    kwargs : dict
        Keyword arguments to me passed either to `~astropy.convolution.convolve`
        or `~astropy.convolution.convolve_fft` depending on ``mode``.

    Returns
    -------
    default : CompoundModel
        Convolved model
    
