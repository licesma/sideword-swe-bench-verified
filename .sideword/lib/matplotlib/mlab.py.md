---
style: numpy
---

## <module> {doc}

Numerical Python functions written for compatibility with MATLAB
commands with the same names. Most numerical Python functions can be found in
the `NumPy`_ and `SciPy`_ libraries. What remains here is code for performing
spectral computations and kernel density estimations.

.. _NumPy: https://numpy.org
.. _SciPy: https://www.scipy.org

Spectral functions
------------------

`cohere`
    Coherence (normalized cross spectral density)

`csd`
    Cross spectral density using Welch's average periodogram

`detrend`
    Remove the mean or best fit line from an array

`psd`
    Power spectral density using Welch's average periodogram

`specgram`
    Spectrogram (spectrum over segments of time)

`complex_spectrum`
    Return the complex-valued frequency spectrum of a signal

`magnitude_spectrum`
    Return the magnitude of the frequency spectrum of a signal

`angle_spectrum`
    Return the angle (wrapped phase) of the frequency spectrum of a signal

`phase_spectrum`
    Return the phase (unwrapped angle) of the frequency spectrum of a signal

`detrend_mean`
    Remove the mean from a line.

`detrend_linear`
    Remove the best fit line from a line.

`detrend_none`
    Return the original line.

`stride_windows`
    Get all windows in an array in a memory-efficient manner


## window_hanning {doc}

    Return *x* times the Hanning (or Hann) window of len(*x*).

    See Also
    --------
    window_none : Another window algorithm.
    

## window_none {doc}

    No window function; simply return *x*.

    See Also
    --------
    window_hanning : Another window algorithm.
    

## detrend {doc}

    Return *x* with its trend removed.

    Parameters
    ----------
    x : array or sequence
        Array or sequence containing the data.

    key : {'default', 'constant', 'mean', 'linear', 'none'} or function
        The detrending algorithm to use. 'default', 'mean', and 'constant' are
        the same as `detrend_mean`. 'linear' is the same as `detrend_linear`.
        'none' is the same as `detrend_none`. The default is 'mean'. See the
        corresponding functions for more details regarding the algorithms. Can
        also be a function that carries out the detrend operation.

    axis : int
        The axis along which to do the detrending.

    See Also
    --------
    detrend_mean : Implementation of the 'mean' algorithm.
    detrend_linear : Implementation of the 'linear' algorithm.
    detrend_none : Implementation of the 'none' algorithm.
    

## detrend#if:key is None or key in ['constant', 'mean', 'default']/elif:callable(key)/try {lead}
try to use the 'axis' argument if the function supports it,
otherwise use apply_along_axis to do it

## detrend_mean {doc}

    Return *x* minus the mean(*x*).

    Parameters
    ----------
    x : array or sequence
        Array or sequence containing the data
        Can have any dimensionality

    axis : int
        The axis along which to take the mean.  See `numpy.mean` for a
        description of this argument.

    See Also
    --------
    detrend_linear : Another detrend algorithm.
    detrend_none : Another detrend algorithm.
    detrend : A wrapper around all the detrend algorithms.
    

## detrend_none {doc}

    Return *x*: no detrending.

    Parameters
    ----------
    x : any object
        An object containing the data

    axis : int
        This parameter is ignored.
        It is included for compatibility with detrend_mean

    See Also
    --------
    detrend_mean : Another detrend algorithm.
    detrend_linear : Another detrend algorithm.
    detrend : A wrapper around all the detrend algorithms.
    

## detrend_linear {doc}

    Return *x* minus best fit line; 'linear' detrending.

    Parameters
    ----------
    y : 0-D or 1-D array or sequence
        Array or sequence containing the data

    See Also
    --------
    detrend_mean : Another detrend algorithm.
    detrend_none : Another detrend algorithm.
    detrend : A wrapper around all the detrend algorithms.
    

## detrend_linear#assign:y {lead}
This is faster than an algorithm based on linalg.lstsq.

## detrend_linear#if:not y.ndim {lead}
short-circuit 0-D array.

## stride_windows {doc}

    Get all windows of *x* with length *n* as a single array,
    using strides to avoid data duplication.

    .. warning::

        It is not safe to write to the output array.  Multiple
        elements may point to the same piece of memory,
        so modifying one value may change others.

    Parameters
    ----------
    x : 1D array or sequence
        Array or sequence containing the data.
    n : int
        The number of data points in each window.
    noverlap : int, default: 0 (no overlap)
        The overlap between adjacent windows.
    axis : int
        The axis along which the windows will run.

    References
    ----------
    `stackoverflow: Rolling window for 1D arrays in Numpy?
    <https://stackoverflow.com/a/6811241>`_
    `stackoverflow: Using strides for an efficient moving average filter
    <https://stackoverflow.com/a/4947453>`_
    

## _stride_windows#if:hasattr(np.lib.stride_tricks, "sliding_window_view") and axis == 0 {lead}
np>=1.20 provides sliding_window_view, and we only ever use axis=0.

## _stride_windows#assign:noverlap {lead}
np.lib.stride_tricks.as_strided easily leads to memory corruption for
non integer shape and strides, i.e. noverlap or n. See #3845.

## _spectral_helper {doc}

    Private helper implementing the common parts between the psd, csd,
    spectrogram and complex, magnitude, angle, and phase spectrums.
    

## _spectral_helper#if:y is None/assign:same_data {lead}
if y is None use x for y

## _spectral_helper#if:y is None/else/assign:same_data {lead}
The checks for if y is x are so that we can use the same function to
implement the core of psd(), csd(), and spectrogram() without doing
extra calculations.  We return the unaveraged Pxy, freqs, and t.

## _spectral_helper#if:NFFT is None {lead}
if NFFT is set to None use the whole signal

## _spectral_helper#assign:x {lead}
Make sure we're dealing with a numpy array. If y and x were the same
object to start with, keep them that way

## _spectral_helper#if:len(x) < NFFT {lead}
zero pad x and y up to NFFT if they are shorter than NFFT

## _spectral_helper#if:sides == 'twosided'~1 {lead}
For real x, ignore the negative frequencies unless told otherwise

## _spectral_helper#if:not same_data~2/assign:resultY~1 {lead}
if same_data is False, mode must be 'psd'

## _spectral_helper#if:not same_data~2/elif:mode == 'angle' or mode == 'phase'/assign:result {lead}
we unwrap the phase later to handle the onesided vs. twosided case

## _spectral_helper#if:mode == 'psd'/if:not NFFT % 2 {lead~1}
Also include scaling factors for one-sided densities and dividing by
the sampling frequency, if desired. Scale everything, except the DC
component and the NFFT/2 component:

## _spectral_helper#if:mode == 'psd'/if:not NFFT % 2 {lead~2}
if we have a even number of frequencies, don't scale NFFT/2

## _spectral_helper#if:mode == 'psd'/if:not NFFT % 2/else {lead}
if we have an odd number, just don't scale DC

## _spectral_helper#if:mode == 'psd'/if:scale_by_freq {lead}
MATLAB divides by the sampling frequency so that density function
has units of dB/Hz and can be integrated by the plotted frequency
values. Perform the same scaling here.

## _spectral_helper#if:mode == 'psd'/if:scale_by_freq/assign:result~2 {lead}
Scale the spectrum by the norm of the window to compensate for
windowing loss; see Bendat & Piersol Sec 11.5.2.

## _spectral_helper#if:mode == 'psd'/if:scale_by_freq/else/assign:result {lead}
In this case, preserve power in the segment, not amplitude

## _spectral_helper#if:sides == 'twosided'~2/assign:freqs {lead}
center the frequency range at zero

## _spectral_helper#if:sides == 'twosided'~2/elif:not pad_to % 2/assign:freqs[-1] {lead}
get the last value correctly, it is negative otherwise

## _spectral_helper#if:mode == 'phase' {lead}
we unwrap the phase here to handle the onesided vs. twosided case

## _single_spectrum_helper {doc}

    Private helper implementing the commonality between the complex, magnitude,
    angle, and phase spectrums.
    

## <module>#call:_docstring.interpd.update {lead}
Split out these keyword docs so that they can be used elsewhere

## psd {doc}

    Compute the power spectral density.

    The power spectral density :math:`P_{xx}` by Welch's average
    periodogram method.  The vector *x* is divided into *NFFT* length
    segments.  Each segment is detrended by function *detrend* and
    windowed by function *window*.  *noverlap* gives the length of
    the overlap between segments.  The :math:`|\mathrm{fft}(i)|^2`
    of each segment :math:`i` are averaged to compute :math:`P_{xx}`.

    If len(*x*) < *NFFT*, it will be zero padded to *NFFT*.

    Parameters
    ----------
    x : 1-D array or sequence
        Array or sequence containing the data

    %(Spectral)s

    %(PSD)s

    noverlap : int, default: 0 (no overlap)
        The number of points of overlap between segments.

    Returns
    -------
    Pxx : 1-D array
        The values for the power spectrum :math:`P_{xx}` (real valued)

    freqs : 1-D array
        The frequencies corresponding to the elements in *Pxx*

    References
    ----------
    Bendat & Piersol -- Random Data: Analysis and Measurement Procedures, John
    Wiley & Sons (1986)

    See Also
    --------
    specgram
        `specgram` differs in the default overlap; in not returning the mean of
        the segment periodograms; and in returning the times of the segments.

    magnitude_spectrum : returns the magnitude spectrum.

    csd : returns the spectral density between two signals.
    

## csd {doc}

    Compute the cross-spectral density.

    The cross spectral density :math:`P_{xy}` by Welch's average
    periodogram method.  The vectors *x* and *y* are divided into
    *NFFT* length segments.  Each segment is detrended by function
    *detrend* and windowed by function *window*.  *noverlap* gives
    the length of the overlap between segments.  The product of
    the direct FFTs of *x* and *y* are averaged over each segment
    to compute :math:`P_{xy}`, with a scaling to correct for power
    loss due to windowing.

    If len(*x*) < *NFFT* or len(*y*) < *NFFT*, they will be zero
    padded to *NFFT*.

    Parameters
    ----------
    x, y : 1-D arrays or sequences
        Arrays or sequences containing the data

    %(Spectral)s

    %(PSD)s

    noverlap : int, default: 0 (no overlap)
        The number of points of overlap between segments.

    Returns
    -------
    Pxy : 1-D array
        The values for the cross spectrum :math:`P_{xy}` before scaling (real
        valued)

    freqs : 1-D array
        The frequencies corresponding to the elements in *Pxy*

    References
    ----------
    Bendat & Piersol -- Random Data: Analysis and Measurement Procedures, John
    Wiley & Sons (1986)

    See Also
    --------
    psd : equivalent to setting ``y = x``.
    

## specgram {doc}

    Compute a spectrogram.

    Compute and plot a spectrogram of data in *x*.  Data are split into
    *NFFT* length segments and the spectrum of each section is
    computed.  The windowing function *window* is applied to each
    segment, and the amount of overlap of each segment is
    specified with *noverlap*.

    Parameters
    ----------
    x : array-like
        1-D array or sequence.

    %(Spectral)s

    %(PSD)s

    noverlap : int, default: 128
        The number of points of overlap between blocks.
    mode : str, default: 'psd'
        What sort of spectrum to use:
            'psd'
                Returns the power spectral density.
            'complex'
                Returns the complex-valued frequency spectrum.
            'magnitude'
                Returns the magnitude spectrum.
            'angle'
                Returns the phase spectrum without unwrapping.
            'phase'
                Returns the phase spectrum with unwrapping.

    Returns
    -------
    spectrum : array-like
        2D array, columns are the periodograms of successive segments.

    freqs : array-like
        1-D array, frequencies corresponding to the rows in *spectrum*.

    t : array-like
        1-D array, the times corresponding to midpoints of segments
        (i.e the columns in *spectrum*).

    See Also
    --------
    psd : differs in the overlap and in the return values.
    complex_spectrum : similar, but with complex valued frequencies.
    magnitude_spectrum : similar single segment when *mode* is 'magnitude'.
    angle_spectrum : similar to single segment when *mode* is 'angle'.
    phase_spectrum : similar to single segment when *mode* is 'phase'.

    Notes
    -----
    *detrend* and *scale_by_freq* only apply when *mode* is set to 'psd'.

    

## specgram#if:noverlap is None/assign:noverlap {trail}
default in _spectral_helper() is noverlap = 0

## specgram#if:NFFT is None/assign:NFFT {trail}
same default as in _spectral_helper()

## specgram#if:mode != 'complex'/assign:spec {trail}
Needed since helper implements generically

## cohere {doc}

    The coherence between *x* and *y*.  Coherence is the normalized
    cross spectral density:

    .. math::

        C_{xy} = \frac{|P_{xy}|^2}{P_{xx}P_{yy}}

    Parameters
    ----------
    x, y
        Array or sequence containing the data

    %(Spectral)s

    %(PSD)s

    noverlap : int, default: 0 (no overlap)
        The number of points of overlap between segments.

    Returns
    -------
    Cxy : 1-D array
        The coherence vector.
    freqs : 1-D array
            The frequencies for the elements in *Cxy*.

    See Also
    --------
    :func:`psd`, :func:`csd` :
        For information about the methods used to compute :math:`P_{xy}`,
        :math:`P_{xx}` and :math:`P_{yy}`.
    

## GaussianKDE {doc}

    Representation of a kernel-density estimate using Gaussian kernels.

    Parameters
    ----------
    dataset : array-like
        Datapoints to estimate from. In case of univariate data this is a 1-D
        array, otherwise a 2D array with shape (# of dims, # of data).
    bw_method : str, scalar or callable, optional
        The method used to calculate the estimator bandwidth.  This can be
        'scott', 'silverman', a scalar constant or a callable.  If a
        scalar, this will be used directly as `kde.factor`.  If a
        callable, it should take a `GaussianKDE` instance as only
        parameter and return a scalar. If None (default), 'scott' is used.

    Attributes
    ----------
    dataset : ndarray
        The dataset passed to the constructor.
    dim : int
        Number of dimensions.
    num_dp : int
        Number of datapoints.
    factor : float
        The bandwidth factor, obtained from `kde.covariance_factor`, with which
        the covariance matrix is multiplied.
    covariance : ndarray
        The covariance matrix of *dataset*, scaled by the calculated bandwidth
        (`kde.factor`).
    inv_cov : ndarray
        The inverse of *covariance*.

    Methods
    -------
    kde.evaluate(points) : ndarray
        Evaluate the estimated pdf on a provided set of points.
    kde(points) : ndarray
        Same as kde.evaluate(points)
    

## GaussianKDE.__init__ {lead}
This implementation with minor modification was too good to pass up.
from scipy: https://github.com/scipy/scipy/blob/master/scipy/stats/kde.py

## GaussianKDE.factor {lead}
Computes the covariance matrix for each Gaussian kernel using
covariance_factor().

## GaussianKDE.__init__#if:not hasattr(self, '_data_inv_cov') {lead}
Cache covariance and inverse covariance of the data

## GaussianKDE#assign:covariance_factor {lead}
 Default method to calculate bandwidth, can be overwritten by subclass

## GaussianKDE.evaluate {doc}

        Evaluate the estimated pdf on a set of points.

        Parameters
        ----------
        points : (# of dimensions, # of points)-array
            Alternatively, a (# of dimensions,) vector can be passed in and
            treated as a single point.

        Returns
        -------
        (# of points,)-array
            The values at each point.

        Raises
        ------
        ValueError : if the dimensionality of the input points is different
                     than the dimensionality of the KDE.

        

## GaussianKDE.evaluate#if:num_m >= self.num_dp/for:i in range(self.num_dp) {lead}
there are more points than data, so loop over data

## GaussianKDE.evaluate#if:num_m >= self.num_dp/else/for:i in range(num_m) {lead}
loop over points
