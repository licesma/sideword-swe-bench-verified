---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#try/with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
numpy.distutils is deprecated since numpy 1.23
see https://github.com/astropy/astropy/issues/12865

## _convolveNd_c {lead~1}
The GIL is automatically released by default when calling functions imported
from libraries loaded by ctypes.cdll.LoadLibrary(<path>)

## _convolveNd_c {lead~2}
Declare prototypes
Boundary None

## <module>#assign:_convolveNd_c.argtypes/item:ndpointer(ctypes.c_double, flags={"C_CONTIGUOUS", "WRITEABLE"})/arg:flags/item:"C_CONTIGUOUS" {trail}
return array

## <module>#assign:_convolveNd_c.argtypes/item:ndpointer(ctypes.c_double, flags="C_CONTIGUOUS")~1/arg:ctypes.c_double {trail}
input array

## <module>#assign:_convolveNd_c.argtypes/item:ctypes.c_uint~1 {trail}
N dim

## <module>#assign:_convolveNd_c.argtypes/item:ndpointer(ctypes.c_size_t, flags="C_CONTIGUOUS")~1 {lead}
size array for input and result unless
embed_result_within_padded_region is False,
in which case the result array is assumed to be
input.shape - 2*(kernel.shape//2). Note: integer division.

## <module>#assign:_convolveNd_c.argtypes/item:ndpointer(ctypes.c_double, flags="C_CONTIGUOUS")~2/arg:ctypes.c_double {trail}
kernel array

## <module>#assign:_convolveNd_c.argtypes/item:ndpointer(ctypes.c_size_t, flags="C_CONTIGUOUS")~2/arg:ctypes.c_size_t {trail}
size array for kernel

## <module>#assign:_convolveNd_c.argtypes/item:ctypes.c_bool~1 {trail}
nan_interpolate

## <module>#assign:_convolveNd_c.argtypes/item:ctypes.c_bool~2 {trail}
embed_result_within_padded_region

## <module>#assign:_convolveNd_c.argtypes/item:ctypes.c_uint~2 {trail}
n_threads

## _good_sizes {lead}
np.unique([scipy.fft.next_fast_len(i, real=True) for i in range(10000)])

## __doctest_requires__ {lead}
Disabling doctests when scipy isn't present.

## _next_fast_lengths {doc}

    Find optimal or good sizes to pad an array of ``shape`` to for better
    performance with `numpy.fft.*fft` and `scipy.fft.*fft`.
    Calculated directly with `scipy.fft.next_fast_len`, if available; otherwise
    looked up from list and scaled by powers of 10, if necessary.
    

## _copy_input_if_needed#assign:input {lead}
Alias input

## _copy_input_if_needed#if:hasattr(input, 'unit') {lead}
strip quantity attributes

## _copy_input_if_needed#try {lead}
Copy input

## _copy_input_if_needed#try/if:nan_treatment == 'fill' or np.ma.is_masked(input) or mask is not None {lead}
Anything that's masked must be turned into NaNs for the interpolation.
This requires copying. A copy is also needed for nan_treatment == 'fill'
A copy prevents possible function side-effects of the input array.

## _copy_input_if_needed#try/if:nan_treatment == 'fill' or np.ma.is_masked(input) or mask is not None/if:np.ma.is_masked(input)/assign:output~1 {lead}
``np.ma.maskedarray.filled()`` returns a copy, however there
is no way to specify the return type or order etc. In addition
``np.nan`` is a ``float`` and there is no conversion to an
``int`` type. Therefore, a pre-fill copy is needed for non
``float`` masked arrays. ``subok=True`` is needed to retain
``np.ma.maskedarray.filled()``. ``copy=False`` allows the fill
to act as the copy if type and order are already correct.

## _copy_input_if_needed#try/if:nan_treatment == 'fill' or np.ma.is_masked(input) or mask is not None/if:np.ma.is_masked(input)/else/assign:output {lead}
Since we're making a copy, we might as well use `subok=False` to save,
what is probably, a negligible amount of memory.

## _copy_input_if_needed#try/if:nan_treatment == 'fill' or np.ma.is_masked(input) or mask is not None/if:mask is not None/assign:output[mask != 0] {lead}
mask != 0 yields a bool mask for all ints/floats/bool

## _copy_input_if_needed#try/if:nan_treatment == 'fill' or np.ma.is_masked(input) or mask is not None/else/assign:output {lead}
The call below is synonymous with np.asanyarray(array, ftype=float, order='C')
The advantage of `subok=True` is that it won't copy when array is an ndarray subclass. If it
is and `subok=False` (default), then it will copy even if `copy=False`. This uses less memory
when ndarray subclasses are passed in.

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
    array : `~astropy.nddata.NDData` or array-like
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
                extends beyond the edge of the array.
            * 'fill'
                Set values outside the array boundary to ``fill_value`` (default).
            * 'wrap'
                Periodic boundary that wrap to the other side of ``array``.
            * 'extend'
                Set values outside the array to the nearest ``array``
                value.
    fill_value : float, optional
        The value to use outside the array when using ``boundary='fill'``.
    normalize_kernel : bool, optional
        Whether to normalize the kernel to have a sum of one.
    nan_treatment : {'interpolate', 'fill'}, optional
        The method used to handle NaNs in the input ``array``:
            * ``'interpolate'``: ``NaN`` values are replaced with
              interpolated values using the kernel as an interpolation
              function. Note that if the kernel has a sum equal to
              zero, NaN interpolation is not possible and will raise an
              exception.
            * ``'fill'``: ``NaN`` values are replaced by ``fill_value``
              prior to convolution.
    preserve_nan : bool, optional
        After performing convolution, should pixels that were originally NaN
        again become NaN?
    mask : None or ndarray, optional
        A "mask" array.  Shape must match ``array``, and anything that is masked
        (i.e., not 0/`False`) will be set to NaN for the convolution.  If
        `None`, no masking will be performed unless ``array`` is a masked array.
        If ``mask`` is not `None` *and* ``array`` is a masked array, a pixel is
        masked of it is masked in either ``mask`` *or* ``array.mask``.
    normalization_zero_tol : float, optional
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
    

## convolve#assign:n_threads {lead}
OpenMP support is disabled at the C src code level, changing this will have
no effect.

## convolve#assign:passed_kernel {lead}
Keep refs to originals

## convolve#assign:array_internal {lead~1}
The C routines all need float type inputs (so, a particular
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
Convert kernel to ndarray if not already

## convolve#assign:array_internal {lead~2}
Copy or alias array to array_internal

## convolve#assign:kernel_internal {lead}
Copy or alias kernel to kernel_internal

## convolve#if:has_even_axis(kernel_internal) {lead}
Make sure kernel has all odd axes

## convolve#if:isinstance(passed_array, Kernel) and isinstance(passed_kernel, Kernel) {lead}
If both image array and kernel are Kernel instances
constrain convolution method
This must occur before the main alias/copy of ``passed_kernel`` to
``kernel_internal`` as it is used for filling masked kernels.

## convolve#if:array_internal.ndim == 0 {lead~1}
-----------------------------------------------------------------------
From this point onwards refer only to ``array_internal`` and
``kernel_internal``.
Assume both are base np.ndarrays and NOT subclasses e.g. NOT
``Kernel`` nor ``np.ma.maskedarray`` classes.
-----------------------------------------------------------------------

## convolve#if:array_internal.ndim == 0 {lead~2}
Check dimensionality

## convolve#if:boundary is None and not np.all(array_shape > 2*pad_width) {lead}
For boundary=None only the center space is convolved. All array indices within a
distance kernel.shape//2 from the edge are completely ignored (zeroed).
E.g. (1D list) only the indices len(kernel)//2 : len(array)-len(kernel)//2
are convolved. It is therefore not possible to use this method to convolve an
array by a kernel that is larger (see note below) than the array - as ALL pixels would be ignored
leaving an array of only zeros.
Note: For even kernels the correctness condition is array_shape > kernel_shape.
For odd kernels it is:
array_shape >= kernel_shape OR array_shape > kernel_shape-1 OR array_shape > 2*(kernel_shape//2).
Since the latter is equal to the former two for even lengths, the latter condition is complete.

## convolve#assign:nan_interpolate {lead}
NaN interpolation significantly slows down the C convolution
computation. Since nan_treatment = 'interpolate', is the default
check whether it is even needed, if not, don't interpolate.
NB: np.isnan(array_internal.sum()) is faster than np.isnan(array_internal).any()

## convolve#if:normalize_kernel or nan_interpolate {lead}
Check if kernel is normalizable

## convolve#if:preserve_nan or nan_treatment == 'fill' {lead}
Mark the NaN values so we can replace them later if interpolate_nan is
not set

## convolve#assign:result {lead}
Avoid any memory allocation within the C code. Allocate output array
here and pass through instead.

## convolve#if:boundary in ('fill', 'extend', 'wrap')/if:boundary == 'fill'/assign:array_to_convolve {lead}
This method is faster than using numpy.pad(..., mode='constant')

## convolve#if:boundary in ('fill', 'extend', 'wrap')/if:boundary == 'fill'/if:array_internal.ndim == 1 {lead}
Use bounds [pad_width[0]:array_shape[0]+pad_width[0]] instead of [pad_width[0]:-pad_width[0]]
to account for when the kernel has size of 1 making pad_width = 0.

## convolve#if:normalize_kernel {lead}
So far, normalization has only occurred for nan_treatment == 'interpolate'
because this had to happen within the C extension so as to ignore
any NaNs

## convolve#assign:array_unit {lead}
Convert result to original data type

## convolve#if:isinstance(passed_array, Kernel)/elif:array_dtype.kind == 'f'/try {lead}
Try to preserve the input type if it's a floating point type
Avoid making another copy if possible

## convolve_fft#if:isinstance(kernel, Kernel) {lead~1}
Checking copied from convolve.py - however, since FFTs have real &
complex components, we change the types.  Only the real part will be
returned! Note that this always makes a copy.

## convolve_fft#if:isinstance(kernel, Kernel) {lead~2}
Check kernel is kernel instance

## convolve_fft#assign:array_unit {lead}
Get array quantity if it exists

## convolve_fft#assign:array {lead}
Convert array dtype to complex
and ensure that list inputs become arrays

## convolve_fft#if:array.ndim != kernel.ndim {lead}
Check that the number of dimensions is compatible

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

## convolve_fft#if:psf_pad {lead}
Add shapes elementwise for psf_pad.

## convolve_fft#if:psf_pad {trail}
default=False

## convolve_fft#if:psf_pad/assign:newshape {lead}
add the sizes along each dimension (bigger)

## convolve_fft#if:psf_pad/else/assign:newshape {lead}
take the larger shape in each dimension (smaller)

## convolve_fft#if:dealias/assign:newshape {lead}
Extend shape by 1/2 for dealiasing

## convolve_fft#if:fft_pad {lead}
Find ideal size for fft (was power of 2, now any powers of prime factors 2, 3, 5).

## convolve_fft#if:fft_pad {trail}
default=True

## convolve_fft#if:fft_pad/assign:newshape {lead}
Get optimized sizes from scipy.

## convolve_fft#assign:array_size_C {lead}
perform a second check after padding

## convolve_fft#assign:arrayslices~1 {lead~1}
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

## convolve_fft#assign:arrayslices~1 {lead~2}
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

## convolve_fft#if:interpolate_nan~2/with:np.errstate(divide='ignore', invalid='ignore')/assign:rifft {lead}
divide by zeros are expected here; if the weight is zero, we want
the output to be nan or inf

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
    **kwargs : dict
        Keyword arguments to me passed either to `~astropy.convolution.convolve`
        or `~astropy.convolution.convolve_fft` depending on ``mode``.

    Returns
    -------
    default : `~astropy.modeling.core.CompoundModel`
        Convolved model
    

## convolve_models_fft {doc}

    Convolve two models using `~astropy.convolution.convolve_fft`.

    Parameters
    ----------
    model : `~astropy.modeling.core.Model`
        Functional model
    kernel : `~astropy.modeling.core.Model`
        Convolution kernel
    bounding_box : tuple
        The bounding box which encompasses enough of the support of both
        the ``model`` and ``kernel`` so that an accurate convolution can be
        computed.
    resolution : float
        The resolution that one wishes to approximate the convolution
        integral at.
    cache : optional, bool
        Default value True. Allow for the storage of the convolution
        computation for later reuse.
    **kwargs : dict
        Keyword arguments to be passed either to `~astropy.convolution.convolve`
        or `~astropy.convolution.convolve_fft` depending on ``mode``.

    Returns
    -------
    default : `~astropy.modeling.core.CompoundModel`
        Convolved model
    
