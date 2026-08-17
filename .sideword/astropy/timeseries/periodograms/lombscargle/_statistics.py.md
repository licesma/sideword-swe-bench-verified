---
style: numpy
---

## <module> {doc}

Utilities for computing periodogram statistics.

This is an internal module; users should access this functionality via the
``false_alarm_probability`` and ``false_alarm_level`` methods of the
``astropy.timeseries.LombScargle`` API.


## _gamma#return {lead}
Note: this is closely approximated by (1 - 0.75 / N) for large N

## pdf_single {doc}
Probability density function for Lomb-Scargle periodogram.

    Compute the expected probability density function of the periodogram
    for the null hypothesis - i.e. data consisting of Gaussian noise.

    Parameters
    ----------
    z : array-like
        The periodogram value.
    N : int
        The number of data points from which the periodogram was computed.
    normalization : {'standard', 'model', 'log', 'psd'}
        The periodogram normalization.
    dH, dK : int, optional
        The number of parameters in the null hypothesis and the model.

    Returns
    -------
    pdf : np.ndarray
        The expected probability density function.

    Notes
    -----
    For normalization='psd', the distribution can only be computed for
    periodograms constructed with errors specified.
    All expressions used here are adapted from Table 1 of Baluev 2008 [1]_.

    References
    ----------
    .. [1] Baluev, R.V. MNRAS 385, 1279 (2008)
    

## fap_single {doc}
Single-frequency false alarm probability for the Lomb-Scargle periodogram.

    This is equal to 1 - cdf, where cdf is the cumulative distribution.
    The single-frequency false alarm probability should not be confused with
    the false alarm probability for the largest peak.

    Parameters
    ----------
    z : array-like
        The periodogram value.
    N : int
        The number of data points from which the periodogram was computed.
    normalization : {'standard', 'model', 'log', 'psd'}
        The periodogram normalization.
    dH, dK : int, optional
        The number of parameters in the null hypothesis and the model.

    Returns
    -------
    false_alarm_probability : np.ndarray
        The single-frequency false alarm probability.

    Notes
    -----
    For normalization='psd', the distribution can only be computed for
    periodograms constructed with errors specified.
    All expressions used here are adapted from Table 1 of Baluev 2008 [1]_.

    References
    ----------
    .. [1] Baluev, R.V. MNRAS 385, 1279 (2008)
    

## inv_fap_single {doc}
Single-frequency inverse false alarm probability.

    This function computes the periodogram value associated with the specified
    single-frequency false alarm probability. This should not be confused with
    the false alarm level of the largest peak.

    Parameters
    ----------
    fap : array-like
        The false alarm probability.
    N : int
        The number of data points from which the periodogram was computed.
    normalization : {'standard', 'model', 'log', 'psd'}
        The periodogram normalization.
    dH, dK : int, optional
        The number of parameters in the null hypothesis and the model.

    Returns
    -------
    z : np.ndarray
        The periodogram power corresponding to the single-peak false alarm
        probability.

    Notes
    -----
    For normalization='psd', the distribution can only be computed for
    periodograms constructed with errors specified.
    All expressions used here are adapted from Table 1 of Baluev 2008 [1]_.

    References
    ----------
    .. [1] Baluev, R.V. MNRAS 385, 1279 (2008)
    

## inv_fap_single#with:np.errstate(divide="ignore") {lead}
No warnings for fap = 0; rather, just let it give the right infinity.

## cdf_single {doc}
Cumulative distribution for the Lomb-Scargle periodogram.

    Compute the expected cumulative distribution of the periodogram
    for the null hypothesis - i.e. data consisting of Gaussian noise.

    Parameters
    ----------
    z : array-like
        The periodogram value.
    N : int
        The number of data points from which the periodogram was computed.
    normalization : {'standard', 'model', 'log', 'psd'}
        The periodogram normalization.
    dH, dK : int, optional
        The number of parameters in the null hypothesis and the model.

    Returns
    -------
    cdf : np.ndarray
        The expected cumulative distribution function.

    Notes
    -----
    For normalization='psd', the distribution can only be computed for
    periodograms constructed with errors specified.
    All expressions used here are adapted from Table 1 of Baluev 2008 [1]_.

    References
    ----------
    .. [1] Baluev, R.V. MNRAS 385, 1279 (2008)
    

## tau_davies {doc}
tau factor for estimating Davies bound (Baluev 2008, Table 1).

## tau_davies#assign:NH {trail}
DOF for null hypothesis

## tau_davies#assign:NK {trail}
DOF for periodic hypothesis

## tau_davies#assign:Teff/arg:4 * np.pi * Dt {trail}
Effective baseline

## tau_davies#if:normalization == "psd"/return {lead}
'psd' normalization is same as Baluev's z

## tau_davies#if:normalization == "psd"/elif:normalization == "standard"/return {lead}
'standard' normalization is Z = 2/NH * z_1

## tau_davies#if:normalization == "psd"/elif:normalization == "model"/return {lead}
'model' normalization is Z = 2/NK * z_2

## tau_davies#if:normalization == "psd"/elif:normalization == "log"/return {lead}
'log' normalization is Z = 2/NK * z_3

## fap_naive {doc}
False Alarm Probability based on estimated number of indep frequencies.

## fap_naive#with:np.errstate(divide="ignore") {lead}
result is 1 - (1 - fap_s) ** N_eff
this is much more precise for small Z / large N
Ignore divide by zero no np.log1p - fine to let it return -inf.

## inv_fap_naive {doc}
Inverse FAP based on estimated number of indep frequencies.

## inv_fap_naive#with:np.errstate(divide="ignore") {lead}
fap_s = 1 - (1 - fap) ** (1 / N_eff)
Ignore divide by zero no np.log - fine to let it return -inf.

## fap_davies {doc}
Davies upper-bound to the false alarm probability.

    (Eqn 5 of Baluev 2008)
    

## inv_fap_davies {doc}
Inverse of the davies upper-bound.

## fap_baluev {doc}
Alias-free approximation to false alarm probability.

    (Eqn 6 of Baluev 2008)
    

## fap_baluev#return {lead}
result is 1 - (1 - fap_s) * np.exp(-tau)
this is much more precise for small numbers

## inv_fap_baluev {doc}
Inverse of the Baluev alias-free approximation.

## _bootstrap_max {doc}
Generate a sequence of bootstrap estimates of the max.

## _bootstrap_max#for:_ in range(n_bootstrap)/assign:s/arg:len(y)~1/arg:y {trail}
sample with replacement

## fap_bootstrap {doc}
Bootstrap estimate of the false alarm probability.

## inv_fap_bootstrap {doc}
Bootstrap estimate of the inverse false alarm probability.

## false_alarm_probability {doc}
Compute the approximate false alarm probability for periodogram peaks Z.

    This gives an estimate of the false alarm probability for the largest value
    in a periodogram, based on the null hypothesis of non-varying data with
    Gaussian noise. The true probability cannot be computed analytically, so
    each method available here is an approximation to the true value.

    Parameters
    ----------
    Z : array-like
        The periodogram value.
    fmax : float
        The maximum frequency of the periodogram.
    t, y, dy : array-like
        The data times, values, and errors.
    normalization : {'standard', 'model', 'log', 'psd'}, optional
        The periodogram normalization.
    method : {'baluev', 'davies', 'naive', 'bootstrap'}, optional
        The approximation method to use.
    method_kwds : dict, optional
        Additional method-specific keywords.

    Returns
    -------
    false_alarm_probability : np.ndarray
        The false alarm probability.

    Notes
    -----
    For normalization='psd', the distribution can only be computed for
    periodograms constructed with errors specified.

    See Also
    --------
    false_alarm_level : compute the periodogram level for a particular fap

    References
    ----------
    .. [1] Baluev, R.V. MNRAS 385, 1279 (2008)
    

## false_alarm_level {doc}
Compute the approximate periodogram level given a false alarm probability.

    This gives an estimate of the periodogram level corresponding to a specified
    false alarm probability for the largest peak, assuming a null hypothesis
    of non-varying data with Gaussian noise. The true level cannot be computed
    analytically, so each method available here is an approximation to the true
    value.

    Parameters
    ----------
    p : array-like
        The false alarm probability (0 < p < 1).
    fmax : float
        The maximum frequency of the periodogram.
    t, y, dy : arrays
        The data times, values, and errors.
    normalization : {'standard', 'model', 'log', 'psd'}, optional
        The periodogram normalization.
    method : {'baluev', 'davies', 'naive', 'bootstrap'}, optional
        The approximation method to use.
    method_kwds : dict, optional
        Additional method-specific keywords.

    Returns
    -------
    z : np.ndarray
        The periodogram level.

    Notes
    -----
    For normalization='psd', the distribution can only be computed for
    periodograms constructed with errors specified.

    See Also
    --------
    false_alarm_probability : compute the fap for a given periodogram level

    References
    ----------
    .. [1] Baluev, R.V. MNRAS 385, 1279 (2008)
    
