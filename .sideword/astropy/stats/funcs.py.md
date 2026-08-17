---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains simple statistical algorithms that are
straightforwardly implemented as a single python function (or family of
functions).

This module should generally not be used directly.  Everything in
`__all__` is imported into `astropy.stats`, and hence that package
should be used for access.


## _expand_dims {lead}
NUMPY_LT_1_18

## _expand_dims {doc}

    Expand the shape of an array.

    Insert a new axis that will appear at the `axis` position in the
    expanded array shape.

    This function allows for tuple axis arguments.
    ``numpy.expand_dims`` currently does not allow that, but it will in
    numpy v1.18 (https://github.com/numpy/numpy/pull/14051).
    ``_expand_dims`` can be replaced with ``numpy.expand_dims`` when the
    minimum support numpy version is v1.18.

    Parameters
    ----------
    data : array-like
        Input array.
    axis : int or tuple of int
        Position in the expanded axes where the new axis (or axes) is
        placed.  A tuple of axes is now supported.  Out of range axes as
        described above are now forbidden and raise an `AxisError`.

    Returns
    -------
    result : ndarray
        View of ``data`` with the number of dimensions increased.
    

## binom_conf_interval#if:interval == 'wilson' or interval == 'wald'/assign:kappa {trail}
Avoid overflows.

## binom_conf_interval#if:interval == 'wilson' or interval == 'wald'/if:interval == 'wilson'/assign:conf_interval[conf_interval < 0.] {lead}
Correct intervals out of range due to floating point errors.

## binom_conf_interval#if:interval == 'wilson' or interval == 'wald'/elif:interval == 'jeffreys' or interval == 'flat'/if:lowerbound.ndim == 0 {lead}
Set lower or upper bound to k/n when k/n = 0 or 1
 We have to treat the special case of k/n being scalars,
 which is an ugly kludge

## binned_binom_proportion#assign:n, bin_edges {lead}
Put values into a histogram (`n`). Put "successful" values
into a second histogram (`k`) with identical binning.

## binned_binom_proportion#assign:valid {lead}
Remove bins with zero entries.

## poisson_conf_interval#if:interval == 'root-n'/elif:interval == 'kraft-burrows-nousek'/if:np.isscalar(n) {lead}
Deprecation warning in Python 3.9 when N is float, so we force int,
see https://github.com/astropy/astropy/issues/10832

## median_absolute_deviation#if:func is None/if:isinstance(data, np.ma.MaskedArray) {lead}
Check if the array has a mask and if so use np.ma.median
See https://github.com/numpy/numpy/issues/7330 why using np.ma.median
for normal arrays should not be done (summary: np.ma.median always
returns an masked array even if the result should be scalar). (#4658)

## median_absolute_deviation#if:func is None/if:isinstance(data, np.ma.MaskedArray)/else/assign:func {trail}
drops units if result is NaN

## median_absolute_deviation#assign:data_median {lead}
np.nanmedian has `keepdims`, which is a good option if we're not allowing
user-passed functions here

## median_absolute_deviation#if:isinstance(data, u.Quantity) and func is np.median and data_median.ndim == 0 and np.isnan(data_median) {lead}
this conditional can be removed after this PR is merged:
https://github.com/astropy/astropy/issues/12165

## median_absolute_deviation#if:axis is not None {lead}
broadcast the median array before subtraction

## median_absolute_deviation#if:axis is not None/assign:data_median/arg:data_median {trail}
NUMPY_LT_1_18

## median_absolute_deviation#if:isinstance(data, u.Quantity) and func is np.median and result.ndim == 0 and np.isnan(result) {lead}
this conditional can be removed after this PR is merged:
https://github.com/astropy/astropy/issues/12165

## median_absolute_deviation#if:axis is None and np.ma.isMaskedArray(result)/assign:result {lead}
return scalar version

## median_absolute_deviation#if:axis is None and np.ma.isMaskedArray(result)/elif:np.ma.isMaskedArray(result) and not is_masked/assign:result {lead}
if the input array was not a masked array, we don't want to return a
masked array

## mad_std#assign:MAD {lead}
NOTE: 1. / scipy.stats.norm.ppf(0.75) = 1.482602218505602

## signal_to_noise_oir_ccd {doc}
Computes the signal to noise ratio for source being observed in the
    optical/IR using a CCD.

    Parameters
    ----------
    t : float or numpy.ndarray
        CCD integration time in seconds
    source_eps : float
        Number of electrons (photons) or DN per second in the aperture from the
        source. Note that this should already have been scaled by the filter
        transmission and the quantum efficiency of the CCD. If the input is in
        DN, then be sure to set the gain to the proper value for the CCD.
        If the input is in electrons per second, then keep the gain as its
        default of 1.0.
    sky_eps : float
        Number of electrons (photons) or DN per second per pixel from the sky
        background. Should already be scaled by filter transmission and QE.
        This must be in the same units as source_eps for the calculation to
        make sense.
    dark_eps : float
        Number of thermal electrons per second per pixel. If this is given in
        DN or ADU, then multiply by the gain to get the value in electrons.
    rd : float
        Read noise of the CCD in electrons. If this is given in
        DN or ADU, then multiply by the gain to get the value in electrons.
    npix : float
        Size of the aperture in pixels
    gain : float, optional
        Gain of the CCD. In units of electrons per DN.

    Returns
    -------
    SNR : float or numpy.ndarray
        Signal to noise ratio calculated from the inputs
    

## bootstrap#if:samples < 1 or bootnum < 1 {lead}
make sure the input is sane

## bootstrap#if:bootfunc is None/else/try {lead}
test number of outputs from bootfunc, avoid single outputs which are
array-like

## bootstrap#assign:boot {lead}
create empty boot array

## _scipy_kraft_burrows_nousek {doc}
Upper limit on a poisson count rate

    The implementation is based on Kraft, Burrows and Nousek
    `ApJ 374, 344 (1991) <https://ui.adsabs.harvard.edu/abs/1991ApJ...374..344K>`_.
    The XMM-Newton upper limit server uses the same formalism.

    Parameters
    ----------
    N : int or np.int32/np.int64
        Total observed count number
    B : float or np.float32/np.float64
        Background count rate (assumed to be known with negligible error
        from a large background area).
    CL : float or np.float32/np.float64
       Confidence level (number between 0 and 1)

    Returns
    -------
    S : source count limit

    Notes
    -----
    Requires :mod:`~scipy`. This implementation will cause Overflow Errors for
    about N > 100 (the exact limit depends on details of how scipy was
    compiled). See `~astropy.stats.mpmath_poisson_upper_limit` for an
    implementation that is slower, but can deal with arbitrarily high numbers
    since it is based on the `mpmath <http://mpmath.org/>`_ library.
    

## _scipy_kraft_burrows_nousek#assign:eqn8_res {lead}
The parameters of eqn8 do not vary between calls so we can calculate the
result once and reuse it. The same is True for the factorial of N.
eqn7 is called hundred times so "caching" these values yields a
significant speedup (factor 10).

## _scipy_kraft_burrows_nousek.find_s_min {doc}

        Kraft, Burrows and Nousek suggest to integrate from N-B in both
        directions at once, so that S_min and S_max move similarly (see
        the article for details). Here, this is implemented differently:
        Treat S_max as the optimization parameters in func and then
        calculate the matching s_min that has has eqn7(S_max) =
        eqn7(S_min) here.
        

## _mpmath_kraft_burrows_nousek {doc}
Upper limit on a poisson count rate

    The implementation is based on Kraft, Burrows and Nousek in
    `ApJ 374, 344 (1991) <https://ui.adsabs.harvard.edu/abs/1991ApJ...374..344K>`_.
    The XMM-Newton upper limit server used the same formalism.

    Parameters
    ----------
    N : int or np.int32/np.int64
        Total observed count number
    B : float or np.float32/np.float64
        Background count rate (assumed to be known with negligible error
        from a large background area).
    CL : float or np.float32/np.float64
       Confidence level (number between 0 and 1)

    Returns
    -------
    S : source count limit

    Notes
    -----
    Requires the `mpmath <http://mpmath.org/>`_ library.  See
    `~astropy.stats.scipy_poisson_upper_limit` for an implementation
    that is based on scipy and evaluates faster, but runs only to about
    N = 100.
    

## _mpmath_kraft_burrows_nousek#assign:N {lead}
We convert these values to float. Because for some reason,
mpmath.mpf cannot convert from numpy.int64

## _mpmath_kraft_burrows_nousek.find_s_min {doc}

        Kraft, Burrows and Nousek suggest to integrate from N-B in both
        directions at once, so that S_min and S_max move similarly (see
        the article for details). Here, this is implemented differently:
        Treat S_max as the optimization parameters in func and then
        calculate the matching s_min that has has eqn7(S_max) =
        eqn7(S_min) here.
        

## _mpmath_kraft_burrows_nousek.find_s_min#if:(B >= N) or (eqn7(0, N, B) >= y_S_max) {lead}
If B > N, then N-B, the "most probable" values is < 0
and thus s_min is certainly 0.
Note: For small N, s_max is also close to 0 and root finding
might find the wrong root, thus it is important to handle this
case here and return the analytical answer (s_min = 0).

## _mpmath_kraft_burrows_nousek#assign:s_max_guess {lead}
Several numerical problems were found prevent the solvers from finding
the roots unless the starting values are very close to the final values.
Thus, this primitive, time-wasting, brute-force stepping here to get
an interval that can be fed into the ridder solver.

## _kraft_burrows_nousek {doc}
Upper limit on a poisson count rate

    The implementation is based on Kraft, Burrows and Nousek in
    `ApJ 374, 344 (1991) <https://ui.adsabs.harvard.edu/abs/1991ApJ...374..344K>`_.
    The XMM-Newton upper limit server used the same formalism.

    Parameters
    ----------
    N : int or np.int32/np.int64
        Total observed count number
    B : float or np.float32/np.float64
        Background count rate (assumed to be known with negligible error
        from a large background area).
    CL : float or np.float32/np.float64
       Confidence level (number between 0 and 1)

    Returns
    -------
    S : source count limit

    Notes
    -----
    This functions has an optional dependency: Either :mod:`scipy` or `mpmath
    <http://mpmath.org/>`_  need to be available. (Scipy only works for
    N < 100).
    

## kuiper_false_positive_probability {doc}
Compute the false positive probability for the Kuiper statistic.

    Uses the set of four formulas described in Paltani 2004; they report
    the resulting function never underestimates the false positive
    probability but can be a bit high in the N=40..50 range.
    (They quote a factor 1.5 at the 1e-7 level.)

    Parameters
    ----------
    D : float
        The Kuiper test score.
    N : float
        The effective sample size.

    Returns
    -------
    fpp : float
        The probability of a score this large arising from the null hypothesis.

    Notes
    -----
    Eq 7 of Paltani 2004 appears to incorrectly quote the original formula
    (Stephens 1965). This function implements the original formula, as it
    produces a result closer to Monte Carlo simulations.

    References
    ----------

    .. [1] Paltani, S., "Searching for periods in X-ray observations using
           Kuiper's test. Application to the ROSAT PSPC archive",
           Astronomy and Astrophysics, v.240, p.789-790, 2004.

    .. [2] Stephens, M. A., "The goodness-of-fit statistic VN: distribution
           and significance points", Biometrika, v.52, p.309, 1965.

    

## kuiper_false_positive_probability#try/except:ImportError/import:scipy.misc {lead}
Retained for backwards compatibility with older versions of scipy
(factorial appears to have moved here in 0.14)

## kuiper_false_positive_probability#if:D < 2. / N/elif:(D > 0.5 and N % 2 == 0) or (D > (N - 1.) / (2. * N) and N % 2 == 1)/assign:t {lead}
NOTE: the upper limit of this sum is taken from Stephens 1965

## kuiper_false_positive_probability#if:D < 2. / N/elif:(D > 0.5 and N % 2 == 0) or (D > (N - 1.) / (2. * N) and N % 2 == 1)/assign:term1[(term1 == np.inf) & (term2 == 0)] {lead}
term1 is formally finite, but is approximated by numpy as np.inf for
large values, so we set them to zero manually when they would be
multiplied by zero anyway

## kuiper_false_positive_probability#if:D < 2. / N/else/assign:ms {lead}
When m*z>18.82 (sqrt(-log(finfo(double))/2)), exp(-2m**2z**2)
underflows.  Cutting off just before avoids triggering a (pointless)
underflow warning if `under="warn"`.

## kuiper {doc}
Compute the Kuiper statistic.

    Use the Kuiper statistic version of the Kolmogorov-Smirnov test to
    find the probability that a sample like ``data`` was drawn from the
    distribution whose CDF is given as ``cdf``.

    .. warning::
        This will not work correctly for distributions that are actually
        discrete (Poisson, for example).

    Parameters
    ----------
    data : array-like
        The data values.
    cdf : callable
        A callable to evaluate the CDF of the distribution being tested
        against. Will be called with a vector of all values at once.
        The default is a uniform distribution.
    args : list-like, optional
        Additional arguments to be supplied to cdf.

    Returns
    -------
    D : float
        The raw statistic.
    fpp : float
        The probability of a D this large arising with a sample drawn from
        the distribution whose CDF is cdf.

    Notes
    -----
    The Kuiper statistic resembles the Kolmogorov-Smirnov test in that
    it is nonparametric and invariant under reparameterizations of the data.
    The Kuiper statistic, in addition, is equally sensitive throughout
    the domain, and it is also invariant under cyclic permutations (making
    it particularly appropriate for analyzing circular data).

    Returns (D, fpp), where D is the Kuiper D number and fpp is the
    probability that a value as large as D would occur if data was
    drawn from cdf.

    .. warning::
        The fpp is calculated only approximately, and it can be
        as much as 1.5 times the true value.

    Stephens 1970 claims this is more effective than the KS at detecting
    changes in the variance of a distribution; the KS is (he claims) more
    sensitive at detecting changes in the mean.

    If cdf was obtained from data by fitting, then fpp is not correct and
    it will be necessary to do Monte Carlo simulations to interpret D.
    D should normally be independent of the shape of CDF.

    References
    ----------

    .. [1] Stephens, M. A., "Use of the Kolmogorov-Smirnov, Cramer-Von Mises
           and Related Statistics Without Extensive Tables", Journal of the
           Royal Statistical Society. Series B (Methodological), Vol. 32,
           No. 1. (1970), pp. 115-122.


    

## kuiper_two {doc}
Compute the Kuiper statistic to compare two samples.

    Parameters
    ----------
    data1 : array-like
        The first set of data values.
    data2 : array-like
        The second set of data values.

    Returns
    -------
    D : float
        The raw test statistic.
    fpp : float
        The probability of obtaining two samples this different from
        the same distribution.

    .. warning::
        The fpp is quite approximate, especially for small samples.

    

## kuiper_two#if:np.isnan(data1[-1]) or np.isnan(data2[-1]) {lead}
nans, if any, are at the end after sorting.

## fold_intervals {doc}
Fold the weighted intervals to the interval (0,1).

    Convert a list of intervals (ai, bi, wi) to a list of non-overlapping
    intervals covering (0,1). Each output interval has a weight equal
    to the sum of the wis of all the intervals that include it. All intervals
    are interpreted modulo 1, and weights are accumulated counting
    multiplicity. This is appropriate, for example, if you have one or more
    blocks of observation and you want to determine how much observation
    time was spent on different parts of a system's orbit (the blocks
    should be converted to units of the orbital period first).

    Parameters
    ----------
    intervals : list of (3,) tuple
        For each tuple (ai,bi,wi); ai and bi are the limits of the interval,
        and wi is the weight to apply to the interval.

    Returns
    -------
    breaks : (N,) array of float
        The endpoints of a set of intervals covering [0,1]; breaks[0]=0 and
        breaks[-1] = 1
    weights : (N-1,) array of float
        The ith element is the sum of number of times the interval
        breaks[i],breaks[i+1] is included in each interval times the weight
        associated with that interval.

    

## cdf_from_intervals {doc}
Construct a callable piecewise-linear CDF from a pair of arrays.

    Take a pair of arrays in the format returned by fold_intervals and
    make a callable cumulative distribution function on the interval
    (0,1).

    Parameters
    ----------
    breaks : (N,) array of float
        The boundaries of successive intervals.
    totals : (N-1,) array of float
        The weight for each interval.

    Returns
    -------
    f : callable
        A cumulative distribution function corresponding to the
        piecewise-constant probability distribution given by breaks, weights

    

## interval_overlap_length {doc}
Compute the length of overlap of two intervals.

    Parameters
    ----------
    i1, i2 : (float, float)
        The two intervals, (interval 1, interval 2).

    Returns
    -------
    l : float
        The length of the overlap between the two intervals.

    

## histogram_intervals {doc}
Histogram of a piecewise-constant weight function.

    This function takes a piecewise-constant weight function and
    computes the average weight in each histogram bin.

    Parameters
    ----------
    n : int
        The number of bins
    breaks : (N,) array of float
        Endpoints of the intervals in the PDF
    totals : (N-1,) array of float
        Probability densities in each bin

    Returns
    -------
    h : array of float
        The average weight for each bin

    
